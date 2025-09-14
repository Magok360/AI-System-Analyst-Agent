from typing import Optional, List
import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
import requests
import json
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
import chromadb
from chromadb.config import Settings

# Импортируем альтернативные embeddings
try:
    from embeddings_alternatives import get_embeddings_provider
    ALTERNATIVES_AVAILABLE = True
except ImportError:
    ALTERNATIVES_AVAILABLE = False


_chroma_client: Optional[chromadb.PersistentClient] = None
_collection = None
_embeddings = None


class GroqEmbeddings:
    """Простой класс для генерации embeddings через Groq API"""
    
    def __init__(self, model: str = "llama-3.1-8b-instant"):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY не установлен в переменных окружения")
        self.model = model
        self.base_url = "https://api.groq.com/openai/v1"
        self.name = "groq-embeddings"  # Добавляем атрибут name для ChromaDB
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Генерирует embeddings для списка документов"""
        embeddings = []
        for text in texts:
            embedding = self._get_embedding(text)
            embeddings.append(embedding)
        return embeddings
    
    def embed_query(self, text: str) -> List[float]:
        """Генерирует embedding для одного запроса"""
        return self._get_embedding(text)
    
    def _get_embedding(self, text: str) -> List[float]:
        """Получает embedding для текста через Groq API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "input": text,
            "model": "text-embedding-3-small"  # Используем модель для embeddings
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/embeddings",
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()
            
            result = response.json()
            return result["data"][0]["embedding"]
            
        except requests.exceptions.RequestException as e:
            print(f"[GROQ EMBEDDINGS] Ошибка API: {e}")
            # Возвращаем случайный вектор как fallback
            import random
            return [random.random() for _ in range(384)]


class ChromaRetriever(BaseRetriever):
    """Кастомный Retriever для работы с ChromaDB, совместимый с LangChain."""
    
    def __init__(self, collection, k: int = 4, filter_dict: dict = None):
        super().__init__()
        self._collection = collection
        self._k = k
        self._filter_dict = filter_dict
    
    def _get_relevant_documents(self, query: str) -> List[Document]:
        """Возвращает релевантные документы для запроса."""
        # Добавляем фильтр по проекту если указан
        where_clause = None
        if self._filter_dict:
            where_clause = self._filter_dict
        
        results = self._collection.query(
            query_texts=[query], 
            n_results=self._k,
            where=where_clause
        )
        docs = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        
        # Преобразуем в формат Document от LangChain с метаданными
        documents = []
        for i, doc in enumerate(docs):
            metadata = metadatas[i] if i < len(metadatas) else {}
            documents.append(Document(page_content=doc, metadata=metadata))
        
        return documents


def _get_embeddings(provider: str = "auto"):
    """
    Возвращает функцию для генерации embeddings.
    
    Args:
        provider: "auto", "groq", "huggingface"
    """
    global _embeddings
    if _embeddings is None:
        # Автоматический выбор провайдера
        if provider == "auto":
            if ALTERNATIVES_AVAILABLE:
                try:
                    # Пробуем Hugging Face (бесплатно)
                    embeddings_provider = get_embeddings_provider("huggingface")
                    print("[VECTORSTORE] Используем Hugging Face embeddings")
                except Exception as e:
                    print(f"[VECTORSTORE] Hugging Face недоступен: {e}")
                    # Fallback на Groq
                    embeddings_provider = GroqEmbeddings()
                    print("[VECTORSTORE] Используем Groq embeddings")
            else:
                embeddings_provider = GroqEmbeddings()
                print("[VECTORSTORE] Используем Groq embeddings")
        else:
            if provider == "groq":
                embeddings_provider = GroqEmbeddings()
                print("[VECTORSTORE] Используем Groq embeddings")
            elif provider == "huggingface" and ALTERNATIVES_AVAILABLE:
                embeddings_provider = get_embeddings_provider("huggingface")
                print("[VECTORSTORE] Используем Hugging Face embeddings")
            else:
                raise ValueError(f"Провайдер {provider} недоступен")
        
        def embed_function(texts):
            """Функция для ChromaDB"""
            if isinstance(texts, str):
                return embeddings_provider.embed_query(texts)
            else:
                return embeddings_provider.embed_documents(texts)
        
        _embeddings = embed_function
    return _embeddings

def _ensure_collection():
    global _chroma_client, _collection
    if _chroma_client is None:
        _chroma_client = chromadb.PersistentClient(
            path=os.path.join(os.getcwd(), "chroma_db"),
            settings=Settings(allow_reset=True),
        )
    if _collection is None:
        # Создаем коллекцию без embedding_function, будем генерировать embeddings вручную
        _collection = _chroma_client.get_or_create_collection("business_requirements")
    return _collection


def get_vectorstore(project_name: str = None):
    """
    Возвращает простой адаптер над Chroma с методами add_texts и as_retriever.
    
    Args:
        project_name: Имя проекта для фильтрации (опционально)
    """
    collection = _ensure_collection()

    class SimpleVectorStore:
        def add_texts(self, texts):
            ids = [f"doc_{i}" for i in range(len(texts))]
            collection.add(documents=texts, ids=ids)

        def as_retriever(self, search_kwargs=None):
            k = (search_kwargs or {}).get("k", 4)
            filter_dict = None
            
            # Если указан проект, добавляем фильтр
            if project_name:
                filter_dict = {"project_name": project_name}
            
            return ChromaRetriever(collection, k, filter_dict)

    return SimpleVectorStore()


def clear_project_data(project_name: str):
    """
    Очищает данные конкретного проекта из векторной БД
    
    Args:
        project_name: Название проекта для очистки
    """
    collection = _ensure_collection()
    
    # Получаем все документы проекта
    results = collection.get(where={"project_name": project_name})
    
    if results['ids']:
        # Удаляем все документы проекта
        collection.delete(ids=results['ids'])
        print(f"[VECTORSTORE] Удалено {len(results['ids'])} документов проекта '{project_name}'")
    else:
        print(f"[VECTORSTORE] Проект '{project_name}' не найден в базе данных")

def process_and_store_document(br_json: dict):
    """
    Преобразует BRD в текст, режет на чанки и добавляет в локальную Chroma.
    Сначала очищает старые данные проекта, затем добавляет новые.
    """
    project_name = br_json['project_name']
    
    # Очищаем старые данные проекта
    clear_project_data(project_name)
    
    # Создаем отдельный чанк для каждого требования
    chunks = []
    for req in br_json['requirements']:
        chunk_text = (
            f"Project: {project_name}\n\n"
            f"Requirement ID: {req['id']}\n"
            f"Title: {req['title']}\n"
            f"Description: {req['description']}\n"
            f"Stakeholders: {', '.join(req['stakeholders'])}\n"
            f"Priority: {req.get('priority', 'N/A')}\n"
        )
        chunks.append(chunk_text)

    # Получаем коллекцию
    collection = _ensure_collection()
    
    # Генерируем embeddings для чанков
    embeddings_func = _get_embeddings()
    chunk_embeddings = embeddings_func(chunks)
    
    # Создаем метаданные для каждого чанка
    metadatas = []
    ids = []
    for i, chunk in enumerate(chunks):
        # Извлекаем requirement_id из чанка
        requirement_id = None
        for req in br_json['requirements']:
            if f"Requirement ID: {req['id']}" in chunk:
                requirement_id = req['id']
                break
        
        metadata = {
            "project_name": project_name,
            "chunk_index": i,
            "total_chunks": len(chunks)
        }
        
        if requirement_id:
            metadata["requirement_id"] = requirement_id
            metadata["requirement_type"] = "business_requirement"
        
        metadatas.append(metadata)
        ids.append(f"{project_name}_chunk_{i}")
    
    # Добавляем в ChromaDB с embeddings и метаданными
    collection.add(
        documents=chunks,
        embeddings=chunk_embeddings,
        metadatas=metadatas,
        ids=ids
    )
    print(f"[VECTORSTORE] Added {len(chunks)} chunks for project '{project_name}' to Chroma with embeddings and metadata")