# mcp-server/server.py
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Embedding, EmbeddingResult
import chromadb
from chromadb.config import Settings

# Инициализируем MCP сервер
app = Server("chroma-db-server")

# Инициализируем клиент Chroma
chroma_client = chromadb.PersistentClient(
    path="./chroma_db", 
    settings=Settings(allow_reset=True)
)
collection = chroma_client.get_or_create_collection(name="business_requirements")

# Регистрируем ресурсы (например, список доступных коллекций)
@app.list_resources()
async def handle_list_resources() -> list[str]:
    """Возвращает список доступных ресурсов (коллекций) в БД."""
    return [f"collection_{coll.name}" for coll in chroma_client.list_collections()]

# Регистрируем инструменты (tools) - функции, которые может вызывать LLM
@app.tool()
async def query_collection(query_text: str, n_results: int = 3) -> list[str]:
    """
    Выполняет семантический поиск в векторной БД по текстовому запросу.

    Args:
        query_text (str): Текст запроса для поиска.
        n_results (int): Количество возвращаемых результатов.

    Returns:
        list[str]: Список найденных релевантных текстовых фрагментов.
    """
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    # results['documents'] возвращает список списков, берем первый
    return results['documents'][0] if results['documents'] else []

@app.tool()
async def add_documents(documents: list[str]) -> str:
    """
    Добавляет текстовые документы в векторную базу данных.

    Args:
        documents (list[str]): Список текстовых документов для добавления.

    Returns:
        str: Подтверждение успешного добавления.
    """
    # Генерируем ID для документов (упрощенный вариант)
    ids = [f"doc_{i}" for i in range(len(documents))]
    collection.add(
        documents=documents,
        ids=ids
    )
    return f"Successfully added {len(documents)} documents."

if __name__ == "__main__":
    # Запускаем сервер на stdio (стандартный ввод/вывод)
    # Это режим, в котором ожидает работать клиент (например, Cursor)
    stdio_server(app)