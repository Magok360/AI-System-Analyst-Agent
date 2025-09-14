"""
Тест имитации веб-запросов
"""

from agent import ask_agent

def simulate_web_requests():
    """Имитирует несколько веб-запросов подряд"""
    print("🌐 ИМИТАЦИЯ ВЕБ-ЗАПРОСОВ")
    print("=" * 40)
    
    # Имитируем несколько запросов подряд (как в веб-интерфейсе)
    requests = ["привет", "привет", "привет", "отрыжка", "брр"]
    
    for i, request in enumerate(requests, 1):
        print(f"\n📝 Запрос {i}: '{request}'")
        response = ask_agent(request)
        
        message = response['content']['message']
        has_greeting = '👋' in message
        
        print(f"Ответ: {message[:100]}...")
        print(f"Содержит приветствие: {has_greeting}")
        print(f"Тип ответа: {response['response_type']}")
        
        if i == 1 and not has_greeting:
            print("❌ ОШИБКА: Первый запрос должен содержать приветствие!")
        elif i > 1 and has_greeting:
            print("❌ ОШИБКА: Повторные запросы НЕ должны содержать приветствие!")
        else:
            print("✅ OK")

if __name__ == "__main__":
    simulate_web_requests()
