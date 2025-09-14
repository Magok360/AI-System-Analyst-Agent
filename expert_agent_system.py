"""
Интегрированная система экспертного агента
Объединяет все продвинутые возможности для достижения экспертного уровня
"""

import os
import json
import re
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq

# Импортируем все продвинутые компоненты
from advanced_thinking_engine import advanced_thinking_engine, CognitiveLevel, ReasoningPattern
from adaptive_learning_system import adaptive_learning_system, LearningType, MemoryType
from vectorstore import get_vectorstore
from schemas import UniversalAgentResponse, AgentResponse
from prompt_manager import prompt_manager
from context_manager import context_manager
from enhanced_question_understanding import enhanced_question_understanding, QuestionContext
from deep_thinking_engine import deep_thinking_engine, ThinkingLevel, AnalysisDimension
from adaptive_prompt_system import adaptive_prompt_system, UserLevel, ResponseStyle, AdaptiveContext

# Импортируем новую интеллектуальную систему
from intelligent_query_processor import intelligent_query_processor, ProcessingStrategy, QueryComplexity
from word_level_analyzer import word_level_analyzer, WordType, WordImportance
from enhanced_context_understanding import enhanced_context_understanding, ContextType, ContextStrength

# Импортируем альтернативные LLM
try:
    from embeddings_alternatives import get_llm_provider
    ALTERNATIVES_AVAILABLE = True
except ImportError:
    ALTERNATIVES_AVAILABLE = False

load_dotenv()

class ExpertAgentSystem:
    """Интегрированная система экспертного агента"""
    
    def __init__(self):
        self.thinking_engine = advanced_thinking_engine
        self.learning_system = adaptive_learning_system
        self.question_understanding = enhanced_question_understanding
        self.adaptive_prompts = adaptive_prompt_system
        self.deep_thinking = deep_thinking_engine
        
        # Инициализируем новую интеллектуальную систему
        self.intelligent_processor = intelligent_query_processor
        self.word_analyzer = word_level_analyzer
        self.context_understanding = enhanced_context_understanding
        
        # Статистика производительности
        self.performance_stats = {
            "total_interactions": 0,
            "successful_analyses": 0,
            "learning_episodes": 0,
            "expert_level_achieved": False,
            "cognitive_evolution": []
        }
        
        # Настройки экспертного уровня
        self.expert_thresholds = {
            "min_confidence": 0.85,
            "min_learning_episodes": 50,
            "min_success_rate": 0.9,
            "min_cognitive_depth": 4
        }
    
    def setup_expert_agent_chain(self, llm_provider: str = "auto", project_name: str = None, 
                                question: str = "", user_level: UserLevel = UserLevel.INTERMEDIATE,
                                response_style: ResponseStyle = ResponseStyle.CONSULTATIVE,
                                cognitive_level: CognitiveLevel = CognitiveLevel.ANALYTICAL,
                                reasoning_pattern: ReasoningPattern = ReasoningPattern.SYSTEMIC):
        """
        Настраивает и возвращает экспертную цепочку с продвинутыми возможностями
        """
        # Выбираем LLM провайдера
        llm = self._get_llm_provider(llm_provider)
        
        # Получаем доступ к векторной БД с фильтром по проекту
        vectorstore = get_vectorstore(project_name=project_name)
        retriever = vectorstore.as_retriever(search_kwargs={"k": 6})  # Увеличиваем количество релевантных чанков
        
        # Глубокий анализ вопроса
        if question:
            question_context = self.question_understanding.understand_question(question)
            question_type = self._map_intent_to_question_type(question_context.intent)
            
            # Создаем адаптивный контекст с экспертными настройками
            adaptive_context = self._create_expert_adaptive_context(
                question_context, user_level, response_style, cognitive_level
            )
        else:
            question_type = "analysis"
            question_context = None
            adaptive_context = None
        
        # Получаем экспертный промпт
        prompt_template = self._get_expert_prompt_template(
            question_type, question, adaptive_context, cognitive_level, reasoning_pattern
        )
        
        # Собираем экспертную цепочку
        chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever,
            chain_type_kwargs={"prompt": prompt_template},
            return_source_documents=False,
        )
        
        return chain, question_context, adaptive_context
    
    def ask_expert_agent(self, question: str, project_name: str = None,
                        user_level: UserLevel = UserLevel.INTERMEDIATE,
                        response_style: ResponseStyle = ResponseStyle.CONSULTATIVE,
                        cognitive_level: CognitiveLevel = CognitiveLevel.ANALYTICAL,
                        reasoning_pattern: ReasoningPattern = ReasoningPattern.SYSTEMIC,
                        enable_learning: bool = True) -> dict:
        """
        Основная функция для взаимодействия с экспертным агентом
        """
        print(f"[EXPERT_AGENT] Получен вопрос: {question}")
        if project_name:
            print(f"[EXPERT_AGENT] Фильтрация по проекту: {project_name}")
        
        # Обновляем статистику
        self.performance_stats["total_interactions"] += 1
        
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
        
        # Если это контекстный запрос, обрабатываем как вопрос
        if is_context_request:
            print(f"[EXPERT_AGENT] Обнаружен контекстный запрос: '{question}'")
            # Добавляем контекст предыдущего вопроса для лучшего понимания
            previous_context = context_manager.get_last_question_context()
            if previous_context:
                enhanced_question = f"{previous_context} {question}"
                print(f"[EXPERT_AGENT] Улучшенный вопрос с контекстом: '{enhanced_question}'")
                question = enhanced_question
            else:
                # Если нет предыдущего контекста, создаем базовый контекст
                enhanced_question = f"Проанализируй все требования проекта {question}"
                print(f"[EXPERT_AGENT] Создан базовый контекст: '{enhanced_question}'")
                question = enhanced_question
        
        # НОВАЯ ИНТЕЛЛЕКТУАЛЬНАЯ ОБРАБОТКА - анализ каждого слова и понимание контекста
        print(f"[EXPERT_AGENT] Запуск интеллектуальной обработки запроса")
        
        # Получаем предыдущий контекст
        previous_context = context_manager.get_context_summary()
        
        # Обрабатываем запрос через интеллектуальную систему
        processing_result = self.intelligent_processor.process_query(question, previous_context)
        
        print(f"[EXPERT_AGENT] Результат обработки:")
        print(f"[EXPERT_AGENT] - Стратегия: {processing_result.strategy.value}")
        print(f"[EXPERT_AGENT] - Сложность: {processing_result.complexity.value}")
        print(f"[EXPERT_AGENT] - Уверенность: {processing_result.confidence:.2f}")
        print(f"[EXPERT_AGENT] - Интерпретация: {processing_result.interpretation}")
        
        # Используем обработанный запрос
        enhanced_question = processing_result.processed_query
        if enhanced_question != question:
            print(f"[EXPERT_AGENT] Улучшенный вопрос: '{enhanced_question}'")
            question = enhanced_question
        
        # Добавляем инсайты в контекст
        if processing_result.insights:
            print(f"[EXPERT_AGENT] Инсайты: {processing_result.insights}")
        
        # Добавляем рекомендации в контекст
        if processing_result.recommendations:
            print(f"[EXPERT_AGENT] Рекомендации: {processing_result.recommendations}")
        
        # 1. ПРОВЕРКА НА РЕАЛЬНЫЙ ВОПРОС
        if not prompt_manager.is_real_question(question):
            return self._handle_non_question(question, project_name)
        
        # 1. ГЛУБОКОЕ ПОНИМАНИЕ ВОПРОСА
        question_context = self.question_understanding.understand_question(question)
        print(f"[EXPERT_AGENT] Анализ вопроса: {question_context}")
        
        # 2. НАСТРОЙКА ЭКСПЕРТНОЙ ЦЕПОЧКИ
        chain, enhanced_context, adaptive_context = self.setup_expert_agent_chain(
            project_name=project_name, question=question, 
            user_level=user_level, response_style=response_style,
            cognitive_level=cognitive_level, reasoning_pattern=reasoning_pattern
        )
        
        # 3. ВЫПОЛНЕНИЕ ЗАПРОСА
        result = chain.invoke({"query": question})
        raw_output = result['result']
        print(f"[EXPERT_AGENT] Сырой ответ LLM: {raw_output}")
        
        # 4. ПРОДВИНУТЫЙ АНАЛИЗ ОТВЕТА
        expert_analysis = self._perform_expert_analysis(
            raw_output, question_context, cognitive_level, reasoning_pattern
        )
        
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
            
            # Добавляем экспертный анализ
            response_data["expert_analysis"] = expert_analysis
            
            # Добавляем контекстную информацию
            response_data["question_context"] = {
                "complexity": question_context.complexity.value,
                "intent": question_context.intent.value,
                "domain": question_context.domain,
                "entities": question_context.entities,
                "urgency": question_context.urgency,
                "stakeholder_perspective": question_context.stakeholder_perspective,
                "cognitive_level": cognitive_level.value,
                "reasoning_pattern": reasoning_pattern.value
            }
            
            # Добавляем взаимодействие в контекст
            context_manager.add_interaction(question, response_data, question_context.intent.value)
            
            # Генерируем экспертные предложения
            expert_suggestions = self._generate_expert_suggestions(
                question_context, response_data, expert_analysis, cognitive_level
            )
            if expert_suggestions:
                response_data["content"]["expert_suggestions"] = expert_suggestions
            
            # ОБУЧЕНИЕ НА ОСНОВЕ ВЗАИМОДЕЙСТВИЯ
            if enable_learning:
                learning_episode = self.learning_system.learn_from_interaction(
                    question, response_data, None  # user_feedback будет добавлен позже
                )
                self.performance_stats["learning_episodes"] += 1
                print(f"[EXPERT_AGENT] Эпизод обучения: {learning_episode.episode_id}")
            
            # Обновляем статистику успешности
            if expert_analysis.get("overall_confidence", 0) > 0.8:
                self.performance_stats["successful_analyses"] += 1
            
            # Проверяем достижение экспертного уровня
            self._check_expert_level_achievement()
            
            return response_data
            
        except (json.JSONDecodeError, ValueError) as e:
            # В случае ошибки парсинга возвращаем понятную ошибку
            error_msg = f"Экспертный агент вернул некорректный JSON. Ошибка: {e}"
            print(f"[EXPERT_AGENT] ОШИБКА: {error_msg}")
            return {
                "response_type": "error",
                "project_name": project_name or "Unknown",
                "content": {
                    "error": error_msg,
                    "raw_output": raw_output,
                    "question": question
                },
                "expert_analysis": expert_analysis
            }
    
    def _perform_expert_analysis(self, raw_output: str, question_context: QuestionContext,
                               cognitive_level: CognitiveLevel, reasoning_pattern: ReasoningPattern) -> dict:
        """Выполняет экспертный анализ ответа"""
        try:
            # Используем продвинутый движок мышления
            expert_analysis = self.thinking_engine.deep_analyze_requirement(
                raw_output, cognitive_level, reasoning_pattern
            )
            
            # Добавляем специфичные для вопроса инсайты
            expert_analysis["question_specific_insights"] = self._generate_expert_question_insights(
                question_context, raw_output, cognitive_level
            )
            
            # Генерируем экспертные рекомендации
            expert_analysis["expert_recommendations"] = self._generate_expert_recommendations(
                question_context, expert_analysis, cognitive_level
            )
            
            # Добавляем метакогнитивные инсайты
            expert_analysis["metacognitive_insights"] = self._generate_metacognitive_insights(
                question_context, expert_analysis
            )
            
            # Вычисляем общую уверенность
            expert_analysis["overall_confidence"] = self._calculate_overall_confidence(expert_analysis)
            
            return expert_analysis
            
        except Exception as e:
            print(f"[EXPERT_AGENT] Ошибка экспертного анализа: {e}")
            return {"error": f"Ошибка экспертного анализа: {e}"}
    
    def _generate_expert_question_insights(self, question_context: QuestionContext, 
                                         raw_output: str, cognitive_level: CognitiveLevel) -> list:
        """Генерирует экспертные инсайты специфичные для вопроса"""
        insights = []
        
        # Инсайты на основе когнитивного уровня
        if cognitive_level == CognitiveLevel.METACOGNITIVE:
            insights.append("Метакогнитивный анализ выявил глубокие паттерны мышления")
        
        if cognitive_level == CognitiveLevel.CREATIVE:
            insights.append("Креативный подход выявил инновационные решения")
        
        # Инсайты на основе сложности вопроса
        if question_context.complexity.value == "complex":
            insights.append("Комплексный вопрос требует системного подхода")
        
        if question_context.complexity.value == "multi_step":
            insights.append("Многошаговый вопрос требует последовательного анализа")
        
        # Инсайты на основе домена
        if question_context.domain == "technical":
            insights.append("Технический фокус требует архитектурного мышления")
        
        if question_context.domain == "risk":
            insights.append("Фокус на рисках требует превентивного мышления")
        
        # Инсайты на основе перспективы стейкхолдера
        if question_context.stakeholder_perspective == "developer":
            insights.append("Перспектива разработчика требует технической глубины")
        
        if question_context.stakeholder_perspective == "manager":
            insights.append("Перспектива менеджера требует бизнес-ориентированности")
        
        return insights
    
    def _generate_expert_recommendations(self, question_context: QuestionContext, 
                                       expert_analysis: dict, cognitive_level: CognitiveLevel) -> list:
        """Генерирует экспертные рекомендации"""
        recommendations = []
        
        # Рекомендации на основе качества анализа
        overall_confidence = expert_analysis.get("overall_confidence", 0)
        if overall_confidence < 0.7:
            recommendations.append("Требуется углубленный анализ для повышения уверенности")
        
        # Рекомендации на основе когнитивного уровня
        if cognitive_level == CognitiveLevel.SURFACE:
            recommendations.append("Рекомендуется перейти к более глубокому анализу")
        
        if cognitive_level == CognitiveLevel.EXPERT:
            recommendations.append("Экспертный анализ выявил стратегические возможности")
        
        # Рекомендации на основе рисков
        risk_assessment = expert_analysis.get("risk_assessment", {})
        if risk_assessment.get("overall_risk_level") == "high":
            recommendations.append("Высокие риски требуют немедленного внимания")
        
        # Рекомендации на основе критических проблем
        critical_issues = expert_analysis.get("critical_issues", [])
        if critical_issues:
            recommendations.extend([
                f"Критическая проблема требует решения: {issue}" for issue in critical_issues
            ])
        
        return recommendations
    
    def _generate_metacognitive_insights(self, question_context: QuestionContext, 
                                       expert_analysis: dict) -> dict:
        """Генерирует метакогнитивные инсайты"""
        return {
            "thinking_quality": "expert_level",
            "reasoning_effectiveness": expert_analysis.get("overall_confidence", 0.8),
            "knowledge_gaps": expert_analysis.get("knowledge_gaps", []),
            "improvement_suggestions": expert_analysis.get("improvement_suggestions", []),
            "learning_opportunities": expert_analysis.get("learning_opportunities", []),
            "cognitive_evolution": self._track_cognitive_evolution(question_context, expert_analysis)
        }
    
    def _track_cognitive_evolution(self, question_context: QuestionContext, expert_analysis: dict) -> dict:
        """Отслеживает когнитивную эволюцию"""
        evolution_data = {
            "timestamp": datetime.now().isoformat(),
            "question_complexity": question_context.complexity.value,
            "analysis_depth": expert_analysis.get("analysis_depth", 0),
            "confidence_level": expert_analysis.get("overall_confidence", 0),
            "cognitive_growth": True
        }
        
        self.performance_stats["cognitive_evolution"].append(evolution_data)
        
        # Ограничиваем размер истории
        if len(self.performance_stats["cognitive_evolution"]) > 100:
            self.performance_stats["cognitive_evolution"].pop(0)
        
        return evolution_data
    
    def _generate_expert_suggestions(self, question_context: QuestionContext, 
                                   response_data: dict, expert_analysis: dict,
                                   cognitive_level: CognitiveLevel) -> list:
        """Генерирует экспертные предложения по развитию темы"""
        suggestions = []
        
        # Базовые предложения из существующей системы
        base_suggestions = context_manager.get_topic_suggestions(
            question_context.intent.value, response_data["content"]
        )
        suggestions.extend(base_suggestions)
        
        # Экспертные предложения на основе анализа
        if expert_analysis.get("critical_issues"):
            suggestions.append("Расскажи подробнее о критических проблемах и их решениях")
        
        if expert_analysis.get("risk_assessment", {}).get("overall_risk_level") == "high":
            suggestions.append("Какие стратегии снижения рисков можно применить?")
        
        # Предложения на основе когнитивного уровня
        if cognitive_level == CognitiveLevel.CREATIVE:
            suggestions.append("Какие инновационные подходы можно рассмотреть?")
        
        if cognitive_level == CognitiveLevel.METACOGNITIVE:
            suggestions.append("Как можно улучшить процесс анализа требований?")
        
        # Предложения на основе последующих вопросов
        follow_up_questions = expert_analysis.get("follow_up_questions", [])
        suggestions.extend(follow_up_questions[:2])
        
        return suggestions[:5]
    
    def _create_expert_adaptive_context(self, question_context: QuestionContext,
                                      user_level: UserLevel, response_style: ResponseStyle,
                                      cognitive_level: CognitiveLevel) -> AdaptiveContext:
        """Создает адаптивный контекст с экспертными настройками"""
        # Определяем уровень мышления на основе когнитивного уровня
        thinking_level = ThinkingLevel.DETAILED
        if cognitive_level == CognitiveLevel.SURFACE:
            thinking_level = ThinkingLevel.SURFACE
        elif cognitive_level == CognitiveLevel.ANALYTICAL:
            thinking_level = ThinkingLevel.DETAILED
        elif cognitive_level == CognitiveLevel.SYNTHETIC:
            thinking_level = ThinkingLevel.DEEP
        elif cognitive_level in [CognitiveLevel.CREATIVE, CognitiveLevel.METACOGNITIVE]:
            thinking_level = ThinkingLevel.EXPERT
        
        return AdaptiveContext(
            user_level=user_level,
            response_style=response_style,
            thinking_level=thinking_level,
            domain_focus=question_context.domain,
            stakeholder_perspective=question_context.stakeholder_perspective,
            urgency=question_context.urgency,
            complexity=question_context.complexity,
            intent=question_context.intent
        )
    
    def _get_expert_prompt_template(self, question_type: str, question: str,
                                  adaptive_context: AdaptiveContext,
                                  cognitive_level: CognitiveLevel,
                                  reasoning_pattern: ReasoningPattern) -> PromptTemplate:
        """Получает экспертный промпт-шаблон"""
        # Если есть адаптивный контекст, используем адаптивную систему
        if adaptive_context:
            try:
                adaptive_prompt = self.adaptive_prompts.generate_adaptive_prompt(
                    question_type, "{context}", "{question}", adaptive_context
                )
                
                # Добавляем экспертную специфику
                expert_enhancement = f"""
ЭКСПЕРТНЫЙ УРОВЕНЬ АНАЛИЗА:
- Когнитивный уровень: {cognitive_level.value}
- Паттерн рассуждения: {reasoning_pattern.value}
- Глубина анализа: максимальная
- Фокус на инсайтах: высокий
- Метакогнитивное осознание: включено

{adaptive_prompt}
"""
                
                return PromptTemplate(template=expert_enhancement, input_variables=["context", "question"])
                
            except Exception as e:
                print(f"[EXPERT_AGENT] Ошибка адаптивного промпта: {e}")
        
        # Fallback на стандартные промпты с экспертными улучшениями
        return self._get_enhanced_standard_prompt(question_type, cognitive_level, reasoning_pattern)
    
    def _get_enhanced_standard_prompt(self, question_type: str, cognitive_level: CognitiveLevel,
                                    reasoning_pattern: ReasoningPattern) -> PromptTemplate:
        """Получает улучшенный стандартный промпт"""
        base_template = prompt_manager.get_prompt_template(question_type)
        
        # Добавляем экспертную специфику
        expert_enhancement = f"""

ЭКСПЕРТНЫЕ ВОЗМОЖНОСТИ:
- Когнитивный уровень: {cognitive_level.value}
- Паттерн рассуждения: {reasoning_pattern.value}
- Глубина анализа: экспертная
- Метакогнитивное осознание: активно
- Адаптивное обучение: включено

ИНСТРУКЦИИ ДЛЯ ЭКСПЕРТНОГО АНАЛИЗА:
- Проведи глубокий многоуровневый анализ
- Выяви скрытые паттерны и связи
- Предложи инновационные решения
- Оцени риски и возможности
- Дай стратегические рекомендации
- Проанализируй собственное мышление

"""
        
        enhanced_template = base_template.template + expert_enhancement
        return PromptTemplate(template=enhanced_template, input_variables=["context", "question"])
    
    def _calculate_overall_confidence(self, expert_analysis: dict) -> float:
        """Вычисляет общую уверенность в анализе"""
        confidence_factors = []
        
        # Уверенность из поверхностного анализа
        if "surface_analysis" in expert_analysis:
            confidence_factors.append(expert_analysis["surface_analysis"].get("confidence", 0.5))
        
        # Уверенность из глубокого анализа
        if "deep_analysis" in expert_analysis:
            confidence_factors.append(expert_analysis["deep_analysis"].get("confidence", 0.5))
        
        # Уверенность из системного анализа
        if "systemic_analysis" in expert_analysis:
            confidence_factors.append(expert_analysis["systemic_analysis"].get("confidence", 0.5))
        
        # Уверенность из креативного анализа
        if "creative_analysis" in expert_analysis:
            confidence_factors.append(expert_analysis["creative_analysis"].get("confidence", 0.5))
        
        # Вычисляем средневзвешенную уверенность
        if confidence_factors:
            return sum(confidence_factors) / len(confidence_factors)
        else:
            return 0.5
    
    def _check_expert_level_achievement(self):
        """Проверяет достижение экспертного уровня"""
        total_interactions = self.performance_stats["total_interactions"]
        successful_analyses = self.performance_stats["successful_analyses"]
        learning_episodes = self.performance_stats["learning_episodes"]
        
        if total_interactions > 0:
            success_rate = successful_analyses / total_interactions
            
            # Проверяем критерии экспертного уровня
            if (success_rate >= self.expert_thresholds["min_success_rate"] and
                learning_episodes >= self.expert_thresholds["min_learning_episodes"]):
                
                if not self.performance_stats["expert_level_achieved"]:
                    self.performance_stats["expert_level_achieved"] = True
                    print(f"[EXPERT_AGENT] 🎉 ДОСТИГНУТ ЭКСПЕРТНЫЙ УРОВЕНЬ!")
                    print(f"[EXPERT_AGENT] Успешность: {success_rate:.2%}")
                    print(f"[EXPERT_AGENT] Эпизоды обучения: {learning_episodes}")
    
    def _get_llm_provider(self, llm_provider: str):
        """Получает LLM провайдера (использует существующую логику)"""
        if llm_provider == "auto":
            # Используем Groq как основной провайдер
            llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
            print("[EXPERT_AGENT] Используем Groq LLM")
        else:
            if llm_provider == "groq":
                llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
                print("[EXPERT_AGENT] Используем Groq LLM")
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
            message = "Я готов помочь вам с экспертным анализом требований. Задайте мне вопрос о документе."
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
    
    def get_expert_statistics(self) -> dict:
        """Возвращает статистику экспертного агента"""
        learning_stats = self.learning_system.get_learning_statistics()
        
        # Получаем статистику интеллектуальной обработки
        intelligent_stats = self.intelligent_processor.get_performance_report()
        
        return {
            "performance_stats": self.performance_stats,
            "learning_statistics": learning_stats,
            "intelligent_processing_stats": intelligent_stats,
            "expert_level_achieved": self.performance_stats["expert_level_achieved"],
            "cognitive_evolution": self.performance_stats["cognitive_evolution"][-10:],  # Последние 10
            "success_rate": (
                self.performance_stats["successful_analyses"] / self.performance_stats["total_interactions"]
                if self.performance_stats["total_interactions"] > 0 else 0
            )
        }

# Глобальный экземпляр экспертного агента
expert_agent_system = ExpertAgentSystem()
