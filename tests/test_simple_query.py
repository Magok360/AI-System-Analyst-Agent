# -*- coding: utf-8 -*-
"""
Простой тест запроса
"""

import requests
import json

def test_simple_query():
    """Тестирует простой запрос"""
    print("🧪 ПРОСТОЙ ТЕСТ ЗАПРОСА")
    print("=" * 40)
    
    try:
        response = requests.post(
            "http://localhost:8000/api/ask",
            json={
                "question": "требования",
                "project_name": "Система управления булочной"
            },
            timeout=60
        )
        
        print(f"✅ Статус: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Тип ответа: {data.get('response_type', 'N/A')}")
            print(f"✅ Проект: {data.get('project_name', 'N/A')}")
            
            if data.get('response_type') == 'error':
                print(f"❌ Ошибка в ответе: {data.get('content', {}).get('error', 'N/A')}")
            elif data.get('response_type') == 'all_requirements_analysis':
                print(f"✅ Успешно получен анализ всех требований!")
                content = data.get('content', {})
                print(f"✅ Резюме: {content.get('summary', 'N/A')}")
                analysis_results = content.get('analysis_results', [])
                print(f"✅ Количество требований: {len(analysis_results)}")
            else:
                print(f"✅ Содержимое: {data.get('content', {})}")
        else:
            print(f"❌ Ошибка: {response.text}")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    test_simple_query()
