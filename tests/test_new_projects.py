# -*- coding: utf-8 -*-
"""
Тест работы с новыми проектами
"""

import requests
import json

def test_project_queries():
    """Тестирует запросы к новым проектам"""
    print("🧪 ТЕСТИРОВАНИЕ НОВЫХ ПРОЕКТОВ")
    print("=" * 50)
    
    # Тестовые запросы для каждого нового проекта
    test_cases = [
        {
            "project": "Система управления булочной",
            "queries": [
                "требования",
                "BAKERY-001",
                "управление ассортиментом",
                "планирование производства"
            ]
        },
        {
            "project": "Система управления банком", 
            "queries": [
                "требования",
                "BANK-001",
                "управление клиентами",
                "депозитные операции"
            ]
        },
        {
            "project": "Система управления баром",
            "queries": [
                "требования", 
                "BAR-001",
                "управление барной картой",
                "контроль возраста"
            ]
        },
        {
            "project": "Система управления интернет-магазином",
            "queries": [
                "требования",
                "ECOMMERCE-001", 
                "каталог товаров",
                "управление складом"
            ]
        }
    ]
    
    for test_case in test_cases:
        project = test_case["project"]
        queries = test_case["queries"]
        
        print(f"\n🏢 Проект: {project}")
        print("-" * 40)
        
        for query in queries:
            print(f"\n📝 Запрос: '{query}'")
            
            try:
                response = requests.post(
                    "http://localhost:8000/api/ask",
                    json={"question": query, "project_name": project},
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"✅ Статус: {response.status_code}")
                    print(f"✅ Тип ответа: {data.get('response_type', 'N/A')}")
                    
                    if data.get('response_type') == 'specific_requirement':
                        content = data.get('content', {})
                        print(f"✅ ID требования: {content.get('requirement_id', 'N/A')}")
                        print(f"✅ Название: {content.get('requirement_title', 'N/A')}")
                    elif data.get('response_type') == 'all_requirements_analysis':
                        print(f"✅ Анализ всех требований проекта")
                    else:
                        print(f"✅ Сообщение: {data.get('message', 'N/A')}")
                else:
                    print(f"❌ Ошибка: {response.status_code}")
                    print(f"❌ Ответ: {response.text}")
                    
            except Exception as e:
                print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    test_project_queries()
