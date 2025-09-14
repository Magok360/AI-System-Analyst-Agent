"""
Тест с сбросом контекста
"""

from agent import ask_agent

def test_reset_context():
    """Тестирует поведение с сбросом контекста"""
    print("🔄 ТЕСТ С СБРОСОМ КОНТЕКСТА")
    print("=" * 40)
    
    # Тест 1: Первое сообщение с сбросом контекста (должно быть приветствие)
    print("\n📝 Тест 1: 'привет' с сбросом контекста")
    response1 = ask_agent("привет", reset_context=True)
    print(f"Ответ: {response1['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response1['content']['message']}")
    
    # Тест 2: Второе сообщение БЕЗ сброса контекста (НЕ должно быть приветствие)
    print("\n📝 Тест 2: 'привет' БЕЗ сброса контекста")
    response2 = ask_agent("привет")
    print(f"Ответ: {response2['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response2['content']['message']}")
    
    # Тест 3: Третье сообщение БЕЗ сброса контекста (НЕ должно быть приветствие)
    print("\n📝 Тест 3: 'куук' БЕЗ сброса контекста")
    response3 = ask_agent("куук")
    print(f"Ответ: {response3['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response3['content']['message']}")
    
    print("\n🎉 ТЕСТ ЗАВЕРШЕН!")
    
    if response1['content']['message'].count('👋') == 1 and response2['content']['message'].count('👋') == 0 and response3['content']['message'].count('👋') == 0:
        print("✅ УСПЕХ: Система работает правильно!")
    else:
        print("❌ ОШИБКА: Система работает неправильно!")

if __name__ == "__main__":
    test_reset_context()
