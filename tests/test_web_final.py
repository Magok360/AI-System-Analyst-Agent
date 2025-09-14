"""
Финальный тест для веб-интерфейса
"""

import os
import shutil
import sys

# Удаляем модуль из кэша
if 'context_manager' in sys.modules:
    del sys.modules['context_manager']

# Имитируем работу из другой директории
original_cwd = os.getcwd()
test_dir = "test_web_dir"

# Создаем тестовую директорию
if not os.path.exists(test_dir):
    os.makedirs(test_dir)

# Переходим в тестовую директорию
os.chdir(test_dir)

print(f"🌐 ФИНАЛЬНЫЙ ТЕСТ ВЕБ-ИНТЕРФЕЙСА")
print(f"Рабочая директория: {os.getcwd()}")
print("=" * 50)

# Импортируем модули
from agent import ask_agent

# Тест 1: Первое сообщение (должно быть приветствие)
print("\n📝 Тест 1: 'привет' (первое сообщение)")
response1 = ask_agent("привет")
print(f"Ответ: {response1['content']['message'][:100]}...")
print(f"Содержит приветствие: {'👋' in response1['content']['message']}")

# Тест 2: Второе сообщение (НЕ должно быть приветствие)
print("\n📝 Тест 2: 'привет' (второе сообщение)")
response2 = ask_agent("привет")
print(f"Ответ: {response2['content']['message'][:100]}...")
print(f"Содержит приветствие: {'👋' in response2['content']['message']}")

# Тест 3: Третье сообщение (НЕ должно быть приветствие)
print("\n📝 Тест 3: 'куук' (третье сообщение)")
response3 = ask_agent("куук")
print(f"Ответ: {response3['content']['message'][:100]}...")
print(f"Содержит приветствие: {'👋' in response3['content']['message']}")

# Возвращаемся в исходную директорию
os.chdir(original_cwd)

# Очищаем тестовую директорию
if os.path.exists(test_dir):
    shutil.rmtree(test_dir)

print("\n🎉 ТЕСТ ЗАВЕРШЕН!")

if response1['content']['message'].count('👋') == 1 and response2['content']['message'].count('👋') == 0 and response3['content']['message'].count('👋') == 0:
    print("✅ УСПЕХ: Система работает правильно!")
else:
    print("❌ ОШИБКА: Система работает неправильно!")
