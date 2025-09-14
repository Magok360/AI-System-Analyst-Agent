#!/usr/bin/env python3
"""
Тестирование адаптивных ответов агента
"""

import requests
import json
import time

def test_question_types():
    """Тестирует различные типы вопросов"""
    
    base_url = "http://localhost:8000"
    
    # Тестовые вопросы разных типов
    test_questions = [
        {
            "type": "analysis",
            "question": "Проанализируй все требования проекта",
            "description": "Полный анализ всех требований"
        },
        {
            "type": "question_answer", 
            "question": "Что такое система управления заказами?",
            "description": "Ответ на конкретный вопрос"
        },
        {
            "type": "comparison",
            "question": "Сравни требования BR-001 и BR-002",
            "description": "Сравнение двух требований"
        },
        {
            "type": "summary",
            "question": "Дай краткое резюме проекта",
            "description": "Краткое резюме"
        },
        {
            "type": "specific_requirement",
            "question": "Расскажи подробно о требовании BR-001",
            "description": "Анализ конкретного требования"
        },
        {
            "type": "question_answer",
            "question": "Какие стейкхолдеры участвуют в проекте?",
            "description": "Ответ на вопрос о стейкхолдерах"
        }
    ]
    
    print("🤖 Тестирование адаптивных ответов агента")
    print("=" * 60)
    
    for i, test_case in enumerate(test_questions, 1):
        print(f"\n📝 Тест {i}: {test_case['description']}")
        print(f"Тип: {test_case['type']}")
        print(f"Вопрос: {test_case['question']}")
        print("-" * 40)
        
        try:
            # Отправляем вопрос
            response = requests.post(
                f"{base_url}/api/ask",
                headers={"Content-Type": "application/json"},
                json={"question": test_case["question"]},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                
                # Проверяем тип ответа
                response_type = result.get("response_type", "unknown")
                print(f"✅ Получен ответ типа: {response_type}")
                
                # Выводим краткую информацию о содержимом
                content = result.get("content", {})
                if response_type == "question_answer":
                    print(f"📋 Ответ: {content.get('answer', 'N/A')[:100]}...")
                    print(f"🎯 Уверенность: {content.get('confidence', 'N/A')}")
                elif response_type == "analysis":
                    summary = content.get("summary", "N/A")
                    print(f"📋 Резюме: {summary[:100]}...")
                    analysis_count = len(content.get("analysis_results", []))
                    print(f"🔍 Проанализировано требований: {analysis_count}")
                elif response_type == "comparison":
                    print(f"⚖️ Сравнение: {content.get('comparison_result', 'N/A')[:100]}...")
                    similarities = len(content.get("similarities", []))
                    differences = len(content.get("differences", []))
                    print(f"📊 Сходств: {similarities}, Различий: {differences}")
                elif response_type == "summary":
                    print(f"📝 Резюме: {content.get('summary', 'N/A')[:100]}...")
                    key_points = len(content.get("key_points", []))
                    print(f"🎯 Ключевых моментов: {key_points}")
                elif response_type == "specific_requirement":
                    req_id = content.get("requirement_id", "N/A")
                    print(f"🎯 Анализ требования: {req_id}")
                    strengths = len(content.get("strengths", []))
                    weaknesses = len(content.get("weaknesses", []))
                    print(f"✅ Сильных сторон: {strengths}, ⚠️ Слабых: {weaknesses}")
                else:
                    print(f"❓ Неизвестный тип ответа: {response_type}")
                
            else:
                print(f"❌ Ошибка: {response.status_code}")
                print(f"📄 Ответ: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Ошибка запроса: {e}")
        except Exception as e:
            print(f"❌ Неожиданная ошибка: {e}")
        
        print()
        time.sleep(1)  # Небольшая пауза между запросами
    
    print("🏁 Тестирование завершено!")

def test_classification():
    """Тестирует классификацию вопросов"""
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    from prompt_manager import prompt_manager
    
    test_questions = [
        "Проанализируй требования",
        "Что такое система заказов?",
        "Сравни BR-001 и BR-002",
        "Дай краткое резюме",
        "Расскажи о требовании BR-003",
        "Как работает регистрация пользователей?",
        "Какие есть проблемы в проекте?",
        "Опиши процесс создания заказа"
    ]
    
    print("\n🔍 Тестирование классификации вопросов")
    print("=" * 50)
    
    for question in test_questions:
        question_type = prompt_manager.classify_question(question)
        print(f"❓ '{question}' → {question_type}")

if __name__ == "__main__":
    print("🚀 Запуск тестирования адаптивных ответов")
    print("Убедитесь, что сервер запущен на localhost:8000")
    print("И что документ загружен в систему")
    
    input("\nНажмите Enter для продолжения...")
    
    # Тестируем классификацию
    test_classification()
    
    # Тестируем реальные запросы
    test_question_types()
