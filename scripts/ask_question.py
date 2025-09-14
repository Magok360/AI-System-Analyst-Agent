#!/usr/bin/env python3
"""
Простой скрипт для задания вопросов агенту
"""

import requests
import json
import sys

def ask_agent(question: str):
    """Задает вопрос агенту через API"""
    url = "http://localhost:8000/api/ask"
    
    # Отправляем POST запрос с вопросом в теле запроса
    response = requests.post(url, json={"question": question})
    
    if response.status_code == 200:
        result = response.json()
        print("✅ Ответ получен:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return result
    else:
        print(f"❌ Ошибка: {response.status_code}")
        print(response.text)
        return None

def main():
    """Интерактивный режим для вопросов"""
    print("🤖 Система анализа бизнес-требований")
    print("=" * 50)
    
    while True:
        print("\n💬 Введите ваш вопрос (или 'exit' для выхода):")
        question = input("> ").strip()
        
        if question.lower() in ['exit', 'quit', 'выход']:
            print("👋 До свидания!")
            break
        
        if not question:
            print("❌ Вопрос не может быть пустым!")
            continue
        
        print(f"\n🔍 Анализирую: {question}")
        print("-" * 50)
        
        ask_agent(question)

if __name__ == "__main__":
    # Пример использования
    if len(sys.argv) > 1:
        # Если передан аргумент - используем его как вопрос
        question = " ".join(sys.argv[1:])
        ask_agent(question)
    else:
        # Интерактивный режим
        main()
