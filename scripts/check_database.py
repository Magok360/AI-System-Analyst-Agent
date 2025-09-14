"""
Проверка содержимого базы данных ChromaDB
"""

import chromadb
from chromadb.config import Settings
import os

def check_database():
    """Проверяет содержимое базы данных"""
    print("🔍 ПРОВЕРКА БАЗЫ ДАННЫХ CHROMADB")
    print("=" * 40)
    
    # Подключаемся к базе данных
    client = chromadb.PersistentClient(
        path=os.path.join(os.getcwd(), "chroma_db"),
        settings=Settings(allow_reset=True),
    )
    
    # Получаем список коллекций
    collections = client.list_collections()
    print(f"📁 Коллекции в базе данных: {len(collections)}")
    
    for collection in collections:
        print(f"  - {collection.name}")
    
    # Проверяем коллекцию business_requirements
    try:
        collection = client.get_collection("business_requirements")
        count = collection.count()
        print(f"\n📊 Коллекция 'business_requirements':")
        print(f"  - Количество документов: {count}")
        
        if count > 0:
            # Получаем первые несколько документов
            results = collection.get(limit=3)
            print(f"  - Первые документы:")
            for i, doc in enumerate(results['documents'][:3]):
                print(f"    {i+1}. {doc[:100]}...")
            
            # Проверяем метаданные
            if 'metadatas' in results and results['metadatas']:
                print(f"  - Метаданные:")
                for i, metadata in enumerate(results['metadatas'][:3]):
                    print(f"    {i+1}. {metadata}")
        else:
            print("  - База данных пуста")
            
    except Exception as e:
        print(f"❌ Ошибка при проверке коллекции: {e}")
    
    print("\n🎉 ПРОВЕРКА ЗАВЕРШЕНА!")

if __name__ == "__main__":
    check_database()
