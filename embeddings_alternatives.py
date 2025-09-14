"""
Альтернативные решения для embeddings и LLM
Заменители OpenAI и Groq для стран с ограниченным доступом
"""

import os
from typing import List, Optional
from abc import ABC, abstractmethod
import requests
import json

# Hugging Face Embeddings
try:
    from sentence_transformers import SentenceTransformer
    HF_AVAILABLE = True
except ImportError:
    HF_AVAILABLE = False

# Ollama LLM
try:
    from langchain_ollama import Ollama
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False

# Together AI
try:
    from langchain_community.llms import Together
    TOGETHER_AVAILABLE = True
except ImportError:
    TOGETHER_AVAILABLE = False


class EmbeddingsProvider(ABC):
    """Абстрактный класс для провайдеров embeddings"""
    
    @abstractmethod
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        pass
    
    @abstractmethod
    def embed_query(self, text: str) -> List[float]:
        pass


class HuggingFaceEmbeddings(EmbeddingsProvider):
    """Бесплатные embeddings через Hugging Face"""
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Инициализация с моделью от Hugging Face
        
        Популярные модели:
        - sentence-transformers/all-MiniLM-L6-v2 (384 dim, быстрая)
        - sentence-transformers/all-mpnet-base-v2 (768 dim, качественная)
        - sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (русский)
        """
        if not HF_AVAILABLE:
            raise ImportError("sentence-transformers не установлен. Установите: pip install sentence-transformers")
        
        self.model = SentenceTransformer(model_name)
        self.name = "huggingface-embeddings"
        print(f"[HF EMBEDDINGS] Загружена модель: {model_name}")
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Генерирует embeddings для списка документов"""
        embeddings = self.model.encode(texts, convert_to_tensor=False)
        return embeddings.tolist()
    
    def embed_query(self, text: str) -> List[float]:
        """Генерирует embedding для одного запроса"""
        embedding = self.model.encode([text], convert_to_tensor=False)
        return embedding[0].tolist()


class TogetherAIEmbeddings(EmbeddingsProvider):
    """Embeddings через Together AI (бесплатный лимит)"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("TOGETHER_API_KEY")
        if not self.api_key:
            raise ValueError("TOGETHER_API_KEY не установлен")
        
        self.base_url = "https://api.together.xyz/v1"
        self.model = "togethercomputer/m2-bert-80M-8k-retrieval"  # Бесплатная модель
        self.name = "together-embeddings"
    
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
        """Получает embedding через Together AI API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "input": text,
            "model": self.model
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
            print(f"[TOGETHER EMBEDDINGS] Ошибка API: {e}")
            # Возвращаем случайный вектор как fallback
            import random
            return [random.random() for _ in range(384)]


class LLMProvider(ABC):
    """Абстрактный класс для провайдеров LLM"""
    
    @abstractmethod
    def get_llm(self):
        pass


class OllamaLLM(LLMProvider):
    """Локальный LLM через Ollama (полностью бесплатно)"""
    
    def __init__(self, model_name: str = "llama3.2:3b"):
        """
        Инициализация с локальной моделью Ollama
        
        Популярные модели:
        - llama3.2:3b (быстрая, 3B параметров)
        - llama3.2:1b (очень быстрая, 1B параметров)
        - mistral:7b (качественная, 7B параметров)
        - codellama:7b (для кода)
        """
        if not OLLAMA_AVAILABLE:
            raise ImportError("langchain-ollama не установлен. Установите: pip install langchain-ollama")
        
        self.model_name = model_name
        self.name = "ollama-llm"
        print(f"[OLLAMA LLM] Используется модель: {model_name}")
    
    def get_llm(self):
        """Возвращает настроенный LLM"""
        return Ollama(
            model=self.model_name,
            temperature=0,
            base_url="http://localhost:11434"  # Стандартный порт Ollama
        )


class TogetherAILLM(LLMProvider):
    """LLM через Together AI (бесплатный лимит)"""
    
    def __init__(self, api_key: Optional[str] = None, model_name: str = "meta-llama/Llama-3.2-3B-Instruct-Turbo"):
        self.api_key = api_key or os.getenv("TOGETHER_API_KEY")
        if not self.api_key:
            raise ValueError("TOGETHER_API_KEY не установлен")
        
        self.model_name = model_name
        self.name = "together-llm"
        print(f"[TOGETHER LLM] Используется модель: {model_name}")
    
    def get_llm(self):
        """Возвращает настроенный LLM"""
        if not TOGETHER_AVAILABLE:
            raise ImportError("langchain-community не установлен")
        
        return Together(
            model=self.model_name,
            temperature=0,
            together_api_key=self.api_key
        )


def get_embeddings_provider(provider: str = "huggingface") -> EmbeddingsProvider:
    """
    Фабрика для получения провайдера embeddings
    
    Args:
        provider: "huggingface", "together", "groq"
    
    Returns:
        EmbeddingsProvider
    """
    if provider == "huggingface":
        return HuggingFaceEmbeddings()
    elif provider == "together":
        return TogetherAIEmbeddings()
    elif provider == "groq":
        # Импортируем оригинальный GroqEmbeddings
        from vectorstore import GroqEmbeddings
        return GroqEmbeddings()
    else:
        raise ValueError(f"Неизвестный провайдер: {provider}")


def get_llm_provider(provider: str = "ollama") -> LLMProvider:
    """
    Фабрика для получения провайдера LLM
    
    Args:
        provider: "ollama", "together", "groq"
    
    Returns:
        LLMProvider
    """
    if provider == "ollama":
        return OllamaLLM()
    elif provider == "together":
        return TogetherAILLM()
    elif provider == "groq":
        # Возвращаем оригинальный Groq LLM
        from langchain_groq import ChatGroq
        return type('GroqLLM', (), {
            'get_llm': lambda: ChatGroq(model="llama-3.1-8b-instant", temperature=0),
            'name': 'groq-llm'
        })()
    else:
        raise ValueError(f"Неизвестный провайдер: {provider}")


def check_availability():
    """Проверяет доступность всех провайдеров"""
    print("🔍 Проверка доступности провайдеров:")
    print("=" * 50)
    
    # Проверка Hugging Face
    if HF_AVAILABLE:
        print("✅ Hugging Face embeddings - доступен")
    else:
        print("❌ Hugging Face embeddings - не установлен")
    
    # Проверка Ollama
    if OLLAMA_AVAILABLE:
        print("✅ Ollama LLM - доступен")
    else:
        print("❌ Ollama LLM - не установлен")
    
    # Проверка Together AI
    if TOGETHER_AVAILABLE:
        print("✅ Together AI - доступен")
    else:
        print("❌ Together AI - не установлен")
    
    # Проверка переменных окружения
    print("\n🔑 Переменные окружения:")
    groq_key = os.getenv("GROQ_API_KEY")
    together_key = os.getenv("TOGETHER_API_KEY")
    
    print(f"GROQ_API_KEY: {'✅ установлен' if groq_key else '❌ не установлен'}")
    print(f"TOGETHER_API_KEY: {'✅ установлен' if together_key else '❌ не установлен'}")
    
    print("\n💡 Рекомендации:")
    if HF_AVAILABLE:
        print("- Используйте Hugging Face для embeddings (полностью бесплатно)")
    if OLLAMA_AVAILABLE:
        print("- Используйте Ollama для LLM (локально, бесплатно)")
    if together_key:
        print("- Together AI доступен для тестирования")


if __name__ == "__main__":
    check_availability()
