# -*- coding: utf-8 -*-
"""
Тест метаданных в базе данных
"""

from vectorstore import _ensure_collection
import json

def test_metadata():
    """Тестирует метаданные в базе данных"""
    print("🧪 ТЕСТ МЕТАДАННЫХ В БАЗЕ ДАННЫХ")
    print("=" * 50)
    
    try:
        collection = _ensure_collection()
        
        # Получаем все документы с метаданными
        results = collection.get()
        
        print(f"✅ Всего документов в базе: {len(results['ids'])}")
        
        # Анализируем метаданные
        project_names = set()
        metadata_count = 0
        
        if 'metadatas' in results and results['metadatas']:
            for i, metadata in enumerate(results['metadatas']):
                if metadata:
                    metadata_count += 1
                    project_name = metadata.get('project_name', 'Unknown')
                    project_names.add(project_name)
                    
                    if i < 5:  # Показываем первые 5 метаданных
                        print(f"📋 Документ {i+1}: {metadata}")
        
        print(f"\n📊 Статистика:")
        print(f"   Документов с метаданными: {metadata_count}")
        print(f"   Уникальных проектов: {len(project_names)}")
        print(f"   Проекты: {list(project_names)}")
        
        # Тестируем фильтрацию напрямую
        print(f"\n🔍 ТЕСТ ПРЯМОЙ ФИЛЬТРАЦИИ:")
        for project_name in list(project_names)[:3]:  # Тестируем первые 3 проекта
            print(f"\n🏢 Проект: {project_name}")
            
            filtered_results = collection.get(
                where={"project_name": project_name}
            )
            
            print(f"   Найдено документов: {len(filtered_results['ids'])}")
            
            if filtered_results['ids']:
                # Показываем первые несколько ID требований
                req_ids = []
                for doc in filtered_results['documents'][:3]:
                    if 'Requirement ID:' in doc:
                        req_id = doc.split('Requirement ID:')[1].split('\n')[0].strip()
                        req_ids.append(req_id)
                
                print(f"   ID требований: {req_ids}")
            else:
                print(f"   ❌ Документы не найдены!")
                
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_metadata()
