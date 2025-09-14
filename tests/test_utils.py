"""
Утилиты для тестов
"""

import sys
import os

# Добавляем корневую папку проекта в путь Python
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

def setup_test_environment():
    """Настраивает окружение для тестов"""
    # Устанавливаем переменные окружения для тестов
    os.environ.setdefault('GROQ_API_KEY', 'test_key')
    os.environ.setdefault('TOGETHER_API_KEY', 'test_key')
    
    # Импортируем основные модули
    try:
        from prompt_manager import prompt_manager
        from vectorstore import get_vectorstore, process_and_store_document
        from agent import ask_agent, setup_agent_chain
        from schemas import BusinessRequirementsDocument
        return True
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        return False

def load_test_data(filename: str):
    """Загружает тестовые данные из JSON файла"""
    import json
    
    test_file_path = os.path.join(os.path.dirname(__file__), filename)
    
    try:
        with open(test_file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Тестовый файл не найден: {filename}")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ Ошибка парсинга JSON: {e}")
        return None
