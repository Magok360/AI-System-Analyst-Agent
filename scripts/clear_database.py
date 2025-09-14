#!/usr/bin/env python3
"""
Скрипт для полной очистки базы данных ChromaDB
"""

import os
import shutil
import chromadb
from chromadb.config import Settings

def clear_database():
    """Полная очистка базы данных ChromaDB"""
    
    print("🧹 Начинаем очистку базы данных...")
    
    # Путь к базе данных
    db_path = "./chroma_db"
    
    # 1. Очищаем ChromaDB
    try:
        if os.path.exists(db_path):
            print(f"📁 Удаляем директорию базы данных: {db_path}")
            shutil.rmtree(db_path)
            print("✅ Директория базы данных удалена")
        else:
            print("ℹ️  Директория базы данных не найдена")
    except Exception as e:
        print(f"❌ Ошибка при удалении директории: {e}")
        return False
    
    # 2. Очищаем файл контекста
    context_file = "context_state.json"
    try:
        if os.path.exists(context_file):
            print(f"📄 Удаляем файл контекста: {context_file}")
            os.remove(context_file)
            print("✅ Файл контекста удален")
        else:
            print("ℹ️  Файл контекста не найден")
    except Exception as e:
        print(f"❌ Ошибка при удалении файла контекста: {e}")
        return False
    
    # 3. Создаем новую пустую базу данных
    try:
        print("🔄 Создаем новую пустую базу данных...")
        client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(allow_reset=True)
        )
        
        # Создаем пустую коллекцию
        collection = client.get_or_create_collection(name="business_requirements")
        print("✅ Новая пустая база данных создана")
        
        # Проверяем, что база пустая
        count = collection.count()
        print(f"📊 Количество документов в базе: {count}")
        
    except Exception as e:
        print(f"❌ Ошибка при создании новой базы данных: {e}")
        return False
    
    print("\n🎉 База данных полностью очищена!")
    print("📋 Теперь вы можете заново загрузить JSON файлы через веб-интерфейс")
    
    return True

if __name__ == "__main__":
    success = clear_database()
    if success:
        print("\n✅ Очистка завершена успешно!")
    else:
        print("\n❌ Произошли ошибки при очистке!")
