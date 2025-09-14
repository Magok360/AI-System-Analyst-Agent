# -*- coding: utf-8 -*-
"""
Тест загрузки новых документов
"""

import requests
import json
import os

def upload_document(file_path):
    """Загружает документ на сервер"""
    try:
        with open(file_path, "rb") as f:
            files = {"file": (os.path.basename(file_path), f, "application/json")}
            
            response = requests.post(
                "http://localhost:8000/api/upload-document",
                files=files,
                timeout=30
            )
        
        return response
        
    except Exception as e:
        print(f"❌ Ошибка загрузки {file_path}: {e}")
        return None

def test_new_documents():
    """Тестирует загрузку новых документов"""
    print("🧪 ТЕСТИРОВАНИЕ ЗАГРУЗКИ НОВЫХ ДОКУМЕНТОВ")
    print("=" * 60)
    
    # Список новых документов
    documents = [
        "bakery_requirements.json",
        "bank_requirements.json", 
        "bar_requirements.json",
        "ecommerce_requirements.json"
    ]
    
    results = []
    
    for doc in documents:
        print(f"\n📄 Загрузка: {doc}")
        print("-" * 40)
        
        if not os.path.exists(doc):
            print(f"❌ Файл {doc} не найден")
            continue
            
        response = upload_document(doc)
        
        if response:
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Статус: {response.status_code}")
                print(f"✅ Проект: {result.get('project_name', 'N/A')}")
                print(f"✅ Требований: {result.get('requirements_count', 'N/A')}")
                print(f"✅ Действие: {result.get('action', 'N/A')}")
                print(f"✅ Сообщение: {result.get('message', 'N/A')}")
                
                results.append({
                    'file': doc,
                    'status': 'success',
                    'project': result.get('project_name'),
                    'requirements': result.get('requirements_count'),
                    'action': result.get('action')
                })
            else:
                print(f"❌ Ошибка: {response.status_code}")
                print(f"❌ Ответ: {response.text}")
                results.append({
                    'file': doc,
                    'status': 'error',
                    'error': response.text
                })
        else:
            results.append({
                'file': doc,
                'status': 'failed'
            })
    
    # Итоговый отчет
    print(f"\n📊 ИТОГОВЫЙ ОТЧЕТ")
    print("=" * 60)
    
    success_count = sum(1 for r in results if r['status'] == 'success')
    error_count = sum(1 for r in results if r['status'] == 'error')
    failed_count = sum(1 for r in results if r['status'] == 'failed')
    
    print(f"✅ Успешно загружено: {success_count}")
    print(f"❌ Ошибок: {error_count}")
    print(f"💥 Не удалось загрузить: {failed_count}")
    
    if success_count > 0:
        print(f"\n📋 Успешно загруженные проекты:")
        for result in results:
            if result['status'] == 'success':
                print(f"   • {result['project']} ({result['requirements']} требований)")
    
    # Проверяем общий статус системы
    print(f"\n🔍 ПРОВЕРКА СТАТУСА СИСТЕМЫ")
    print("-" * 40)
    
    try:
        response = requests.get("http://localhost:8000/api/status", timeout=30)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Всего проектов: {len(data.get('loaded_projects', []))}")
            print(f"✅ Всего документов: {data.get('database', {}).get('total_documents', 0)}")
            print(f"✅ Текущий проект: {data.get('current_project', 'None')}")
            
            print(f"\n📋 Все загруженные проекты:")
            for i, project in enumerate(data.get('loaded_projects', []), 1):
                print(f"   {i}. {project}")
        else:
            print(f"❌ Ошибка получения статуса: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка проверки статуса: {e}")

if __name__ == "__main__":
    test_new_documents()
