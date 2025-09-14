# -*- coding: utf-8 -*-
"""
Тест сырого вывода LLM
"""

import requests
import json

def test_raw_llm_output():
    """Тестирует сырой вывод LLM"""
    print("🧪 ТЕСТ СЫРОГО ВЫВОДА LLM")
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
            
            if data.get('response_type') == 'error':
                content = data.get('content', {})
                print(f"❌ Ошибка: {content.get('error', 'N/A')}")
                
                # Показываем сырой вывод LLM
                raw_output = content.get('raw_output', 'N/A')
                print(f"\n📄 Сырой вывод LLM:")
                print("-" * 40)
                print(raw_output)
                print("-" * 40)
                
                # Пытаемся распарсить JSON
                try:
                    if raw_output.startswith('```json'):
                        json_start = raw_output.find('```json') + 7
                        json_end = raw_output.find('```', json_start)
                        json_str = raw_output[json_start:json_end].strip()
                    else:
                        json_str = raw_output
                    
                    parsed_json = json.loads(json_str)
                    print(f"\n✅ JSON успешно распарсен:")
                    print(f"   response_type: {parsed_json.get('response_type', 'N/A')}")
                    print(f"   project_name: {parsed_json.get('project_name', 'N/A')}")
                    
                    content_field = parsed_json.get('content', {})
                    if isinstance(content_field, list):
                        print(f"   content: [массив из {len(content_field)} элементов]")
                        print(f"   Проблема: content должен быть словарем, а не массивом!")
                    else:
                        print(f"   content: {type(content_field)}")
                        
                except json.JSONDecodeError as e:
                    print(f"❌ Ошибка парсинга JSON: {e}")
            else:
                print(f"✅ Успешный ответ: {data}")
        else:
            print(f"❌ Ошибка HTTP: {response.text}")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    test_raw_llm_output()
