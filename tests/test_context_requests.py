# -*- coding: utf-8 -*-
"""
Тест контекстных запросов после исправлений
"""

from expert_agent_system import expert_agent_system

def test_context_requests():
    """Тестирует контекстные запросы"""
    print("🧪 ТЕСТИРОВАНИЕ КОНТЕКСТНЫХ ЗАПРОСОВ")
    print("=" * 50)
    
    # Тестовые запросы
    test_queries = [
        "детальнее",
        "подробнее", 
        "глубже",
        "расширенно",
        "ты тупой?",
        "ха-ха",
        "ку-ку"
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
                    print(f"💬 Сообщение: {content['message'][:100]}...")
                elif 'summary' in content:
                    print(f"📋 Резюме: {content['summary'][:100]}...")
                elif 'answer' in content:
                    print(f"💡 Ответ: {content['answer'][:100]}...")
            
            if 'expert_analysis' in result:
                print(f"🔍 Экспертный анализ: присутствует")
                
        except Exception as e:
            print(f"❌ Ошибка: {e}")
        
        print("-" * 30)

if __name__ == "__main__":
    test_context_requests()
