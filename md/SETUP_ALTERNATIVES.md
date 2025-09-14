# Альтернативы OpenAI и Groq

Этот документ описывает бесплатные альтернативы для embeddings и LLM, которые доступны в странах с ограниченным доступом к OpenAI.

## 🎯 Доступные альтернативы

### 1. **Hugging Face Embeddings** (Рекомендуется)
- ✅ **Полностью бесплатно**
- ✅ **Работает локально** (без API ключей)
- ✅ **Высокое качество** embeddings
- ✅ **Поддержка русского языка**

### 2. **Ollama LLM** (Рекомендуется)
- ✅ **Полностью бесплатно**
- ✅ **Работает локально** (приватность данных)
- ✅ **Быстрые модели** (1B-7B параметров)
- ✅ **Поддержка русского языка**

### 3. **Together AI** (Опционально)
- ✅ **Бесплатный лимит** (1M токенов/месяц)
- ✅ **Облачный сервис**
- ✅ **Мощные модели** (Llama, Mistral)

## 🚀 Быстрая установка

### Шаг 1: Установите зависимости
```bash
pip install -r requirements.txt
```

### Шаг 2: Установите Ollama (для LLM)

#### Windows:
1. Скачайте Ollama: https://ollama.ai/download
2. Установите и запустите Ollama
3. Установите модель:
```bash
ollama pull llama3.2:3b
```

#### Linux/macOS:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull llama3.2:3b
```

### Шаг 3: Проверьте работу
```bash
python test_alternatives.py
```

## 🔧 Настройка провайдеров

### Автоматический выбор (рекомендуется)
Система автоматически выберет лучший доступный провайдер:

```python
# В vectorstore.py
embeddings_func = _get_embeddings("auto")  # Попробует HF -> Groq

# В agent.py  
chain = setup_agent_chain("auto")  # Попробует Ollama -> Groq
```

### Ручной выбор провайдера

#### Для embeddings:
```python
# Hugging Face (бесплатно, локально)
embeddings_func = _get_embeddings("huggingface")

# Together AI (бесплатный лимит)
embeddings_func = _get_embeddings("together")

# Groq (оригинальный)
embeddings_func = _get_embeddings("groq")
```

#### Для LLM:
```python
# Ollama (бесплатно, локально)
chain = setup_agent_chain("ollama")

# Together AI (бесплатный лимит)
chain = setup_agent_chain("together")

# Groq (оригинальный)
chain = setup_agent_chain("groq")
```

## 📊 Сравнение провайдеров

| Провайдер | Стоимость | Скорость | Качество | Приватность | Русский язык |
|-----------|-----------|----------|----------|-------------|--------------|
| **Hugging Face** | 🆓 Бесплатно | ⚡ Быстро | ⭐⭐⭐⭐ | 🔒 Локально | ✅ Да |
| **Ollama** | 🆓 Бесплатно | ⚡ Быстро | ⭐⭐⭐ | 🔒 Локально | ✅ Да |
| **Together AI** | 🆓 Лимит | ⚡⚡ Очень быстро | ⭐⭐⭐⭐⭐ | ☁️ Облако | ✅ Да |
| **Groq** | 💰 Платно | ⚡⚡⚡ Мгновенно | ⭐⭐⭐⭐ | ☁️ Облако | ✅ Да |

## 🎯 Рекомендуемая конфигурация

### Для максимальной приватности:
```python
# В .env файле
EMBEDDINGS_PROVIDER=huggingface
LLM_PROVIDER=ollama
```

### Для максимальной скорости:
```python
# В .env файле  
EMBEDDINGS_PROVIDER=together
LLM_PROVIDER=together
TOGETHER_API_KEY=your_key_here
```

### Для максимальной совместимости:
```python
# В .env файле
EMBEDDINGS_PROVIDER=auto
LLM_PROVIDER=auto
```

## 🔍 Тестирование

### Проверка доступности:
```bash
python embeddings_alternatives.py
```

### Полное тестирование:
```bash
python test_alternatives.py
```

### Тестирование API:
```bash
python main.py  # Запуск сервера
python test_client.py  # Тестирование клиента
```

## 🛠️ Устранение проблем

### Hugging Face не работает:
```bash
pip install sentence-transformers transformers torch
```

### Ollama не работает:
1. Убедитесь, что Ollama запущен: `ollama list`
2. Установите модель: `ollama pull llama3.2:3b`
3. Проверьте порт: `curl http://localhost:11434/api/tags`

### Together AI не работает:
1. Получите ключ: https://together.ai/
2. Установите переменную: `export TOGETHER_API_KEY=your_key`

## 📈 Производительность

### Hugging Face Embeddings:
- **Модель**: all-MiniLM-L6-v2
- **Размерность**: 384
- **Скорость**: ~100 документов/сек
- **Память**: ~100MB

### Ollama LLM:
- **Модель**: llama3.2:3b
- **Скорость**: ~20 токенов/сек
- **Память**: ~2GB
- **Качество**: Хорошее для анализа требований

## 🔄 Миграция с Groq

Если у вас уже есть система с Groq, просто:

1. Установите новые зависимости
2. Запустите с `provider="auto"`
3. Система автоматически переключится на доступные альтернативы

Никаких изменений в коде не требуется!
