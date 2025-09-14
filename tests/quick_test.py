#!/usr/bin/env python3
"""
Быстрый тест новой системы адаптивных ответов
"""

from test_utils import setup_test_environment
from prompt_manager import prompt_manager

def test_classification():
    """Быстрый тест классификации вопросов"""
    questions = [
        "Проанализируй все требования",
        "Что такое система управления?",
        "Сравни BR-001 и BR-002", 
        "Дай краткое резюме проекта",
        "Расскажи о требовании BR-003",
        "Как работает авторизация?",
        "Какие стейкхолдеры участвуют?",
        "Оцени качество требований"
    ]
    
    print("🔍 Тест классификации вопросов:")
    print("=" * 40)
    
    for q in questions:
        q_type = prompt_manager.classify_question(q)
        print(f"'{q}' → {q_type}")
    
    print("\n✅ Классификация работает!")

if __name__ == "__main__":
    if setup_test_environment():
        test_classification()
    else:
        print("❌ Не удалось настроить тестовое окружение")
