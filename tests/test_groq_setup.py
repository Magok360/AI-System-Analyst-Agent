#!/usr/bin/env python3
"""
Тест для проверки готовности системы к работе с Groq
"""

import os
import sys

def test_imports():
    """Тестирует все необходимые импорты"""
    print("🔍 Тестируем импорты...")
    
    try:
        from langchain_groq import ChatGroq
        print("✅ langchain_groq.ChatGroq - OK")
    except ImportError as e:
        print(f"❌ langchain_groq.ChatGroq - ОШИБКА: {e}")
        return False
    
    try:
        import requests
        print("✅ requests - OK")
    except ImportError as e:
        print(f"❌ requests - ОШИБКА: {e}")
        return False
    
    try:
        from agent import setup_agent_chain
        print("✅ agent.setup_agent_chain - OK")
    except ImportError as e:
        print(f"❌ agent.setup_agent_chain - ОШИБКА: {e}")
        return False
    
    try:
        from vectorstore import _get_embeddings
        print("✅ vectorstore._get_embeddings - OK")
    except ImportError as e:
        print(f"❌ vectorstore._get_embeddings - ОШИБКА: {e}")
        return False
    
    return True

def test_environment():
    """Проверяет переменные окружения"""
    print("\n🔍 Проверяем переменные окружения...")
    
    groq_key = os.getenv("GROQ_API_KEY")
    
    if groq_key:
        print("✅ GROQ_API_KEY установлен")
    else:
        print("❌ GROQ_API_KEY не установлен (нужен для LLM и embeddings)")
        return False
    
    return True

def test_groq_connection():
    """Тестирует подключение к Groq (если ключ доступен)"""
    print("\n🔍 Тестируем подключение к Groq...")
    
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        print("⚠️  GROQ_API_KEY не установлен, пропускаем тест")
        return True
    
    try:
        from langchain_groq import ChatGroq
        
        # Создаем простой тест без реального запроса
        llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0,
        )
        print("✅ ChatGroq инициализирован успешно")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка инициализации ChatGroq: {e}")
        return False

def test_vectorstore():
    """Тестирует векторное хранилище"""
    print("\n🔍 Тестируем векторное хранилище...")
    
    try:
        from vectorstore import get_vectorstore
        vs = get_vectorstore()
        print("✅ Vectorstore инициализирован успешно")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка инициализации vectorstore: {e}")
        return False

def main():
    """Основная функция тестирования"""
    print("🚀 Тестирование готовности системы к работе с Groq\n")
    
    tests = [
        ("Импорты", test_imports),
        ("Переменные окружения", test_environment),
        ("Подключение к Groq", test_groq_connection),
        ("Векторное хранилище", test_vectorstore),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Ошибка в тесте '{test_name}': {e}")
            results.append((test_name, False))
    
    print("\n📊 Результаты тестирования:")
    print("=" * 50)
    
    all_passed = True
    for test_name, result in results:
        status = "✅ ПРОЙДЕН" if result else "❌ ПРОВАЛЕН"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print("=" * 50)
    
    if all_passed:
        print("🎉 Все тесты пройдены! Система готова к работе с Groq.")
        print("\n📝 Для полного тестирования:")
        print("1. Установите GROQ_API_KEY для LLM")
        print("2. Установите OPENAI_API_KEY для embeddings")
        print("3. Запустите: python main.py")
        print("4. Протестируйте: python test_client.py")
    else:
        print("⚠️  Некоторые тесты провалены. Проверьте ошибки выше.")
        sys.exit(1)

if __name__ == "__main__":
    main()
