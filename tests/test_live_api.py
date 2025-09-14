# -*- coding: utf-8 -*-
"""
Тест живого API для проверки работы веб-интерфейса
"""

import requests
import json

def test_live_api():
    """Тестирует живой API сервер"""
    print("🧪 ТЕСТИРОВАНИЕ ЖИВОГО API")
    print("=" * 50)
    
    # URL API
    api_url = "http://localhost:8000/api/ask"
    
    # Тестовые запросы
    test_queries = [
        "требования",
        "требования?",
        "BR-001",
        "привет"
    ]
    
    for query in test_queries:
        print(f"\n📝 Запрос: '{query}'")
        print("-" * 30)
        
        try:
            # Отправляем запрос к API
            response = requests.post(
                api_url,
                json={"question": query},
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Статус: {response.status_code}")
                print(f"✅ Тип ответа: {result.get('response_type', 'unknown')}")
                
                if 'content' in result:
                    content = result['content']
                    if 'message' in content:
                        print(f"💬 Сообщение: {content['message'][:100]}...")
                    elif 'summary' in content:
                        print(f"📋 Резюме: {content['summary'][:100]}...")
                    elif 'answer' in content:
                        print(f"💡 Ответ: {content['answer'][:100]}...")
                
                # Проверяем правильность обработки
                if query in ["требования", "требования?", "BR-001"]:
                    if result.get('response_type') == 'non_question':
                        print("❌ ОШИБКА: Запрос о требованиях обработан как не-вопрос!")
                    else:
                        print("✅ Запрос о требованиях правильно обработан как вопрос")
                elif query == "привет":
                    if result.get('response_type') == 'non_question':
                        print("✅ Приветствие правильно обработано как не-вопрос")
                    else:
                        print("ℹ️ Приветствие обработано как вопрос")
                        
            else:
                print(f"❌ Ошибка HTTP: {response.status_code}")
                print(f"❌ Ответ: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("❌ Ошибка подключения: Сервер не запущен на localhost:8000")
        except requests.exceptions.Timeout:
            print("❌ Таймаут: Сервер не отвечает")
        except Exception as e:
            print(f"❌ Ошибка: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    test_live_api()
