#!/usr/bin/env python3
"""
Тест альтернативных провайдеров embeddings и LLM
"""

import os
import json

def test_huggingface_embeddings():
    """Тестирует Hugging Face embeddings"""
    print("🔍 Тестируем Hugging Face embeddings...")
    
    try:
        from embeddings_alternatives import HuggingFaceEmbeddings
        
        # Создаем провайдер
        embeddings = HuggingFaceEmbeddings()
        
        # Тестируем на простом тексте
        test_texts = [
            "Пользователь должен иметь возможность зарегистрироваться",
            "Система должна показывать список ресторанов"
        ]
        
        # Генерируем embeddings
        embeddings_list = embeddings.embed_documents(test_texts)
        query_embedding = embeddings.embed_query("регистрация пользователя")
        
        print(f"✅ Hugging Face embeddings работают!")
        print(f"   - Размерность: {len(embeddings_list[0])}")
        print(f"   - Количество документов: {len(embeddings_list)}")
        print(f"   - Query embedding размер: {len(query_embedding)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка Hugging Face embeddings: {e}")
        return False

def test_ollama_llm():
    """Тестирует Ollama LLM (если доступен)"""
    print("\n🔍 Тестируем Ollama LLM...")
    
    try:
        from embeddings_alternatives import OllamaLLM
        
        # Создаем провайдер
        llm_provider = OllamaLLM()
        llm = llm_provider.get_llm()
        
        # Простой тест
        response = llm.invoke("Привет! Ответь коротко: как дела?")
        
        print(f"✅ Ollama LLM работает!")
        print(f"   - Ответ: {response}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ollama LLM недоступен: {e}")
        print("   💡 Для использования Ollama:")
        print("   1. Установите Ollama: https://ollama.ai/")
        print("   2. Запустите: ollama pull llama3.2:3b")
        print("   3. Убедитесь, что Ollama работает на localhost:11434")
        return False

def test_together_ai():
    """Тестирует Together AI (если ключ доступен)"""
    print("\n🔍 Тестируем Together AI...")
    
    together_key = os.getenv("TOGETHER_API_KEY")
    if not together_key:
        print("❌ TOGETHER_API_KEY не установлен")
        print("   💡 Получите бесплатный ключ на: https://together.ai/")
        return False
    
    try:
        from embeddings_alternatives import TogetherAIEmbeddings, TogetherAILLM
        
        # Тестируем embeddings
        embeddings = TogetherAIEmbeddings()
        test_embedding = embeddings.embed_query("тестовый текст")
        
        print(f"✅ Together AI embeddings работают!")
        print(f"   - Размерность: {len(test_embedding)}")
        
        # Тестируем LLM
        llm_provider = TogetherAILLM()
        llm = llm_provider.get_llm()
        
        response = llm.invoke("Привет! Ответь коротко.")
        print(f"✅ Together AI LLM работает!")
        print(f"   - Ответ: {response}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка Together AI: {e}")
        return False

def test_integration():
    """Тестирует интеграцию с основной системой"""
    print("\n🔍 Тестируем интеграцию с системой...")
    
    try:
        # Тестируем загрузку документа с Hugging Face embeddings
        from vectorstore import process_and_store_document
        
        # Читаем тестовый документ
        with open("test_requirements.json", "r", encoding="utf-8") as f:
            test_data = json.load(f)
        
        # Обрабатываем документ (будет использовать Hugging Face)
        process_and_store_document(test_data)
        print("✅ Документ успешно загружен с альтернативными embeddings")
        
        # Тестируем агента
        from agent import ask_agent
        
        question = "Проанализируй требования к регистрации пользователя"
        response = ask_agent(question)
        
        print("✅ Агент успешно ответил с альтернативными провайдерами")
        print(f"   - Ответ получен: {'project_name' in response}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка интеграции: {e}")
        return False

def main():
    """Основная функция тестирования"""
    print("🚀 Тестирование альтернативных провайдеров\n")
    
    # Устанавливаем тестовый ключ для Groq (fallback)
    os.environ["GROQ_API_KEY"] = "test_key"
    
    tests = [
        ("Hugging Face Embeddings", test_huggingface_embeddings),
        ("Ollama LLM", test_ollama_llm),
        ("Together AI", test_together_ai),
        ("Интеграция системы", test_integration),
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
        print("🎉 Все тесты пройдены! Альтернативы работают.")
    else:
        print("⚠️  Некоторые тесты провалены.")
        print("\n💡 Рекомендации:")
        print("1. Установите: pip install sentence-transformers transformers torch")
        print("2. Для Ollama: установите Ollama и запустите модель")
        print("3. Для Together AI: получите бесплатный API ключ")
        print("4. Система автоматически выберет лучший доступный провайдер")

if __name__ == "__main__":
    main()
