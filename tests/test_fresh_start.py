"""
Тест с чистого старта (имитация веб-интерфейса)
"""

import os
import shutil
from agent import ask_agent

def test_fresh_start():
    """Тестирует поведение с чистого старта"""
    print("🔄 ТЕСТ С ЧИСТОГО СТАРТА")
    print("=" * 40)
    
    # Сохраняем текущий файл контекста
    if os.path.exists("context_state.json"):
        shutil.copy("context_state.json", "context_state_backup.json")
        os.remove("context_state.json")
        print("📁 Удален файл контекста для имитации чистого старта")
    
    # Имитируем первый запрос (как в веб-интерфейсе)
    print("\n📝 Первый запрос: 'привет'")
    response1 = ask_agent("привет")
    print(f"Ответ: {response1['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response1['content']['message']}")
    
    # Имитируем второй запрос
    print("\n📝 Второй запрос: 'привет'")
    response2 = ask_agent("привет")
    print(f"Ответ: {response2['content']['message'][:100]}...")
    print(f"Содержит приветствие: {'👋' in response2['content']['message']}")
    
    # Восстанавливаем файл контекста
    if os.path.exists("context_state_backup.json"):
        shutil.copy("context_state_backup.json", "context_state.json")
        os.remove("context_state_backup.json")
        print("\n📁 Восстановлен файл контекста")

if __name__ == "__main__":
    test_fresh_start()
