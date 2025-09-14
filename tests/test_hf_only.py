#!/usr/bin/env python3
"""
Тест системы только с Hugging Face embeddings (без LLM)
"""

import os
import json

def test_huggingface_system():
    """Тестирует систему только с Hugging Face embeddings"""
    print("🚀 Тестирование системы с Hugging Face embeddings\n")
    
    # Устанавливаем тестовый ключ для Groq (fallback)
    os.environ["GROQ_API_KEY"] = "test_key"
    
    try:
        # Тестируем загрузку документа с Hugging Face embeddings
        print("1. Тестируем загрузку документа...")
        from vectorstore import process_and_store_document
        
        # Читаем тестовый документ
        with open("test_requirements.json", "r", encoding="utf-8") as f:
            test_data = json.load(f)
        
        # Обрабатываем документ (будет использовать Hugging Face)
        process_and_store_document(test_data)
        print("✅ Документ успешно загружен с Hugging Face embeddings")
        
        # Тестируем поиск в векторной базе
        print("\n2. Тестируем поиск в векторной базе...")
        from vectorstore import get_vectorstore
        
        vectorstore = get_vectorstore()
        retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
        
        # Ищем релевантные документы
        docs = retriever._get_relevant_documents("регистрация пользователя")
        
        print(f"✅ Найдено {len(docs)} релевантных документов")
        for i, doc in enumerate(docs):
            print(f"   Документ {i+1}: {doc.page_content[:100]}...")
        
        # Тестируем embeddings напрямую
        print("\n3. Тестируем embeddings напрямую...")
        from embeddings_alternatives import HuggingFaceEmbeddings
        
        embeddings = HuggingFaceEmbeddings()
        
        # Тестируем на русском тексте
        test_texts = [
            "Пользователь должен иметь возможность зарегистрироваться в приложении",
            "Система должна показывать список ресторанов поблизости"
        ]
        
        embeddings_list = embeddings.embed_documents(test_texts)
        query_embedding = embeddings.embed_query("регистрация пользователя")
        
        print(f"✅ Embeddings работают!")
        print(f"   - Размерность: {len(embeddings_list[0])}")
        print(f"   - Количество документов: {len(embeddings_list)}")
        print(f"   - Query embedding размер: {len(query_embedding)}")
        
        # Тестируем схожесть
        import numpy as np
        
        # Вычисляем косинусное сходство
        def cosine_similarity(a, b):
            return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
        
        similarity = cosine_similarity(embeddings_list[0], query_embedding)
        print(f"   - Схожесть с запросом: {similarity:.3f}")
        
        print("\n🎉 Все тесты прошли успешно!")
        print("✅ Система готова к работе с Hugging Face embeddings")
        print("\n💡 Для полной работы с LLM:")
        print("1. Установите Ollama: https://ollama.ai/")
        print("2. Запустите: ollama pull llama3.2:3b")
        print("3. Или получите Together AI ключ: https://together.ai/")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_huggingface_system()
