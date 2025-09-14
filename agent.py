import os
import json
import re
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from vectorstore import get_vectorstore
from schemas import UniversalAgentResponse, AgentResponse
from prompt_manager import prompt_manager
from context_manager import context_manager

def fix_response_structure(response_dict: dict, question_type: str) -> dict:
    """
    Исправляет неправильную структуру ответа агента
    
    Args:
        response_dict: Словарь с ответом агента
        question_type: Тип вопроса
        
    Returns:
        Исправленный словарь
    """
    # Исправляем response_type для анализа всех требований
    if response_dict.get("response_type") == "all_requirements":
        response_dict["response_type"] = "all_requirements_analysis"
    
    # Если content является массивом, а должен быть объектом
    if isinstance(response_dict.get("content"), list):
        content_list = response_dict["content"]
        if question_type == "analysis" or response_dict.get("response_type") == "all_requirements_analysis":
            # Для анализа всех требований преобразуем массив в объект
            response_dict["content"] = {
                "summary": f"Проект включает {len(content_list)} требований",
                "analysis_results": content_list
            }
        elif question_type == "specific_requirement":
            # Для конкретного требования берем первый элемент
            if content_list:
                response_dict["content"] = content_list[0]
            else:
                response_dict["content"] = {
                    "requirement_id": "Unknown",
                    "requirement_title": "Неизвестное требование",
                    "detailed_analysis": "Требование не найдено"
                }
    
    # Исправляем структуру если content содержит "requirements" вместо "analysis_results"
    elif isinstance(response_dict.get("content"), dict):
        content = response_dict["content"]
        if "requirements" in content and "analysis_results" not in content:
            # Переименовываем "requirements" в "analysis_results"
            requirements_list = content["requirements"]
            response_dict["content"] = {
                "summary": content.get("summary", f"Проект включает {len(requirements_list)} требований"),
                "analysis_results": requirements_list
            }
    
    return response_dict

def create_fallback_response(question: str, project_name: str, question_type: str) -> dict:
    """
    Создает fallback ответ когда LLM не работает
    """
    print(f"[АГЕНТ] Создаем fallback ответ для типа: {question_type}")
    
    if question_type == "analysis":
        # Для анализа требований возвращаем базовый ответ
        return {
            "response_type": "all_requirements_analysis",
            "project_name": project_name or "Unknown",
            "content": {
                "summary": f"Анализ требований проекта '{project_name}' временно недоступен. LLM сервис не отвечает.",
                "analysis_results": [
                    {
                        "requirement_id": "SYSTEM-001",
                        "analysis": "Система временно недоступна. Попробуйте повторить запрос позже.",
                        "questions": ["Попробуйте переформулировать вопрос", "Проверьте подключение к интернету"],
                        "suggested_acceptance_criteria": ["Система должна быть доступна 24/7", "Время отклика должно быть менее 5 секунд"]
                    }
                ]
            }
        }
    elif question_type == "specific_requirement":
        # Для конкретного требования
        return {
            "response_type": "specific_requirement",
            "project_name": project_name or "Unknown",
            "content": {
                "requirement_id": "SYSTEM-001",
                "requirement_title": "Система недоступна",
                "detailed_analysis": "LLM сервис временно недоступен. Попробуйте повторить запрос позже.",
                "strengths": ["Система обычно работает стабильно"],
                "weaknesses": ["Временные сбои LLM сервиса"],
                "improvement_suggestions": ["Добавить резервный LLM провайдер", "Улучшить обработку ошибок"],
                "acceptance_criteria": ["Система должна работать 99.9% времени", "Время восстановления менее 1 минуты"]
            }
        }
    else:
        # Общий fallback
        return {
            "response_type": "question_answer",
            "project_name": project_name or "Unknown",
            "content": {
                "question": question,
                "answer": "LLM сервис временно недоступен. Попробуйте повторить запрос позже.",
                "confidence": "low",
                "sources": []
            }
        }

def clean_json_string(json_str: str) -> str:
    """
    Очищает JSON строку от управляющих символов и исправляет форматирование
    """
    import string
    import re
    
    # Проверяем на ошибки сервера или другие проблемы
    error_patterns = [
        r'Internal Server Error',
        r'Error:',
        r'Exception:',
        r'Traceback',
        r'Unexpected token',
        r'is not valid JSON'
    ]
    
    for pattern in error_patterns:
        if re.search(pattern, json_str, re.IGNORECASE):
            print(f"[АГЕНТ] Обнаружена ошибка в ответе: {pattern}")
            # Возвращаем ошибку вместо попытки парсинга
            return None
    
    # Сначала пытаемся найти JSON в тексте (может быть обернут в ```json или просто текст)
    json_pattern = r'```json\s*(.*?)\s*```'
    json_match = re.search(json_pattern, json_str, re.DOTALL)
    if json_match:
        json_str = json_match.group(1)
    
    # Если нет ```json, ищем просто JSON объект
    if not json_match:
        # Ищем начало JSON объекта
        start_idx = json_str.find('{')
        if start_idx != -1:
            json_str = json_str[start_idx:]
            # Ищем конец JSON объекта
            brace_count = 0
            end_idx = -1
            for i, char in enumerate(json_str):
                if char == '{':
                    brace_count += 1
                elif char == '}':
                    brace_count -= 1
                    if brace_count == 0:
                        end_idx = i + 1
                        break
            if end_idx != -1:
                json_str = json_str[:end_idx]
    
    # Убираем лишние пробелы в начале и конце
    json_str = json_str.strip()
    
    # Проверяем, что у нас есть валидный JSON (начинается с {)
    if not json_str.startswith('{'):
        print(f"[АГЕНТ] JSON не начинается с {{: {json_str[:100]}...")
        return None
    
    # Заменяем переносы строк на пробелы внутри строковых значений
    def fix_string_content(match):
        content = match.group(1)
        # Заменяем переносы строк на пробелы внутри строки
        content = content.replace('\n', ' ').replace('\r', ' ').replace('\t', ' ')
        # Убираем лишние пробелы
        content = ' '.join(content.split())
        # Экранируем кавычки внутри строки
        content = content.replace('"', '\\"')
        return f'"{content}"'
    
    # Паттерн для поиска строк в JSON
    string_pattern = r'"([^"]*(?:\\.[^"]*)*)"'
    cleaned = re.sub(string_pattern, fix_string_content, json_str)
    
    # Удаляем только действительно проблемные управляющие символы
    # Оставляем \n, \r, \t для структуры JSON
    cleaned = ''.join(char for char in cleaned if ord(char) >= 32 or char in '\n\r\t')
    
    return cleaned

# Импортируем альтернативные LLM
try:
    from embeddings_alternatives import get_llm_provider
    ALTERNATIVES_AVAILABLE = True
except ImportError:
    ALTERNATIVES_AVAILABLE = False

load_dotenv()

def setup_agent_chain(llm_provider: str = "auto", project_name: str = None, question_type: str = "analysis"):
    """
    Настраивает и возвращает цепочку LangChain RetrievalQA.
    Эта цепь объединяет поиск в векторной БД и запрос к LLM.
    
    Args:
        llm_provider: "auto", "groq"
        project_name: Имя проекта для фильтрации поиска
        question_type: Тип вопроса для выбора подходящего промпта
    """
    # Выбираем LLM провайдера
    if llm_provider == "auto":
        # Используем Groq как основной провайдер
            llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
            print("[AGENT] Используем Groq LLM")
    else:
        if llm_provider == "groq":
            llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
            print("[AGENT] Используем Groq LLM")
        else:
            raise ValueError(f"Провайдер LLM {llm_provider} недоступен")
    
    # Получаем доступ к векторной БД с фильтром по проекту
    vectorstore = get_vectorstore(project_name=project_name)
    # Создаем "извлекатель" (retriever) — объект для поиска релевантных чанков
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}  # Ищем 4 наиболее релевантных чанка для контекста
    )

    # Получаем подходящий промпт для типа вопроса (пока без адаптации)
    prompt_template = prompt_manager.get_prompt_template(question_type)

    # Собираем цепочку
    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": prompt_template},
        return_source_documents=False,
    )
    return chain

def ask_agent(question: str, project_name: str = None, reset_context: bool = False):
    """
    Основная функция для взаимодействия с агентом.
    Принимает вопрос, запускает цепочку и возвращает ответ в виде словаря.

    Args:
        question (str): Вопрос пользователя (например, "Проанализируй требования")
        project_name (str): Имя проекта для фильтрации поиска (опционально)

    Returns:
        dict: Ответ агента, соответствующий схеме UniversalAgentResponse.
    """
    print(f"[АГЕНТ] Получен вопрос: {question}")
    if project_name:
        print(f"[АГЕНТ] Фильтрация по проекту: {project_name}")
    
    # 0. УПРАВЛЕНИЕ ПРОЕКТОМ И КОНТЕКСТОМ
    if project_name:
        # Устанавливаем проект и очищаем контекст если проект изменился
        context_manager.set_project(project_name)
        print(f"[АГЕНТ] Текущий проект: {context_manager.get_current_project()}")
    
    # СБРОС КОНТЕКСТА (если требуется)
    if reset_context:
        print("[АГЕНТ] Сброс контекста запрошен")
        context_manager.clear_context()
    
    # 1. ПРОВЕРКА НА КОНТЕКСТНЫЕ ЗАПРОСЫ (детализация, расширение предыдущих ответов)
    context_request_patterns = [
        # Основные команды детализации
        "детальнее", "детально", "детальный", "детальная", "детальные",
        "подробнее", "подробно", "подробный", "подробная", "подробные",
        "глубже", "глубоко", "глубокий", "глубокая", "глубокие",
        "расширенно", "расширенно", "расширенный", "расширенная", "расширенные",
        "полнее", "полно", "полный", "полная", "полные",
        "всесторонне", "всесторонне", "всесторонний", "всесторонняя", "всесторонние",
        "комплексно", "комплексно", "комплексный", "комплексная", "комплексные",
        "тщательно", "тщательно", "тщательный", "тщательная", "тщательные",
        
        # Команды раскрытия темы
        "раскрой тему", "раскрой", "углуби", "углуби тему", "расширь тему", "расширь",
        "в деталях", "подробно расскажи", "детально опиши",
        "углубленно", "углубленно", "углубленный", "углубленная", "углубленные",
        "исчерпывающе", "исчерпывающе", "исчерпывающий", "исчерпывающая", "исчерпывающие",
        "досконально", "досконально", "доскональный", "доскональная", "доскональные",
        
        # Синонимы и аналоги
        "расширенно опиши", "расширенно расскажи", "расширенно объясни",
        "полнее опиши", "полнее расскажи", "полнее объясни",
        "всесторонне опиши", "всесторонне расскажи", "всесторонне объясни",
        "комплексно опиши", "комплексно расскажи", "комплексно объясни",
        "тщательно опиши", "тщательно расскажи", "тщательно объясни",
        "углубленно опиши", "углубленно расскажи", "углубленно объясни",
        "исчерпывающе опиши", "исчерпывающе расскажи", "исчерпывающе объясни",
        "досконально опиши", "досконально расскажи", "досконально объясни",
        
        # Дополнительные вариации
        "более детально", "более подробно", "более глубоко", "более расширенно",
        "более полно", "более всесторонне", "более комплексно", "более тщательно",
        "еще детальнее", "еще подробнее", "еще глубже", "еще расширенно",
        "еще полнее", "еще всесторонне", "еще комплексно", "еще тщательно",
        "давай детальнее", "давай подробнее", "давай глубже", "давай расширенно",
        "давай полнее", "давай всесторонне", "давай комплексно", "давай тщательно",
        "расскажи детальнее", "расскажи подробнее", "расскажи глубже", "расскажи расширенно",
        "расскажи полнее", "расскажи всесторонне", "расскажи комплексно", "расскажи тщательно",
        "опиши детальнее", "опиши подробнее", "опиши глубже", "опиши расширенно",
        "опиши полнее", "опиши всесторонне", "опиши комплексно", "опиши тщательно",
        "объясни детальнее", "объясни подробнее", "объясни глубже", "объясни расширенно",
        "объясни полнее", "объясни всесторонне", "объясни комплексно", "объясни тщательно"
    ]
    
    question_lower = question.lower().strip()
    is_context_request = any(pattern in question_lower for pattern in context_request_patterns)
    
    # Если это контекстный запрос и есть история взаимодействий, обрабатываем как вопрос
    if is_context_request and not context_manager.is_first_message():
        print(f"[АГЕНТ] Обнаружен контекстный запрос: '{question}'")
        # Добавляем контекст предыдущего вопроса для лучшего понимания
        previous_context = context_manager.get_last_question_context()
        if previous_context:
            enhanced_question = f"{previous_context} {question}"
            print(f"[АГЕНТ] Улучшенный вопрос с контекстом: '{enhanced_question}'")
            question = enhanced_question
    
    # УМНАЯ ОБРАБОТКА КОНТЕКСТА - система понимает каждое слово и развивает тему
    enhanced_question = None
    
    # Обработка запросов на требования (убираем вопросительный знак)
    question_clean = question_lower.strip().rstrip('?')
    
    # Проверяем на конкретное требование (с номером или ID)
    has_requirement_id = re.search(r'[A-Z]{2,3}-\d{3}', question.upper()) is not None
    has_number = any(char.isdigit() for char in question)
    
    # Сначала проверяем на случай, когда введен только ID требования (например, "BAR-001")
    if re.match(r'^[A-Z]{2,3}-\d{3}$', question_clean.upper()):
        print(f"[АГЕНТ] Обнаружен запрос только с ID требования")
        enhanced_question = f"Объясни требование {question_clean.upper()}"
    
    # Затем проверяем на конкретное требование с указанием слова "требование"
    elif any(word in question_clean for word in ["требование", "requirement"]) and (has_requirement_id or has_number):
        print(f"[АГЕНТ] Обнаружен запрос на конкретное требование")
        # Извлекаем ID требования
        requirement_id = re.search(r'[A-Z]{2,3}-\d{3}', question.upper())
        if requirement_id:
            enhanced_question = f"Объясни требование {requirement_id.group()}"
        else:
            enhanced_question = f"Объясни требование {question}"
    
    # Обработка общих запросов о требованиях (без конкретного номера)
    elif any(word in question_clean for word in ["требования", "requirements", "требование", "requirement"]):
        print(f"[АГЕНТ] Обнаружен запрос на требования, преобразуем в полный запрос")
        enhanced_question = "Проанализируй все требования проекта"
    
    # Обработка запросов на детализацию
    elif question_lower.strip() in ["детальнее", "подробнее", "глубже", "расширенно"]:
        print(f"[АГЕНТ] Обнаружен запрос на детализацию")
        previous_context = context_manager.get_last_question_context()
        if previous_context:
            enhanced_question = f"{previous_context} - детальнее раскрой тему"
        else:
            enhanced_question = "Проанализируй все требования проекта детально"
    
    # Обработка запросов на анализ
    elif question_lower.strip() in ["анализ", "проанализируй", "analyze", "analysis"]:
        print(f"[АГЕНТ] Обнаружен запрос на анализ")
        enhanced_question = "Проанализируй все требования проекта"
    
    # Обработка запросов на документ/проект
    elif question_lower.strip() in ["документ", "проект", "document", "project"]:
        print(f"[АГЕНТ] Обнаружен запрос на документ/проект")
        enhanced_question = "Проанализируй все требования проекта"
    
    # Применяем улучшенный вопрос
    if enhanced_question:
        print(f"[АГЕНТ] Улучшенный вопрос: '{enhanced_question}'")
        question = enhanced_question
    
    # 2. ПРОВЕРКА НА РЕАЛЬНЫЙ ВОПРОС
    if not prompt_manager.is_real_question(question):
        print(f"[АГЕНТ] Сообщение '{question}' не является реальным вопросом")
        print(f"[АГЕНТ] is_first_message: {context_manager.is_first_message()}")
        
        # Определяем тип не-вопроса для более точного ответа
        question_lower = question.lower().strip()
        
        # Проверяем на вопросы о системе
        system_question_patterns = [
            "что не так", "что случилось", "что происходит", "почему не работает",
            "система не работает", "ошибка системы", "что с сервером", "что с api"
        ]
        
        if any(pattern in question_lower for pattern in system_question_patterns):
            message = "Я вижу, что у вас есть вопрос о работе системы. Я специализируюсь на анализе бизнес-требований. Для технических вопросов обратитесь к администратору системы."
            suggestion = "Попробуйте задать вопрос о документе с требованиями, например: 'Проанализируй требования' или 'Объясни требование BR-001'"
        else:
            # Простое сообщение без проверки на первое обращение
            message = "Я готов помочь с анализом требований. Задайте вопрос о документе."
            suggestion = "Попробуйте задать вопрос о документе, например: 'Проанализируй требования' или 'Объясни требование BR-001'"
        
        response_data = {
            "response_type": "non_question",
            "project_name": project_name or "Неизвестный проект",
            "content": {
                "message": message,
                "suggestion": suggestion
            }
        }
        
        # Добавляем взаимодействие в контекст
        context_manager.add_interaction(question, response_data, "non_question")
        
        # Добавляем предложения по развитию темы
        topic_suggestions = context_manager.get_topic_suggestions("non_question", response_data["content"])
        if topic_suggestions:
            response_data["content"]["topic_suggestions"] = topic_suggestions
        
        return response_data
    
    # 1. КЛАССИФИКАЦИЯ ВОПРОСА
    question_type = prompt_manager.classify_question(question)
    print(f"[АГЕНТ] Классифицирован тип вопроса: {question_type}")
    
    # 2. НАСТРОЙКА ЦЕПОЧКИ С ПОДХОДЯЩИМ ПРОМПТОМ
    chain = setup_agent_chain(project_name=project_name, question_type=question_type)

    # 3. ВЫПОЛНЕНИЕ ЗАПРОСА
    try:
        result = chain.invoke({"query": question})
        raw_output = result['result']
        print(f"[АГЕНТ] Сырой ответ LLM: {raw_output}")
    except Exception as e:
        print(f"[АГЕНТ] Ошибка при вызове LLM: {e}")
        return create_fallback_response(question, project_name, question_type)

    # 4. ИЗВЛЕЧЕНИЕ И ПАРСИНГ JSON
    try:
        # Паттерн для поиска JSON в Markdown-блоке
        json_pattern = r"```json\s*([\s\S]*?)\s*```"
        match = re.search(json_pattern, raw_output)

        if match:
            json_str = match.group(1).strip()
        else:
            # Если LLM забыла обернуть JSON, пробуем распарсить весь ответ
            json_str = raw_output.strip()

        # Очищаем JSON от управляющих символов
        cleaned_json = clean_json_string(json_str)
        
        if cleaned_json is None:
            print(f"[АГЕНТ] Не удалось очистить JSON, используем fallback механизм")
            return create_fallback_response(question, project_name, question_type)
        
        print(f"[АГЕНТ] Очищенный JSON: {cleaned_json[:200]}...")

        # Парсим строку в словарь Python
        try:
            agent_response_dict = json.loads(cleaned_json)
        except json.JSONDecodeError as e:
            print(f"[АГЕНТ] Ошибка парсинга JSON: {e}")
            print(f"[АГЕНТ] Проблемный JSON: {cleaned_json}")
            # Используем fallback вместо ошибки
            return create_fallback_response(question, project_name, question_type)

        # Исправляем неправильную структуру ответа
        agent_response_dict = fix_response_structure(agent_response_dict, question_type)
        
        # Валидация через UniversalAgentResponse
        validated_response = UniversalAgentResponse(**agent_response_dict)
        response_data = validated_response.model_dump()
        
        # Добавляем взаимодействие в контекст
        context_manager.add_interaction(question, response_data, question_type)
        
        # Добавляем предложения по развитию темы
        topic_suggestions = context_manager.get_topic_suggestions(question_type, response_data["content"])
        if topic_suggestions:
            response_data["content"]["topic_suggestions"] = topic_suggestions
        
        return response_data

    except (json.JSONDecodeError, ValueError) as e:
        # В случае ошибки парсинга возвращаем понятную ошибку
        error_msg = f"Агент вернул некорректный JSON. Ошибка: {e}"
        print(f"[АГЕНТ] ОШИБКА: {error_msg}")
        return {
            "response_type": "error",
            "project_name": project_name or "Unknown",
            "content": {
                "error": error_msg,
                "raw_output": raw_output,
                "question": question
            }
        }


