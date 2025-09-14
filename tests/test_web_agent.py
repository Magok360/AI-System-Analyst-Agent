# -*- coding: utf-8 -*-
"""
Тест веб-агента для проверки обработки запросов
"""

from agent import ask_agent

def test_web_agent():
    """Тестирует веб-агента на распознавание вопросов"""
    print("🧪 ТЕСТИРОВАНИЕ ВЕБ-АГЕНТА")
    print("=" * 50)
    
    # Тестовые запросы
    test_queries = [
        "требования",
        "требования?",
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
            # Используем веб-агента
            result = ask_agent(query, project_name="Тестовый проект")
            
            print(f"✅ Тип ответа: {result.get('response_type', 'unknown')}")
            
            if 'content' in result:
                content = result['content']
                if 'message' in content:
                    print(f"💬 Сообщение: {content['message'][:100]}...")
                elif 'summary' in content:
                    print(f"📋 Резюме: {content['summary'][:100]}...")
                elif 'answer' in content:
                    print(f"💡 Ответ: {content['answer'][:100]}...")
            
            # Проверяем, правильно ли обработан запрос
            if query in ["требования", "требования?", "BR-001", "BB-001", "проанализируй требования", "что такое BR-001?"]:
                if result.get('response_type') == 'non_question':
                    print("❌ ОШИБКА: Запрос о требованиях обработан как не-вопрос!")
                else:
                    print("✅ Запрос о требованиях правильно обработан как вопрос")
            elif query in ["привет", "как дела?"]:
                if result.get('response_type') == 'non_question':
                    print("✅ Приветствие правильно обработано как не-вопрос")
                else:
                    print("ℹ️ Приветствие обработано как вопрос (может быть нормально)")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    test_web_agent()
