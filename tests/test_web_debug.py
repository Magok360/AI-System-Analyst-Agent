"""
Тест для отладки веб-интерфейса
"""

from agent import ask_agent

def test_web_debug():
    """Тестирует поведение с подробным логированием"""
    print("🌐 ОТЛАДКА ВЕБ-ИНТЕРФЕЙСА")
    print("=" * 40)
    
    # Тест 1: Первое сообщение
    print("\n📝 Тест 1: 'привет'")
    response1 = ask_agent("привет")
    print(f"Ответ: {response1['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response1['content']['message']}")
    
    # Тест 2: Второе сообщение
    print("\n📝 Тест 2: 'привет'")
    response2 = ask_agent("привет")
    print(f"Ответ: {response2['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response2['content']['message']}")
    
    # Тест 3: Третье сообщение
    print("\n📝 Тест 3: 'куук'")
    response3 = ask_agent("куук")
    print(f"Ответ: {response3['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response3['content']['message']}")

if __name__ == "__main__":
    test_web_debug()
