"""
Тест сохранения контекста между запусками
"""

from agent import ask_agent
from context_manager import context_manager

def test_context_persistence():
    """Тестирует сохранение контекста между запусками"""
    print("🧪 ТЕСТ СОХРАНЕНИЯ КОНТЕКСТА")
    print("=" * 40)
    
    # НЕ очищаем контекст - используем существующий
    
    # Тест 1: Проверяем, что это НЕ первое сообщение
    print("\n📝 Тест 1: Проверка состояния контекста")
    print(f"Первое взаимодействие: {context_manager.is_first_message()}")
    print(f"История сообщений: {len(context_manager.conversation_history)}")
    
    # Тест 2: Отправляем невалидное сообщение (НЕ должно быть приветствие)
    print("\n📝 Тест 2: Невалидное сообщение 'отрыжка' (должно быть БЕЗ приветствия)")
    response = ask_agent("отрыжка")
    print(f"Ответ: {response['content']['message']}")
    print(f"Содержит приветствие: {'👋' in response['content']['message']}")
    
    # Тест 3: Еще одно невалидное сообщение
    print("\n📝 Тест 3: Еще одно невалидное сообщение 'брр'")
    response2 = ask_agent("брр")
    print(f"Ответ: {response2['content']['message']}")
    print(f"Содержит приветствие: {'👋' in response2['content']['message']}")
    
    print("\n🎉 ТЕСТ ЗАВЕРШЕН!")
    print("Если контекст сохраняется, то приветствие должно быть только при первом запуске")

if __name__ == "__main__":
    test_context_persistence()
