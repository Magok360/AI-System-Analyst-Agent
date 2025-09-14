# -*- coding: utf-8 -*-
"""
Тест списка проектов
"""

import requests
import json

def test_project_list():
    """Тестирует получение списка проектов"""
    print("🧪 ТЕСТИРОВАНИЕ СПИСКА ПРОЕКТОВ")
    print("=" * 50)
    
    try:
        response = requests.get("http://localhost:8000/api/status", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            print("✅ Статус API: 200")
            print(f"📊 Текущий проект: {data.get('current_project', 'None')}")
            print(f"📋 Загруженные проекты: {data.get('loaded_projects', [])}")
            
            db_info = data.get('database', {})
            print(f"🗄️ Всего документов: {db_info.get('total_documents', 0)}")
            print(f"📁 Количество проектов: {db_info.get('projects_count', 0)}")
            print(f"💾 База данных существует: {db_info.get('database_exists', False)}")
            
            # Проверяем, есть ли проекты в списке
            loaded_projects = data.get('loaded_projects', [])
            if loaded_projects:
                print(f"\n✅ Проекты найдены в API:")
                for i, project in enumerate(loaded_projects, 1):
                    print(f"   {i}. {project}")
            else:
                print("\n❌ Проекты не найдены в API")
                
        else:
            print(f"❌ Ошибка API: {response.status_code}")
            print(f"❌ Ответ: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Ошибка подключения: Сервер не запущен на localhost:8000")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def test_web_interface():
    """Тестирует веб-интерфейс"""
    print("\n🌐 ТЕСТИРОВАНИЕ ВЕБ-ИНТЕРФЕЙСА")
    print("=" * 50)
    
    try:
        response = requests.get("http://localhost:8000/", timeout=10)
        
        if response.status_code == 200:
            print("✅ Веб-интерфейс доступен")
            
            # Проверяем, есть ли в HTML код для обновления списка проектов
            html_content = response.text
            
            if "updateProjectsList" in html_content:
                print("✅ Функция updateProjectsList найдена в HTML")
            else:
                print("❌ Функция updateProjectsList НЕ найдена в HTML")
                
            if "loaded_projects" in html_content:
                print("✅ Код для обработки loaded_projects найден в HTML")
            else:
                print("❌ Код для обработки loaded_projects НЕ найден в HTML")
                
            if "projectSelector" in html_content:
                print("✅ Элемент projectSelector найден в HTML")
            else:
                print("❌ Элемент projectSelector НЕ найден в HTML")
                
        else:
            print(f"❌ Ошибка веб-интерфейса: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Ошибка веб-интерфейса: {e}")

if __name__ == "__main__":
    test_project_list()
    test_web_interface()
