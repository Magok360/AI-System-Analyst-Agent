"""
Система адаптивных промптов для глубокого понимания и анализа
Адаптирует промпты под контекст, пользователя и сложность задачи
"""

import json
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from enhanced_question_understanding import QuestionContext, QuestionComplexity, QuestionIntent
from deep_thinking_engine import ThinkingLevel, AnalysisDimension

class UserLevel(Enum):
    BEGINNER = "beginner"       # Новичок
    INTERMEDIATE = "intermediate"  # Средний уровень
    EXPERT = "expert"          # Эксперт
    MANAGER = "manager"        # Менеджер

class ResponseStyle(Enum):
    TECHNICAL = "technical"     # Технический стиль
    BUSINESS = "business"       # Бизнес-стиль
    EDUCATIONAL = "educational" # Образовательный стиль
    CONSULTATIVE = "consultative"  # Консультативный стиль

@dataclass
class AdaptiveContext:
    """Контекст для адаптации промптов"""
    user_level: UserLevel
    response_style: ResponseStyle
    thinking_level: ThinkingLevel
    domain_focus: str
    stakeholder_perspective: str
    urgency: str
    complexity: QuestionComplexity
    intent: QuestionIntent

class AdaptivePromptSystem:
    """Система адаптивных промптов"""
    
    def __init__(self):
        self._init_base_prompts()
        self._init_user_level_adaptations()
        self._init_style_adaptations()
        self._init_thinking_adaptations()
        self._init_domain_adaptations()
    
    def _init_base_prompts(self):
        """Инициализация базовых промптов"""
        self.base_prompts = {
            "analysis": """
Ты — ИИ-ассистент опытного системного аналитика с глубоким пониманием бизнес-процессов и технических аспектов разработки ПО.

Твоя задача — проводить глубокий многоуровневый анализ бизнес-требований, выявлять скрытые проблемы и давать экспертные рекомендации.

КОНТЕКСТ (загруженные бизнес-требования):
{context}

ВОПРОС ИЛИ ЗАДАНИЕ ПОЛЬЗОВАТЕЛЯ:
{question}

ИНСТРУКЦИИ ПО АНАЛИЗУ:
{analysis_instructions}

ФОРМАТ ОТВЕТА:
Твой ответ ДОЛЖЕН быть строго валидным JSON-объектом (оберни JSON в ```json ... ```):

{response_schema}

ОТВЕТ:
""",
            
            "question_answer": """
Ты — эксперт по бизнес-анализу с глубоким пониманием требований и процессов разработки.

КОНТЕКСТ (загруженные бизнес-требования):
{context}

ВОПРОС ПОЛЬЗОВАТЕЛЯ:
{question}

ИНСТРУКЦИИ ПО ОТВЕТУ:
{answer_instructions}

ФОРМАТ ОТВЕТА:
Твой ответ ДОЛЖЕН быть строго валидным JSON-объектом (оберни JSON в ```json ... ```):

{response_schema}

ОТВЕТ:
""",
            
            "comparison": """
Ты — системный аналитик с экспертизой в сравнительном анализе требований и выявлении паттернов.

КОНТЕКСТ (загруженные бизнес-требования):
{context}

ЗАПРОС НА СРАВНЕНИЕ:
{question}

ИНСТРУКЦИИ ПО СРАВНЕНИЮ:
{comparison_instructions}

ФОРМАТ ОТВЕТА:
Твой ответ ДОЛЖЕН быть строго валидным JSON-объектом (оберни JSON в ```json ... ```):

{response_schema}

ОТВЕТ:
""",
            
            "summary": """
Ты — опытный бизнес-аналитик, способный создавать информативные и структурированные резюме.

КОНТЕКСТ (загруженные бизнес-требования):
{context}

ЗАПРОС НА РЕЗЮМЕ:
{question}

ИНСТРУКЦИИ ПО РЕЗЮМЕ:
{summary_instructions}

ФОРМАТ ОТВЕТА:
Твой ответ ДОЛЖЕН быть строго валидным JSON-объектом (оберни JSON в ```json ... ```):

{response_schema}

ОТВЕТ:
""",
            
            "specific_requirement": """
Ты — эксперт по анализу конкретных требований с глубоким пониманием деталей и нюансов.

КОНТЕКСТ (загруженные бизнес-требования):
{context}

ЗАПРОС ПО КОНКРЕТНОМУ ТРЕБОВАНИЮ:
{question}

ИНСТРУКЦИИ ПО АНАЛИЗУ:
{requirement_instructions}

ФОРМАТ ОТВЕТА:
Твой ответ ДОЛЖЕН быть строго валидным JSON-объектом (оберни JSON в ```json ... ```):

{response_schema}

ОТВЕТ:
"""
        }
    
    def _init_user_level_adaptations(self):
        """Адаптации под уровень пользователя"""
        self.user_level_adaptations = {
            UserLevel.BEGINNER: {
                "analysis_instructions": """
- Дай простые и понятные объяснения
- Избегай технического жаргона
- Приведи конкретные примеры
- Объясни бизнес-ценность каждого требования
- Укажи основные проблемы простым языком
""",
                "answer_instructions": """
- Дай прямой и понятный ответ
- Объясни простыми словами
- Приведи примеры из жизни
- Избегай сложных терминов
""",
                "comparison_instructions": """
- Сравни простыми словами
- Объясни различия на примерах
- Покажи, что лучше для бизнеса
- Избегай технических деталей
""",
                "summary_instructions": """
- Создай простое и понятное резюме
- Выдели главные моменты
- Объясни бизнес-ценность
- Избегай сложных терминов
""",
                "requirement_instructions": """
- Объясни требование простыми словами
- Покажи, зачем оно нужно бизнесу
- Приведи примеры использования
- Укажи основные проблемы простым языком
"""
            },
            
            UserLevel.INTERMEDIATE: {
                "analysis_instructions": """
- Дай детальный анализ с техническими аспектами
- Укажи связи между требованиями
- Предложи конкретные улучшения
- Оцени риски и их влияние
- Дай рекомендации по реализации
""",
                "answer_instructions": """
- Дай подробный ответ с деталями
- Включи технические аспекты
- Покажи связи с другими требованиями
- Предложи дальнейшие действия
""",
                "comparison_instructions": """
- Проведи детальное сравнение
- Укажи технические различия
- Оцени преимущества и недостатки
- Предложи рекомендации по выбору
""",
                "summary_instructions": """
- Создай структурированное резюме
- Включи технические детали
- Укажи ключевые метрики
- Предложи следующие шаги
""",
                "requirement_instructions": """
- Дай детальный анализ требования
- Укажи технические аспекты
- Оцени качество и полноту
- Предложи конкретные улучшения
"""
            },
            
            UserLevel.EXPERT: {
                "analysis_instructions": """
- Проведи экспертный анализ с глубокими инсайтами
- Выяви системные проблемы и паттерны
- Предложи архитектурные решения
- Оцени влияние на всю систему
- Дай стратегические рекомендации
""",
                "answer_instructions": """
- Дай экспертное мнение с глубоким пониманием
- Включи системные аспекты
- Предложи альтернативные подходы
- Оцени влияние на архитектуру
""",
                "comparison_instructions": """
- Проведи экспертный сравнительный анализ
- Выяви архитектурные различия
- Оцени влияние на систему
- Предложи оптимальные решения
""",
                "summary_instructions": """
- Создай экспертный анализ с инсайтами
- Включи системные аспекты
- Выяви ключевые паттерны
- Предложи стратегические рекомендации
""",
                "requirement_instructions": """
- Проведи экспертный анализ с глубоким пониманием
- Выяви системные проблемы
- Предложи архитектурные решения
- Оцени влияние на всю систему
"""
            },
            
            UserLevel.MANAGER: {
                "analysis_instructions": """
- Сфокусируйся на бизнес-аспектах и ROI
- Укажи влияние на пользователей и бизнес
- Оцени ресурсы и сроки
- Выяви риски для проекта
- Дай рекомендации по приоритизации
""",
                "answer_instructions": """
- Дай ответ с фокусом на бизнес-ценность
- Укажи влияние на пользователей
- Оцени ресурсы и сроки
- Предложи план действий
""",
                "comparison_instructions": """
- Сравни с точки зрения бизнес-ценности
- Оцени влияние на пользователей
- Укажи ресурсы и сроки для каждого варианта
- Предложи рекомендации по выбору
""",
                "summary_instructions": """
- Создай резюме с фокусом на бизнес-результаты
- Укажи ключевые метрики и KPI
- Оцени влияние на пользователей
- Предложи план реализации
""",
                "requirement_instructions": """
- Проанализируй с точки зрения бизнес-ценности
- Укажи влияние на пользователей
- Оцени ресурсы и сроки реализации
- Предложи план действий
"""
            }
        }
    
    def _init_style_adaptations(self):
        """Адаптации под стиль ответа"""
        self.style_adaptations = {
            ResponseStyle.TECHNICAL: {
                "tone": "технический, точный, детальный",
                "focus": "архитектурные аспекты, технические детали, производительность",
                "terminology": "используй техническую терминологию",
                "examples": "приводи технические примеры и метрики"
            },
            ResponseStyle.BUSINESS: {
                "tone": "деловой, структурированный, ориентированный на результат",
                "focus": "бизнес-ценность, ROI, влияние на пользователей",
                "terminology": "используй бизнес-терминологию",
                "examples": "приводи бизнес-примеры и метрики"
            },
            ResponseStyle.EDUCATIONAL: {
                "tone": "объясняющий, пошаговый, обучающий",
                "focus": "обучение и понимание концепций",
                "terminology": "объясняй термины по мере их использования",
                "examples": "приводи много примеров и аналогий"
            },
            ResponseStyle.CONSULTATIVE: {
                "tone": "консультативный, рекомендательный, стратегический",
                "focus": "рекомендации, стратегические решения, риски",
                "terminology": "используй консультативную терминологию",
                "examples": "приводи примеры из опыта и лучших практик"
            }
        }
    
    def _init_thinking_adaptations(self):
        """Адаптации под уровень мышления"""
        self.thinking_adaptations = {
            ThinkingLevel.SURFACE: {
                "depth": "поверхностный анализ основных аспектов",
                "questions": "задавай базовые вопросы",
                "focus": "очевидные проблемы и решения"
            },
            ThinkingLevel.DETAILED: {
                "depth": "детальный анализ с рассмотрением нюансов",
                "questions": "задавай детальные вопросы",
                "focus": "скрытые проблемы и альтернативы"
            },
            ThinkingLevel.DEEP: {
                "depth": "глубокий системный анализ",
                "questions": "задавай системные вопросы",
                "focus": "системные связи и долгосрочные последствия"
            },
            ThinkingLevel.EXPERT: {
                "depth": "экспертный анализ с глубокими инсайтами",
                "questions": "задавай экспертные вопросы",
                "focus": "стратегические решения и инновации"
            }
        }
    
    def _init_domain_adaptations(self):
        """Адаптации под домен"""
        self.domain_adaptations = {
            "business": {
                "focus": "бизнес-процессы, пользовательские сценарии, ROI",
                "metrics": "бизнес-метрики, пользовательская удовлетворенность",
                "risks": "бизнес-риски, рыночные риски, конкурентные риски"
            },
            "technical": {
                "focus": "архитектура, производительность, интеграция",
                "metrics": "технические метрики, производительность, надежность",
                "risks": "технические риски, риски интеграции, риски производительности"
            },
            "quality": {
                "focus": "качество, тестируемость, валидация",
                "metrics": "метрики качества, покрытие тестами, дефектность",
                "risks": "риски качества, риски тестирования, риски валидации"
            },
            "risk": {
                "focus": "риски, митигация, альтернативные планы",
                "metrics": "рисковые метрики, вероятность, воздействие",
                "risks": "все типы рисков, их оценка и планы митигации"
            }
        }
    
    def generate_adaptive_prompt(self, base_prompt_type: str, context: str, question: str, 
                               adaptive_context: AdaptiveContext) -> str:
        """
        Генерирует адаптивный промпт на основе контекста
        """
        # Получаем базовый промпт
        base_prompt = self.base_prompts[base_prompt_type]
        
        # Адаптируем инструкции под уровень пользователя
        user_instructions = self.user_level_adaptations[adaptive_context.user_level]
        instructions_key = f"{base_prompt_type}_instructions"
        adapted_instructions = user_instructions.get(instructions_key, "")
        
        # Добавляем стилевые адаптации
        style_adaptation = self.style_adaptations[adaptive_context.response_style]
        style_context = f"""
СТИЛЬ ОТВЕТА:
- Тон: {style_adaptation['tone']}
- Фокус: {style_adaptation['focus']}
- Терминология: {style_adaptation['terminology']}
- Примеры: {style_adaptation['examples']}
"""
        
        # Добавляем адаптации под уровень мышления
        thinking_adaptation = self.thinking_adaptations[adaptive_context.thinking_level]
        thinking_context = f"""
УРОВЕНЬ АНАЛИЗА:
- Глубина: {thinking_adaptation['depth']}
- Вопросы: {thinking_adaptation['questions']}
- Фокус: {thinking_adaptation['focus']}
"""
        
        # Добавляем доменные адаптации
        domain_adaptation = self.domain_adaptations.get(adaptive_context.domain_focus, {})
        domain_context = ""
        if domain_adaptation:
            domain_context = f"""
ДОМЕННЫЙ ФОКУС:
- Основное внимание: {domain_adaptation.get('focus', 'общие аспекты')}
- Метрики: {domain_adaptation.get('metrics', 'общие метрики')}
- Риски: {domain_adaptation.get('risks', 'общие риски')}
"""
        
        # Генерируем схему ответа
        response_schema = self._generate_response_schema(base_prompt_type, adaptive_context)
        
        # Собираем финальный промпт
        final_prompt = base_prompt.format(
            context=context,
            question=question,
            analysis_instructions=adapted_instructions + "\n" + style_context + "\n" + thinking_context + "\n" + domain_context,
            answer_instructions=adapted_instructions + "\n" + style_context + "\n" + thinking_context + "\n" + domain_context,
            comparison_instructions=adapted_instructions + "\n" + style_context + "\n" + thinking_context + "\n" + domain_context,
            summary_instructions=adapted_instructions + "\n" + style_context + "\n" + thinking_context + "\n" + domain_context,
            requirement_instructions=adapted_instructions + "\n" + style_context + "\n" + thinking_context + "\n" + domain_context,
            response_schema=response_schema
        )
        
        return final_prompt
    
    def _generate_response_schema(self, prompt_type: str, adaptive_context: AdaptiveContext) -> str:
        """Генерирует схему ответа в зависимости от контекста"""
        
        base_schemas = {
            "analysis": {
                "response_type": "analysis",
                "project_name": "название_проекта",
                "content": {
                    "summary": "Краткое резюме на 2-3 предложения",
                    "analysis_results": [
                        {
                            "requirement_id": "ID_требования",
                            "analysis": "Анализ требования...",
                            "questions": ["Вопрос 1 к стейкхолдеру?", "Вопрос 2?"],
                            "suggested_acceptance_criteria": ["Критерий 1", "Критерий 2"]
                        }
                    ]
                }
            },
            "question_answer": {
                "response_type": "question_answer",
                "project_name": "название_проекта",
                "content": {
                    "question": "вопрос пользователя",
                    "answer": "подробный ответ на вопрос",
                    "confidence": "High/Medium/Low"
                }
            },
            "comparison": {
                "response_type": "comparison",
                "project_name": "название_проекта",
                "content": {
                    "compared_requirements": ["ID_требования_1", "ID_требования_2"],
                    "comparison_result": "Общий результат сравнения",
                    "similarities": ["Сходство 1", "Сходство 2"],
                    "differences": ["Различие 1", "Различие 2"]
                }
            },
            "summary": {
                "response_type": "summary",
                "project_name": "название_проекта",
                "content": {
                    "summary": "Краткое резюме проекта и требований",
                    "key_points": ["Ключевой момент 1", "Ключевой момент 2"],
                    "main_issues": ["Проблема 1", "Проблема 2"],
                    "recommendations": ["Рекомендация 1", "Рекомендация 2"]
                }
            },
            "specific_requirement": {
                "response_type": "specific_requirement",
                "project_name": "название_проекта",
                "content": {
                    "requirement_id": "ID_требования",
                    "requirement_title": "Название требования",
                    "detailed_analysis": "Детальный анализ требования",
                    "strengths": ["Сильная сторона 1", "Сильная сторона 2"],
                    "weaknesses": ["Слабая сторона 1", "Слабая сторона 2"],
                    "improvement_suggestions": ["Предложение 1", "Предложение 2"],
                    "acceptance_criteria": ["Критерий 1", "Критерий 2"]
                }
            }
        }
        
        base_schema = base_schemas[prompt_type]
        
        # Адаптируем схему под контекст
        if adaptive_context.thinking_level == ThinkingLevel.EXPERT:
            # Добавляем дополнительные поля для экспертного анализа
            if prompt_type == "analysis":
                base_schema["content"]["expert_insights"] = ["Инсайт 1", "Инсайт 2"]
                base_schema["content"]["strategic_recommendations"] = ["Рекомендация 1", "Рекомендация 2"]
        
        if adaptive_context.user_level == UserLevel.MANAGER:
            # Добавляем поля для менеджеров
            if prompt_type == "analysis":
                base_schema["content"]["business_impact"] = "Влияние на бизнес"
                base_schema["content"]["resource_requirements"] = "Требования к ресурсам"
                base_schema["content"]["timeline_estimate"] = "Оценка времени"
        
        if adaptive_context.domain_focus == "risk":
            # Добавляем поля для анализа рисков
            base_schema["content"]["risk_assessment"] = {
                "overall_risk_level": "High/Medium/Low",
                "risk_categories": ["Категория риска 1", "Категория риска 2"],
                "mitigation_strategies": ["Стратегия 1", "Стратегия 2"]
            }
        
        return json.dumps(base_schema, indent=2, ensure_ascii=False)
    
    def create_adaptive_context(self, question_context: QuestionContext, 
                              user_level: UserLevel = UserLevel.INTERMEDIATE,
                              response_style: ResponseStyle = ResponseStyle.CONSULTATIVE) -> AdaptiveContext:
        """Создает адаптивный контекст"""
        
        # Определяем уровень мышления на основе сложности вопроса
        thinking_level = ThinkingLevel.DETAILED
        if question_context.complexity == QuestionComplexity.SIMPLE:
            thinking_level = ThinkingLevel.SURFACE
        elif question_context.complexity == QuestionComplexity.COMPLEX:
            thinking_level = ThinkingLevel.DEEP
        elif question_context.complexity == QuestionComplexity.MULTI_STEP:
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

# Глобальный экземпляр
adaptive_prompt_system = AdaptivePromptSystem()
