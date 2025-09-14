"""
Тест с принудительной перезагрузкой контекста
"""

import os
import shutil
import sys

# Удаляем модуль из кэша, чтобы перезагрузить его
if 'context_manager' in sys.modules:
    del sys.modules['context_manager']

# Удаляем файл контекста
if os.path.exists("context_state.json"):
    os.remove("context_state.json")
    print("📁 Удален файл контекста")

# Импортируем модули заново
from agent import ask_agent

def test_force_reload():
    """Тестирует поведение с принудительной перезагрузкой"""
    print("🔄 ТЕСТ С ПРИНУДИТЕЛЬНОЙ ПЕРЕЗАГРУЗКОЙ")
    print("=" * 50)
    
    # Первый запрос
    print("\n📝 Первый запрос: 'привет'")
    response1 = ask_agent("привет")
    print(f"Ответ: {response1['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response1['content']['message']}")
    
    # Второй запрос
    print("\n📝 Второй запрос: 'привет'")
    response2 = ask_agent("привет")
    print(f"Ответ: {response2['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response2['content']['message']}")
    
    # Третий запрос
    print("\n📝 Третий запрос: 'отрыжка'")
    response3 = ask_agent("отрыжка")
    print(f"Ответ: {response3['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response3['content']['message']}")

if __name__ == "__main__":
    test_force_reload()
