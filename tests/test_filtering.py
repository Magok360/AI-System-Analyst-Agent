# -*- coding: utf-8 -*-
"""
Тест фильтрации по проекту
"""

from vectorstore import get_vectorstore
import json

def test_project_filtering():
    """Тестирует фильтрацию по проекту"""
    print("🧪 ТЕСТ ФИЛЬТРАЦИИ ПО ПРОЕКТУ")
    print("=" * 50)
    
    # Тестируем фильтрацию для разных проектов
    test_projects = [
        "Система управления булочной",
        "Система управления банком", 
        "Система управления баром",
        "Система управления интернет-магазином"
    ]
    
    for project_name in test_projects:
        print(f"\n🏢 Проект: {project_name}")
        print("-" * 40)
        
        try:
            # Получаем векторное хранилище с фильтром
            vectorstore = get_vectorstore(project_name=project_name)
            retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
            
            # Делаем запрос
            docs = retriever._get_relevant_documents("требования")
            
            print(f"✅ Найдено документов: {len(docs)}")
            
            # Анализируем содержимое
            project_names = set()
            requirement_ids = set()
            
            for doc in docs:
                # Извлекаем метаданные
                if hasattr(doc, 'metadata') and doc.metadata:
                    project_name_from_meta = doc.metadata.get('project_name', 'Unknown')
                    project_names.add(project_name_from_meta)
                
                # Извлекаем ID требований из текста
                content = doc.page_content
                if 'Requirement ID:' in content:
                    lines = content.split('\n')
                    for line in lines:
                        if 'Requirement ID:' in line:
                            req_id = line.split('Requirement ID:')[1].strip()
                            requirement_ids.add(req_id)
                            break
            
            print(f"📋 Проекты в результатах: {list(project_names)}")
            print(f"📋 ID требований: {list(requirement_ids)}")
            
            # Проверяем правильность фильтрации
            if len(project_names) == 1 and list(project_names)[0] == project_name:
                print(f"✅ Фильтрация работает правильно!")
            else:
                print(f"❌ Фильтрация НЕ работает! Ожидался проект '{project_name}', получены: {list(project_names)}")
                
        except Exception as e:
            print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    test_project_filtering()
