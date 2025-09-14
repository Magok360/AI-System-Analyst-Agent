"""
Расширенный агент с глубоким мышлением и адаптивными промптами
Интегрирует все новые возможности для улучшения понимания и анализа
"""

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
from enhanced_question_understanding import enhanced_question_understanding, QuestionContext
from deep_thinking_engine import deep_thinking_engine, ThinkingLevel, AnalysisDimension
from adaptive_prompt_system import adaptive_prompt_system, UserLevel, ResponseStyle, AdaptiveContext

# Импортируем альтернативные LLM
try:
    from embeddings_alternatives import get_llm_provider
    ALTERNATIVES_AVAILABLE = True
except ImportError:
    ALTERNATIVES_AVAILABLE = False

load_dotenv()

class EnhancedAgent:
    """Расширенный агент с глубоким мышлением и адаптивными возможностями"""
    
    def __init__(self):
        self.thinking_engine = deep_thinking_engine
        self.question_understanding = enhanced_question_understanding
        self.adaptive_prompts = adaptive_prompt_system
        
    def setup_enhanced_agent_chain(self, llm_provider: str = "auto", project_name: str = None, 
                                 question: str = "", user_level: UserLevel = UserLevel.INTERMEDIATE,
                                 response_style: ResponseStyle = ResponseStyle.CONSULTATIVE):
        """
        Настраивает и возвращает расширенную цепочку LangChain с адаптивными промптами
        
        Args:
            llm_provider: "auto", "groq"
            project_name: Имя проекта для фильтрации поиска
            question: Вопрос пользователя для адаптации
            user_level: Уровень пользователя
            response_style: Стиль ответа
        """
        # Выбираем LLM провайдера (используем существующую логику)
        llm = self._get_llm_provider(llm_provider)
        
        # Получаем доступ к векторной БД с фильтром по проекту
        vectorstore = get_vectorstore(project_name=project_name)
        retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
        
        # Анализируем вопрос для определения типа и контекста
        if question:
            question_context = self.question_understanding.understand_question(question)
            question_type = self._map_intent_to_question_type(question_context.intent)
        else:
            question_type = "analysis"
            question_context = None
        
        # Получаем адаптивный промпт
        prompt_template = prompt_manager.get_prompt_template(
            question_type, question, user_level, response_style
        )
        
        # Собираем цепочку
        chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever,
            chain_type_kwargs={"prompt": prompt_template},
            return_source_documents=False,
        )
        
        return chain, question_context
    
    def _get_llm_provider(self, llm_provider: str):
        """Получает LLM провайдера (использует существующую логику)"""
        if llm_provider == "auto":
            # Используем Groq как основной провайдер
            llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
            print("[ENHANCED_AGENT] Используем Groq LLM")
        else:
            if llm_provider == "groq":
                llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
                print("[ENHANCED_AGENT] Используем Groq LLM")
            else:
                raise ValueError(f"Провайдер LLM {llm_provider} недоступен")
        
        return llm
    
    def _map_intent_to_question_type(self, intent):
        """Маппинг намерения на тип вопроса"""
        mapping = {
            "analyze": "analysis",
            "compare": "comparison",
            "explain": "question_answer",
            "find_problems": "analysis",
            "suggest_improvements": "analysis",
            "validate": "analysis",
            "generate_criteria": "specific_requirement",
            "assess_risks": "analysis",
            "plan_implementation": "analysis"
        }
        return mapping.get(intent.value, "analysis")
    
    def ask_enhanced_agent(self, question: str, project_name: str = None,
                          user_level: UserLevel = UserLevel.INTERMEDIATE,
                          response_style: ResponseStyle = ResponseStyle.CONSULTATIVE,
                          thinking_level: ThinkingLevel = ThinkingLevel.DEEP) -> dict:
        """
        Основная функция для взаимодействия с расширенным агентом
        
        Args:
            question: Вопрос пользователя
            project_name: Имя проекта для фильтрации поиска
            user_level: Уровень пользователя
            response_style: Стиль ответа
            thinking_level: Уровень мышления
            
        Returns:
            dict: Расширенный ответ агента
        """
        print(f"[ENHANCED_AGENT] Получен вопрос: {question}")
        if project_name:
            print(f"[ENHANCED_AGENT] Фильтрация по проекту: {project_name}")
        
        # 0. ПРОВЕРКА НА КОНТЕКСТНЫЕ ЗАПРОСЫ (детализация, расширение предыдущих ответов)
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
            print(f"[ENHANCED_AGENT] Обнаружен контекстный запрос: '{question}'")
            # Добавляем контекст предыдущего вопроса для лучшего понимания
            previous_context = context_manager.get_last_question_context()
            if previous_context:
                enhanced_question = f"{previous_context} {question}"
                print(f"[ENHANCED_AGENT] Улучшенный вопрос с контекстом: '{enhanced_question}'")
                question = enhanced_question
        
        # УМНАЯ ОБРАБОТКА КОНТЕКСТА - система понимает каждое слово и развивает тему
        enhanced_question = None
        
        # Обработка запросов на требования
        if question_lower.strip() in ["требования", "requirements"]:
            print(f"[ENHANCED_AGENT] Обнаружен запрос на требования, преобразуем в полный запрос")
            enhanced_question = "Проанализируй все требования проекта"
        
        # Обработка запросов на конкретное требование (например, "требование FR-001")
        elif any(word in question_lower for word in ["требование", "requirement"]) and any(char.isdigit() for char in question):
            print(f"[ENHANCED_AGENT] Обнаружен запрос на конкретное требование")
            # Извлекаем ID требования
            requirement_id = re.search(r'[A-Z]{2,3}-\d{3}', question.upper())
            if requirement_id:
                enhanced_question = f"Объясни требование {requirement_id.group()}"
            else:
                enhanced_question = f"Объясни требование {question}"
        
        # Обработка запросов на детализацию
        elif question_lower.strip() in ["детальнее", "подробнее", "глубже", "расширенно"]:
            print(f"[ENHANCED_AGENT] Обнаружен запрос на детализацию")
            previous_context = context_manager.get_last_question_context()
            if previous_context:
                enhanced_question = f"{previous_context} - детальнее раскрой тему"
            else:
                enhanced_question = "Проанализируй все требования проекта детально"
        
        # Обработка запросов на анализ
        elif question_lower.strip() in ["анализ", "проанализируй", "analyze", "analysis"]:
            print(f"[ENHANCED_AGENT] Обнаружен запрос на анализ")
            enhanced_question = "Проанализируй все требования проекта"
        
        # Обработка запросов на документ/проект
        elif question_lower.strip() in ["документ", "проект", "document", "project"]:
            print(f"[ENHANCED_AGENT] Обнаружен запрос на документ/проект")
            enhanced_question = "Проанализируй все требования проекта"
        
        # Применяем улучшенный вопрос
        if enhanced_question:
            print(f"[ENHANCED_AGENT] Улучшенный вопрос: '{enhanced_question}'")
            question = enhanced_question
        
        # 1. ПРОВЕРКА НА РЕАЛЬНЫЙ ВОПРОС (используем существующую логику)
        if not prompt_manager.is_real_question(question):
            return self._handle_non_question(question, project_name)
        
        # 1. ГЛУБОКОЕ ПОНИМАНИЕ ВОПРОСА
        question_context = self.question_understanding.understand_question(question)
        print(f"[ENHANCED_AGENT] Анализ вопроса: {question_context}")
        
        # 2. НАСТРОЙКА РАСШИРЕННОЙ ЦЕПОЧКИ
        chain, enhanced_context = self.setup_enhanced_agent_chain(
            project_name=project_name, question=question, 
            user_level=user_level, response_style=response_style
        )
        
        # 3. ВЫПОЛНЕНИЕ ЗАПРОСА
        result = chain.invoke({"query": question})
        raw_output = result['result']
        print(f"[ENHANCED_AGENT] Сырой ответ LLM: {raw_output}")
        
        # 4. ГЛУБОКИЙ АНАЛИЗ ОТВЕТА
        enhanced_analysis = self._enhance_response_analysis(raw_output, question_context, thinking_level)
        
        # 5. ИЗВЛЕЧЕНИЕ И ПАРСИНГ JSON
        try:
            # Парсим основной ответ
            json_pattern = r"```json\s*([\s\S]*?)\s*```"
            match = re.search(json_pattern, raw_output)
            
            if match:
                json_str = match.group(1).strip()
            else:
                json_str = raw_output.strip()
            
            agent_response_dict = json.loads(json_str)
            
            # Валидация через UniversalAgentResponse
            validated_response = UniversalAgentResponse(**agent_response_dict)
            response_data = validated_response.model_dump()
            
            # Добавляем расширенный анализ
            response_data["enhanced_analysis"] = enhanced_analysis
            
            # Добавляем контекстную информацию
            response_data["question_context"] = {
                "complexity": question_context.complexity.value,
                "intent": question_context.intent.value,
                "domain": question_context.domain,
                "entities": question_context.entities,
                "urgency": question_context.urgency,
                "stakeholder_perspective": question_context.stakeholder_perspective
            }
            
            # Добавляем взаимодействие в контекст
            context_manager.add_interaction(question, response_data, question_context.intent.value)
            
            # Генерируем умные предложения по развитию темы
            topic_suggestions = self._generate_enhanced_suggestions(
                question_context, response_data, enhanced_analysis
            )
            if topic_suggestions:
                response_data["content"]["enhanced_topic_suggestions"] = topic_suggestions
            
            return response_data
            
        except (json.JSONDecodeError, ValueError) as e:
            # В случае ошибки парсинга возвращаем понятную ошибку
            error_msg = f"Агент вернул некорректный JSON. Ошибка: {e}"
            print(f"[ENHANCED_AGENT] ОШИБКА: {error_msg}")
            return {
                "response_type": "error",
                "project_name": project_name or "Unknown",
                "content": {
                    "error": error_msg,
                    "raw_output": raw_output,
                    "question": question
                },
                "enhanced_analysis": enhanced_analysis
            }
    
    def _handle_non_question(self, question: str, project_name: str = None) -> dict:
        """Обрабатывает не-вопросы (использует существующую логику)"""
        question_lower = question.lower().strip()
        
        system_question_patterns = [
            "что не так", "что случилось", "что происходит", "почему не работает",
            "система не работает", "ошибка системы", "что с сервером", "что с api"
        ]
        
        if any(pattern in question_lower for pattern in system_question_patterns):
            message = "Я вижу, что у вас есть вопрос о работе системы. Я специализируюсь на анализе бизнес-требований. Для технических вопросов обратитесь к администратору системы."
            suggestion = "Попробуйте задать вопрос о документе с требованиями, например: 'Проанализируй требования' или 'Объясни требование BR-001'"
        else:
            # Простое сообщение без проверки на первое обращение
            message = "Я готов помочь вам с анализом требований. Задайте мне вопрос о документе."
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
        
        return response_data
    
    def _enhance_response_analysis(self, raw_output: str, question_context: QuestionContext, 
                                 thinking_level: ThinkingLevel) -> dict:
        """Усиливает анализ ответа с помощью движка глубокого мышления"""
        try:
            # Анализируем ответ как требование
            enhanced_analysis = self.thinking_engine.analyze_requirement(
                raw_output, thinking_level
            )
            
            # Добавляем специфичные для вопроса инсайты
            enhanced_analysis["question_specific_insights"] = self._generate_question_insights(
                question_context, raw_output
            )
            
            # Генерируем рекомендации по улучшению
            enhanced_analysis["improvement_recommendations"] = self._generate_improvement_recommendations(
                question_context, enhanced_analysis
            )
            
            return enhanced_analysis
            
        except Exception as e:
            print(f"[ENHANCED_AGENT] Ошибка расширенного анализа: {e}")
            return {"error": f"Ошибка расширенного анализа: {e}"}
    
    def _generate_question_insights(self, question_context: QuestionContext, raw_output: str) -> list:
        """Генерирует инсайты специфичные для вопроса"""
        insights = []
        
        # Инсайты на основе сложности вопроса
        if question_context.complexity.value == "complex":
            insights.append("Вопрос требует комплексного подхода - рассмотрите все аспекты")
        
        if question_context.complexity.value == "multi_step":
            insights.append("Многошаговый вопрос - рекомендуется разбить на этапы")
        
        # Инсайты на основе домена
        if question_context.domain == "technical":
            insights.append("Технический фокус - обратите внимание на архитектурные аспекты")
        
        if question_context.domain == "risk":
            insights.append("Фокус на рисках - проанализируйте потенциальные проблемы")
        
        # Инсайты на основе перспективы стейкхолдера
        if question_context.stakeholder_perspective == "developer":
            insights.append("Перспектива разработчика - сфокусируйтесь на технических деталях")
        
        if question_context.stakeholder_perspective == "manager":
            insights.append("Перспектива менеджера - сфокусируйтесь на бизнес-аспектах")
        
        return insights
    
    def _generate_improvement_recommendations(self, question_context: QuestionContext, 
                                           enhanced_analysis: dict) -> list:
        """Генерирует рекомендации по улучшению на основе анализа"""
        recommendations = []
        
        # Рекомендации на основе качества анализа
        if enhanced_analysis.get("overall_quality_score", 0) < 0.6:
            recommendations.append("Требуется улучшение качества требования")
        
        # Рекомендации на основе рисков
        risk_assessment = enhanced_analysis.get("risk_assessment", {})
        if risk_assessment.get("overall_risk_level") == "high":
            recommendations.append("Высокие риски - требуется план митигации")
        
        # Рекомендации на основе критических проблем
        critical_issues = enhanced_analysis.get("critical_issues", [])
        if critical_issues:
            recommendations.extend([
                f"Критическая проблема: {issue}" for issue in critical_issues
            ])
        
        return recommendations
    
    def _generate_enhanced_suggestions(self, question_context: QuestionContext, 
                                     response_data: dict, enhanced_analysis: dict) -> list:
        """Генерирует расширенные предложения по развитию темы"""
        suggestions = []
        
        # Базовые предложения из существующей системы
        base_suggestions = context_manager.get_topic_suggestions(
            question_context.intent.value, response_data["content"]
        )
        suggestions.extend(base_suggestions)
        
        # Расширенные предложения на основе анализа
        if enhanced_analysis.get("critical_issues"):
            suggestions.append("Расскажи подробнее о критических проблемах")
        
        if enhanced_analysis.get("risk_assessment", {}).get("overall_risk_level") == "high":
            suggestions.append("Какие меры можно предпринять для снижения рисков?")
        
        # Предложения на основе последующих вопросов
        follow_up_questions = enhanced_analysis.get("follow_up_questions", [])
        suggestions.extend(follow_up_questions[:2])  # Берем первые 2
        
        return suggestions[:5]  # Максимум 5 предложений

# Глобальный экземпляр расширенного агента
enhanced_agent = EnhancedAgent()
