# -*- coding: utf-8 -*-
"""
Тест удаления кнопок сравнения
"""

import requests
import json

def test_comparison_removal():
    """Тестирует что кнопки сравнения убраны"""
    print("🧪 ТЕСТ УДАЛЕНИЯ КНОПОК СРАВНЕНИЯ")
    print("=" * 50)
    
    # Тестируем запрос к API
    url = "http://localhost:8000/api/ask"
    
    data = {
        "question": "требования",
        "project_name": "Система управления булочной"
    }
    
    try:
        response = requests.post(url, json=data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Статус: {response.status_code}")
            print(f"✅ Тип ответа: {result.get('response_type', 'Unknown')}")
            print(f"✅ Проект: {result.get('project_name', 'Unknown')}")
            
            # Проверяем содержимое ответа
            content = result.get('content', {})
            
            # Проверяем topic_suggestions
            topic_suggestions = content.get('topic_suggestions', [])
            print(f"\n📋 Предложения по развитию темы:")
            for i, suggestion in enumerate(topic_suggestions, 1):
                print(f"   {i}. {suggestion}")
            
            # Проверяем что нет кнопок сравнения
            comparison_buttons = [s for s in topic_suggestions if 'Сравни' in s or 'сравни' in s]
            
            if comparison_buttons:
                print(f"\n❌ НАЙДЕНЫ КНОПКИ СРАВНЕНИЯ:")
                for btn in comparison_buttons:
                    print(f"   - {btn}")
            else:
                print(f"\n✅ КНОПКИ СРАВНЕНИЯ УБРАНЫ!")
                
        else:
            print(f"❌ Ошибка HTTP: {response.status_code}")
            print(f"Ответ: {response.text}")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    test_comparison_removal()
