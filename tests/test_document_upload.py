# -*- coding: utf-8 -*-
"""
Тест загрузки документов
"""

import requests
import json

def test_document_upload():
    """Тестирует загрузку документа"""
    print("🧪 ТЕСТИРОВАНИЕ ЗАГРУЗКИ ДОКУМЕНТА")
    print("=" * 50)
    
    # Создаем тестовый документ
    test_document = {
        "project_name": "Тестовый проект",
        "requirements": [
            {
                "id": "TEST-001",
                "title": "Тестовое требование",
                "description": "Это тестовое требование для проверки загрузки",
                "stakeholders": ["Тестер", "Разработчик"],
                "priority": "High"
            }
        ]
    }
    
    # Сохраняем в файл
    with open("test_document.json", "w", encoding="utf-8") as f:
        json.dump(test_document, f, ensure_ascii=False, indent=2)
    
    print("📄 Создан тестовый документ: test_document.json")
    
    # Тестируем загрузку
    try:
        with open("test_document.json", "rb") as f:
            files = {"file": ("test_document.json", f, "application/json")}
            
            response = requests.post(
                "http://localhost:8000/api/upload-document",
                files=files,
                timeout=30
            )
        
        print(f"✅ Статус: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Сообщение: {result.get('message', 'No message')}")
            print(f"✅ Проект: {result.get('project_name', 'No project')}")
            print(f"✅ Количество требований: {result.get('requirements_count', 'No count')}")
            print(f"✅ Действие: {result.get('action', 'No action')}")
        else:
            print(f"❌ Ошибка: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Ошибка подключения: Сервер не запущен на localhost:8000")
    except requests.exceptions.Timeout:
        print("❌ Таймаут: Сервер не отвечает")
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    
    # Проверяем статус API
    try:
        response = requests.get("http://localhost:8000/api/status", timeout=10)
        if response.status_code == 200:
            status = response.json()
            print(f"\n📊 Статус системы:")
            print(f"   Текущий проект: {status.get('current_project', 'None')}")
            print(f"   Загруженные проекты: {status.get('loaded_projects', [])}")
            
            db_info = status.get('database', {})
            print(f"   Всего документов: {db_info.get('total_documents', 0)}")
            print(f"   Количество проектов: {db_info.get('projects_count', 0)}")
            print(f"   База данных существует: {db_info.get('database_exists', False)}")
        else:
            print(f"❌ Ошибка получения статуса: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка получения статуса: {e}")

if __name__ == "__main__":
    test_document_upload()
