# -*- coding: utf-8 -*-
"""
Тест исправления приветствий
"""

from expert_agent_system import expert_agent_system

def test_greeting_fix():
    """Тестирует исправление приветствий"""
    print("🧪 ТЕСТИРОВАНИЕ ИСПРАВЛЕНИЯ ПРИВЕТСТВИЙ")
    print("=" * 50)
    
    # Тестовые запросы
    test_queries = [
        "привет",
        "здравствуй", 
        "как дела?",
        "что нового?",
        "детальнее",
        "подробнее"
    ]
    
    for query in test_queries:
        print(f"\n📝 Запрос: '{query}'")
        print("-" * 30)
        
        try:
            # Используем экспертную систему
            result = expert_agent_system.ask_expert_agent(query, project_name="Тестовый проект")
            
            print(f"✅ Тип ответа: {result.get('response_type', 'unknown')}")
            
            if 'content' in result:
                content = result['content']
                if 'message' in content:
                    message = content['message']
                    print(f"💬 Сообщение: {message}")
                    
                    # Проверяем, что нет дублирования "Привет!"
                    if message.count("Привет!") > 1:
                        print("❌ ОШИБКА: Дублирование 'Привет!' в ответе")
                    elif "Привет!" in message:
                        print("✅ Приветствие присутствует")
                    else:
                        print("ℹ️ Приветствие отсутствует (нормально для не-приветствий)")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    test_greeting_fix()