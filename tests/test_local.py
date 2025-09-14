#!/usr/bin/env python3
"""
Локальный тест системы без запуска сервера
"""

import os
import json

def test_local_system():
    """Тестирует систему локально"""
    print("🚀 Локальное тестирование системы с Groq\n")
    
    # Устанавливаем тестовый ключ
    os.environ["GROQ_API_KEY"] = "test_key"
    
    try:
        # Тестируем загрузку документа
        print("1. Тестируем загрузку документа...")
        from vectorstore import process_and_store_document
        
        # Читаем тестовый документ
        with open("test_requirements.json", "r", encoding="utf-8") as f:
            test_data = json.load(f)
        
        # Обрабатываем документ
        process_and_store_document(test_data)
        print("✅ Документ успешно загружен в векторную базу")
        
        # Тестируем вопрос к агенту
        print("\n2. Тестируем вопрос к агенту...")
        from agent import ask_agent
        
        question = "Проанализируй требования к регистрации пользователя"
        response = ask_agent(question)
        
        print("✅ Агент успешно ответил на вопрос")
        print(f"📝 Ответ: {json.dumps(response, indent=2, ensure_ascii=False)}")
        
        print("\n🎉 Все тесты прошли успешно!")
        print("Система полностью готова к работе с Groq!")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        print("\n⚠️  Для полной работы нужен реальный GROQ_API_KEY")

if __name__ == "__main__":
    test_local_system()
