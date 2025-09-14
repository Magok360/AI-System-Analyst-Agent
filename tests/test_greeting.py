#!/usr/bin/env python3
"""
Тест системы приветствия - только один раз
"""

from agent import ask_agent
from context_manager import context_manager

def test_greeting_system():
    """Тест системы приветствия"""
    print("🧪 ТЕСТ СИСТЕМЫ ПРИВЕТСТВИЯ")
    print("=" * 40)
    
    # Очищаем контекст для чистого теста
    context_manager.clear_context()
    
    # Первое обращение - должно быть приветствие
    print("\n📝 Первое обращение:")
    response1 = ask_agent("отрыжка")
    print(f"Ответ: {response1['content']['message']}")
    
    # Проверяем, что это приветствие
    assert "👋 Привет!" in response1['content']['message'], "Первое обращение должно содержать приветствие"
    print("✅ Первое обращение содержит приветствие")
    
    # Второе обращение - НЕ должно быть приветствие
    print("\n📝 Второе обращение:")
    response2 = ask_agent("что-то еще")
    print(f"Ответ: {response2['content']['message']}")
    
    # Проверяем, что это НЕ приветствие
    assert "👋 Привет!" not in response2['content']['message'], "Второе обращение НЕ должно содержать приветствие"
    assert "Я готов помочь" in response2['content']['message'], "Второе обращение должно быть кратким"
    print("✅ Второе обращение НЕ содержит приветствие")
    
    # Третье обращение - тоже НЕ должно быть приветствие
    print("\n📝 Третье обращение:")
    response3 = ask_agent("еще что-то")
    print(f"Ответ: {response3['content']['message']}")
    
    # Проверяем, что это НЕ приветствие
    assert "👋 Привет!" not in response3['content']['message'], "Третье обращение НЕ должно содержать приветствие"
    print("✅ Третье обращение НЕ содержит приветствие")
    
    print(f"\n🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
    print("Система приветствует только один раз!")

def test_real_question_reset():
    """Тест сброса приветствия при реальном вопросе"""
    print("\n🧪 ТЕСТ СБРОСА ПРИВЕТСТВИЯ ПРИ РЕАЛЬНОМ ВОПРОСЕ")
    print("=" * 50)
    
    # Очищаем контекст
    context_manager.clear_context()
    
    # Не-вопрос (приветствие)
    print("\n📝 Не-вопрос:")
    response1 = ask_agent("привет")
    print(f"Ответ: {response1['content']['message'][:50]}...")
    
    # Реальный вопрос - должен сбросить флаг приветствия
    print("\n📝 Реальный вопрос:")
    try:
        response2 = ask_agent("проанализируй требования")
        print("✅ Реальный вопрос обработан (может быть ошибка из-за отсутствия данных)")
    except Exception as e:
        print(f"⚠️ Ожидаемая ошибка при отсутствии данных: {str(e)[:50]}...")
    
    # Следующий не-вопрос - НЕ должен быть приветствием
    print("\n📝 Следующий не-вопрос:")
    response3 = ask_agent("что-то")
    print(f"Ответ: {response3['content']['message']}")
    
    # Проверяем, что это НЕ приветствие
    assert "👋 Привет!" not in response3['content']['message'], "После реального вопроса не должно быть приветствия"
    print("✅ После реального вопроса приветствие не повторяется")

if __name__ == "__main__":
    try:
        test_greeting_system()
        test_real_question_reset()
        print(f"\n🎉 ВСЕ ТЕСТЫ СИСТЕМЫ ПРИВЕТСТВИЯ ПРОЙДЕНЫ!")
    except Exception as e:
        print(f"\n❌ ОШИБКА В ТЕСТАХ: {e}")
        import traceback
        traceback.print_exc()
