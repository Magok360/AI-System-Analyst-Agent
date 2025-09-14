"""
Тест новых API endpoints
"""

import requests
import json

def test_api_endpoints():
    """Тестирует новые API endpoints"""
    print("🌐 ТЕСТ API ENDPOINTS")
    print("=" * 40)
    
    base_url = "http://localhost:8000"
    
    # Тест 1: Проверка статуса API
    print("\n📊 Тест 1: Статус API")
    try:
        response = requests.get(f"{base_url}/api/status")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API работает")
            print(f"  Текущий проект: {data.get('current_project')}")
            print(f"  Загруженные проекты: {data.get('loaded_projects')}")
            print(f"  База данных:")
            db_info = data.get('database', {})
            print(f"    - Документов: {db_info.get('total_documents')}")
            print(f"    - Проектов: {db_info.get('projects_count')}")
            print(f"    - Существует: {db_info.get('database_exists')}")
        else:
            print(f"❌ Ошибка API: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
    
    # Тест 2: Проверка статуса конкретного проекта
    print("\n📋 Тест 2: Статус проекта")
    test_project = "Система управления заказами"
    try:
        response = requests.get(f"{base_url}/api/check-project/{test_project}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Проект: {data.get('project_name')}")
            status = data.get('status', {})
            print(f"  Загружен: {status.get('is_loaded')}")
            print(f"  Документов: {status.get('document_count')}")
            print(f"  Нужна перезагрузка: {status.get('reload_needed')}")
            print(f"  Сообщение: {status.get('message')}")
        else:
            print(f"❌ Ошибка API: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
    
    # Тест 3: Проверка несуществующего проекта
    print("\n📋 Тест 3: Несуществующий проект")
    test_project = "Несуществующий проект"
    try:
        response = requests.get(f"{base_url}/api/check-project/{test_project}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Проект: {data.get('project_name')}")
            status = data.get('status', {})
            print(f"  Загружен: {status.get('is_loaded')}")
            print(f"  Документов: {status.get('document_count')}")
            print(f"  Нужна перезагрузка: {status.get('reload_needed')}")
            print(f"  Сообщение: {status.get('message')}")
        else:
            print(f"❌ Ошибка API: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
    
    print("\n🎉 ТЕСТ ЗАВЕРШЕН!")
    print("💡 Для полного тестирования запустите сервер: python main.py")

if __name__ == "__main__":
    test_api_endpoints()
