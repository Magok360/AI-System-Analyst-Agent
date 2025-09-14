"""
Тест менеджера базы данных
"""

from database_manager import db_manager, check_if_reload_needed, get_all_loaded_projects, get_database_info

def test_database_manager():
    """Тестирует менеджер базы данных"""
    print("🗄️ ТЕСТ МЕНЕДЖЕРА БАЗЫ ДАННЫХ")
    print("=" * 40)
    
    # Тест 1: Получение информации о базе данных
    print("\n📊 Тест 1: Информация о базе данных")
    db_info = get_database_info()
    print(f"Всего документов: {db_info['total_documents']}")
    print(f"Количество проектов: {db_info['projects_count']}")
    print(f"Загруженные проекты: {db_info['loaded_projects']}")
    
    # Тест 2: Проверка конкретных проектов
    print("\n📋 Тест 2: Проверка проектов")
    test_projects = [
        "Система управления заказами",
        "Система управления складом", 
        "Разработка мобильного приложения 'FoodDeliver'",
        "Несуществующий проект"
    ]
    
    for project in test_projects:
        status = check_if_reload_needed(project)
        print(f"  {project}:")
        print(f"    Загружен: {status['is_loaded']}")
        print(f"    Документов: {status['document_count']}")
        print(f"    Нужна перезагрузка: {status['reload_needed']}")
        print(f"    Сообщение: {status['message']}")
    
    # Тест 3: Получение всех загруженных проектов
    print("\n📁 Тест 3: Все загруженные проекты")
    loaded_projects = get_all_loaded_projects()
    print(f"Загруженные проекты: {loaded_projects}")
    
    print("\n🎉 ТЕСТ ЗАВЕРШЕН!")

if __name__ == "__main__":
    test_database_manager()
