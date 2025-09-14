# -*- coding: utf-8 -*-
"""
Тест распознавания вопросов без вопросительного знака
"""

from prompt_manager import prompt_manager
from expert_agent_system import expert_agent_system

def test_question_recognition():
    """Тестирует распознавание вопросов без вопросительного знака"""
    print("🧪 ТЕСТИРОВАНИЕ РАСПОЗНАВАНИЯ ВОПРОСОВ")
    print("=" * 50)
    
    # Тестовые запросы
    test_queries = [
        "требования",
        "требования?",
        "требование",
        "requirements",
        "BR-001",
        "BB-001",
        "проанализируй требования",
        "что такое BR-001?",
        "привет",
        "как дела?"
    ]
    
    for query in test_queries:
        print(f"\n📝 Запрос: '{query}'")
        print("-" * 30)
        
        try:
            # Проверяем распознавание вопроса
            is_question = prompt_manager.is_real_question(query)
            print(f"✅ Распознан как вопрос: {is_question}")
            
            if is_question:
                # Тестируем с экспертным агентом
                result = expert_agent_system.ask_expert_agent(query, project_name="Тестовый проект")
                print(f"✅ Тип ответа: {result.get('response_type', 'unknown')}")
                
                if 'content' in result:
                    content = result['content']
                    if 'message' in content:
                        print(f"💬 Сообщение: {content['message'][:100]}...")
                    elif 'summary' in content:
                        print(f"📋 Резюме: {content['summary'][:100]}...")
                    elif 'answer' in content:
                        print(f"💡 Ответ: {content['answer'][:100]}...")
            else:
                print("ℹ️ Не распознан как вопрос (нормально для приветствий)")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    test_question_recognition()
