# Тесты AI System Analyst Agent

Эта папка содержит все тестовые файлы для системы анализа бизнес-требований.

## Структура тестов

### Python тесты

- **`test_adaptive_responses.py`** - Тестирование адаптивных ответов агента с разными типами вопросов
- **`test_alternatives.py`** - Тестирование альтернативных провайдеров LLM и embeddings
- **`test_client.py`** - Тестирование клиентского API
- **`test_groq_setup.py`** - Тестирование настройки Groq API
- **`test_hf_only.py`** - Тестирование только с Hugging Face embeddings
- **`test_local.py`** - Тестирование локальных компонентов
- **`quick_test.py`** - Быстрый тест классификации вопросов

### Тестовые данные

- **`test_requirements.json`** - Основной тестовый файл с требованиями
- **`test_requirements_2.json`** - Дополнительный тестовый файл
- **`test_requirements_autoparts.json`** - Требования для проекта автозапчастей
- **`test_requirements_barbershop.json`** - Требования для проекта парикмахерской
- **`test_requirements_gym.json`** - Требования для проекта фитнес-клуба

## Запуск тестов

### Быстрый тест классификации
```bash
python tests/quick_test.py
```

### Тест адаптивных ответов (требует запущенный сервер)
```bash
python tests/test_adaptive_responses.py
```

### Тест альтернативных провайдеров
```bash
python tests/test_alternatives.py
```

### Тест клиентского API
```bash
python tests/test_client.py
```

## Требования

Перед запуском тестов убедитесь, что:
1. Установлены все зависимости из `requirements.txt`
2. Настроены переменные окружения (API ключи)
3. Для некоторых тестов запущен сервер (`python main.py`)

## Формат тестовых данных

Тестовые JSON файлы должны соответствовать схеме `BusinessRequirementsDocument`:

```json
{
  "project_name": "Название проекта",
  "requirements": [
    {
      "id": "BR-001",
      "title": "Название требования",
      "description": "Описание требования",
      "stakeholders": ["Стейкхолдер 1", "Стейкхолдер 2"],
      "priority": "High"
    }
  ]
}
```
