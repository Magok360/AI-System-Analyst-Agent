"""
Расширенная система понимания вопросов и синонимов
Для улучшения мышления и глубокого анализа требований
"""

import re
from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass
from enum import Enum

class QuestionComplexity(Enum):
    SIMPLE = "simple"           # "Что такое BR-001?"
    COMPLEX = "complex"         # "Сравни BR-001 и BR-002, найди проблемы"
    MULTI_STEP = "multi_step"   # "Проанализируй все требования, найди противоречия, предложи решения"

class QuestionIntent(Enum):
    ANALYZE = "analyze"         # Анализ требований
    COMPARE = "compare"         # Сравнение
    EXPLAIN = "explain"         # Объяснение
    FIND_PROBLEMS = "find_problems"  # Поиск проблем
    SUGGEST_IMPROVEMENTS = "suggest_improvements"  # Предложения улучшений
    VALIDATE = "validate"       # Валидация требований
    GENERATE_CRITERIA = "generate_criteria"  # Генерация критериев
    ASSESS_RISKS = "assess_risks"  # Оценка рисков
    PLAN_IMPLEMENTATION = "plan_implementation"  # Планирование реализации

@dataclass
class QuestionContext:
    """Контекст вопроса для глубокого понимания"""
    complexity: QuestionComplexity
    intent: QuestionIntent
    entities: List[str]  # BR-001, GYM-002, etc.
    keywords: List[str]  # ключевые слова
    domain: str  # business, technical, risk, etc.
    urgency: str  # high, medium, low
    stakeholder_perspective: str  # analyst, developer, manager, etc.

class EnhancedQuestionUnderstanding:
    """Расширенная система понимания вопросов"""
    
    def __init__(self):
        self._init_synonyms()
        self._init_intent_patterns()
        self._init_domain_keywords()
        self._init_stakeholder_patterns()
    
    def _init_synonyms(self):
        """Инициализация расширенной базы синонимов"""
        self.synonyms = {
            # Анализ и оценка
            "analyze": [
                "проанализируй", "анализ", "оцени", "проверь", "изучи", "рассмотри",
                "исследуй", "разбери", "разложи", "вскрой", "выяви", "определи",
                "диагностируй", "аудит", "инспекция", "экспертиза", "оценка качества",
                "проверка на соответствие", "валидация", "верификация", "тестирование"
            ],
            
            # Сравнение
            "compare": [
                "сравни", "сопоставь", "противопоставь", "сравнение", "разница",
                "отличие", "сходство", "различия", "общее", "частное", "аналогия",
                "контраст", "параллель", "соотношение", "корреляция", "связь"
            ],
            
            # Объяснение
            "explain": [
                "объясни", "расскажи", "опиши", "покажи", "продемонстрируй",
                "раскрой", "поясни", "разъясни", "истолкуй", "интерпретируй",
                "демонстрируй", "иллюстрируй", "обоснуй", "аргументируй", "мотивируй"
            ],
            
            # Поиск проблем
            "find_problems": [
                "проблемы", "ошибки", "недостатки", "противоречия", "конфликты",
                "несоответствия", "лакуны", "пробелы", "слабости", "уязвимости",
                "риски", "угрозы", "подводные камни", "ловушки", "недоработки"
            ],
            
            # Улучшения
            "improve": [
                "улучши", "оптимизируй", "усовершенствуй", "модернизируй",
                "рефактори", "переработай", "доработай", "исправь", "исправления",
                "рекомендации", "предложения", "советы", "решения", "альтернативы"
            ],
            
            # Детализация
            "detail": [
                "детальнее", "подробнее", "детально", "подробно", "глубже",
                "расширенно", "полнее", "всесторонне", "комплексно", "тщательно",
                "скрупулезно", "досконально", "исчерпывающе", "полно", "глубоко"
            ],
            
            # Валидация
            "validate": [
                "валидируй", "проверь корректность", "убедись", "подтверди",
                "верифицируй", "тестируй", "проверь на ошибки", "контроль качества",
                "проверка соответствия", "соответствие стандартам", "проверка целостности"
            ]
        }
    
    def _init_intent_patterns(self):
        """Паттерны для определения намерений"""
        self.intent_patterns = {
            QuestionIntent.ANALYZE: [
                r"проанализируй\s+(?:все\s+)?требования",
                r"оцени\s+(?:качество\s+)?требований",
                r"проверь\s+(?:корректность\s+)?требований",
                r"изучи\s+(?:детально\s+)?требования",
                r"что\s+думаешь\s+о\s+требованиях"
            ],
            
            QuestionIntent.COMPARE: [
                r"сравни\s+(?:требования\s+)?(?:br-\d+|gym-\d+|ap-\d+)",
                r"какая\s+разница\s+между",
                r"чем\s+отличается",
                r"что\s+общего\s+у",
                r"противопоставь\s+требования"
            ],
            
            QuestionIntent.EXPLAIN: [
                r"объясни\s+(?:требование\s+)?(?:br-\d+|gym-\d+|ap-\d+)",
                r"расскажи\s+о\s+(?:требовании\s+)?(?:br-\d+|gym-\d+|ap-\d+)",
                r"что\s+такое\s+(?:br-\d+|gym-\d+|ap-\d+)",
                r"как\s+работает\s+(?:требование\s+)?(?:br-\d+|gym-\d+|ap-\d+)"
            ],
            
            QuestionIntent.FIND_PROBLEMS: [
                r"найди\s+(?:проблемы|ошибки|недостатки|противоречия)",
                r"есть\s+ли\s+(?:проблемы|ошибки|недостатки)",
                r"какие\s+(?:проблемы|риски|подводные\s+камни)",
                r"что\s+может\s+пойти\s+не\s+так",
                r"выяви\s+(?:проблемы|несоответствия)"
            ],
            
            QuestionIntent.SUGGEST_IMPROVEMENTS: [
                r"как\s+улучшить\s+требования",
                r"предложи\s+(?:улучшения|решения)",
                r"что\s+можно\s+исправить",
                r"дай\s+рекомендации",
                r"какие\s+предложения"
            ],
            
            QuestionIntent.VALIDATE: [
                r"валидируй\s+требования",
                r"проверь\s+корректность",
                r"соответствуют\s+ли\s+стандартам",
                r"правильно\s+ли\s+сформулированы",
                r"можно\s+ли\s+реализовать"
            ],
            
            QuestionIntent.GENERATE_CRITERIA: [
                r"критерии\s+приемки",
                r"критерии\s+успеха",
                r"как\s+проверить\s+реализацию",
                r"что\s+считать\s+готовым",
                r"приемочные\s+тесты"
            ],
            
            QuestionIntent.ASSESS_RISKS: [
                r"риски\s+реализации",
                r"что\s+может\s+пойти\s+не\s+так",
                r"подводные\s+камни",
                r"потенциальные\s+проблемы",
                r"оцени\s+риски"
            ],
            
            QuestionIntent.PLAN_IMPLEMENTATION: [
                r"как\s+реализовать",
                r"план\s+разработки",
                r"этапы\s+реализации",
                r"последовательность\s+работ",
                r"с\s+чего\s+начать"
            ]
        }
    
    def _init_domain_keywords(self):
        """Ключевые слова по доменам"""
        self.domain_keywords = {
            "business": [
                "бизнес", "процесс", "workflow", "сценарий", "use case",
                "стейкхолдер", "пользователь", "роль", "права", "доступ"
            ],
            "technical": [
                "технический", "архитектура", "система", "модуль", "компонент",
                "интерфейс", "api", "база данных", "интеграция", "развертывание"
            ],
            "quality": [
                "качество", "тестирование", "валидация", "верификация",
                "соответствие", "стандарты", "метрики", "kpi", "критерии"
            ],
            "risk": [
                "риск", "угроза", "уязвимость", "зависимость", "ограничение",
                "assumption", "предположение", "неопределенность", "сложность"
            ]
        }
    
    def _init_stakeholder_patterns(self):
        """Паттерны для определения перспективы стейкхолдера"""
        self.stakeholder_patterns = {
            "analyst": [
                "аналитик", "системный аналитик", "бизнес-аналитик",
                "требования", "анализ", "спецификация", "документация"
            ],
            "developer": [
                "разработчик", "программист", "инженер", "код", "реализация",
                "техническая", "архитектура", "алгоритм", "оптимизация"
            ],
            "manager": [
                "менеджер", "руководитель", "управление", "проект", "бюджет",
                "сроки", "ресурсы", "команда", "планирование", "контроль"
            ],
            "tester": [
                "тестировщик", "qa", "тестирование", "баги", "дефекты",
                "критерии приемки", "тест-кейсы", "валидация", "верификация"
            ],
            "user": [
                "пользователь", "клиент", "заказчик", "интерфейс", "удобство",
                "опыт", "ux", "usability", "доступность", "простота"
            ]
        }
    
    def understand_question(self, question: str) -> QuestionContext:
        """
        Глубокое понимание вопроса с извлечением всех аспектов
        """
        question_lower = question.lower().strip()
        
        # Определяем сложность
        complexity = self._determine_complexity(question_lower)
        
        # Определяем намерение
        intent = self._determine_intent(question_lower)
        
        # Извлекаем сущности (BR-001, GYM-002, etc.)
        entities = self._extract_entities(question_lower)
        
        # Извлекаем ключевые слова
        keywords = self._extract_keywords(question_lower)
        
        # Определяем домен
        domain = self._determine_domain(keywords)
        
        # Определяем срочность
        urgency = self._determine_urgency(question_lower)
        
        # Определяем перспективу стейкхолдера
        stakeholder_perspective = self._determine_stakeholder_perspective(question_lower, keywords)
        
        return QuestionContext(
            complexity=complexity,
            intent=intent,
            entities=entities,
            keywords=keywords,
            domain=domain,
            urgency=urgency,
            stakeholder_perspective=stakeholder_perspective
        )
    
    def _determine_complexity(self, question: str) -> QuestionComplexity:
        """Определяет сложность вопроса"""
        # Простые вопросы - один объект, одно действие
        simple_patterns = [
            r"что\s+такое\s+(?:br-\d+|gym-\d+|ap-\d+)",
            r"объясни\s+(?:требование\s+)?(?:br-\d+|gym-\d+|ap-\d+)",
            r"расскажи\s+о\s+(?:требовании\s+)?(?:br-\d+|gym-\d+|ap-\d+)"
        ]
        
        # Сложные вопросы - несколько объектов или действий
        complex_patterns = [
            r"сравни\s+.*\s+и\s+.*",
            r".*\s+и\s+.*\s+и\s+.*",  # множественные "и"
            r"проанализируй\s+и\s+найди",
            r"сравни\s+.*\s+потом\s+.*"
        ]
        
        # Многошаговые вопросы - последовательность действий
        multi_step_patterns = [
            r".*\s+потом\s+.*",
            r".*\s+затем\s+.*",
            r".*\s+после\s+этого\s+.*",
            r"сначала\s+.*\s+потом\s+.*",
            r"в\s+первую\s+очередь\s+.*\s+во\s+вторую\s+.*"
        ]
        
        if any(re.search(pattern, question) for pattern in multi_step_patterns):
            return QuestionComplexity.MULTI_STEP
        elif any(re.search(pattern, question) for pattern in complex_patterns):
            return QuestionComplexity.COMPLEX
        elif any(re.search(pattern, question) for pattern in simple_patterns):
            return QuestionComplexity.SIMPLE
        else:
            return QuestionComplexity.SIMPLE
    
    def _determine_intent(self, question: str) -> QuestionIntent:
        """Определяет намерение вопроса"""
        for intent, patterns in self.intent_patterns.items():
            if any(re.search(pattern, question) for pattern in patterns):
                return intent
        return QuestionIntent.ANALYZE  # по умолчанию
    
    def _extract_entities(self, question: str) -> List[str]:
        """Извлекает сущности из вопроса (BR-001, GYM-002, etc.)"""
        entity_patterns = [
            r'br-\d+',
            r'gym-\d+',
            r'ap-\d+',
            r'requirement-\d+',
            r'треб-\d+',
            r'требование-\d+'
        ]
        
        entities = []
        for pattern in entity_patterns:
            matches = re.findall(pattern, question, re.IGNORECASE)
            entities.extend(matches)
        
        return list(set(entities))  # убираем дубликаты
    
    def _extract_keywords(self, question: str) -> List[str]:
        """Извлекает ключевые слова из вопроса"""
        # Объединяем все синонимы в один список
        all_synonyms = []
        for synonym_group in self.synonyms.values():
            all_synonyms.extend(synonym_group)
        
        # Находим ключевые слова в вопросе
        keywords = []
        for synonym in all_synonyms:
            if synonym in question:
                keywords.append(synonym)
        
        return keywords
    
    def _determine_domain(self, keywords: List[str]) -> str:
        """Определяет домен вопроса"""
        domain_scores = {}
        
        for domain, domain_keywords in self.domain_keywords.items():
            score = sum(1 for keyword in keywords if keyword in domain_keywords)
            if score > 0:
                domain_scores[domain] = score
        
        if domain_scores:
            return max(domain_scores, key=domain_scores.get)
        return "business"  # по умолчанию
    
    def _determine_urgency(self, question: str) -> str:
        """Определяет срочность вопроса"""
        high_urgency_words = [
            "срочно", "немедленно", "быстро", "приоритет", "критично",
            "важно", "необходимо", "требуется", "нужно срочно"
        ]
        
        low_urgency_words = [
            "когда-нибудь", "не спеша", "по возможности", "в свободное время",
            "не критично", "можно подождать"
        ]
        
        if any(word in question for word in high_urgency_words):
            return "high"
        elif any(word in question for word in low_urgency_words):
            return "low"
        else:
            return "medium"
    
    def _determine_stakeholder_perspective(self, question: str, keywords: List[str]) -> str:
        """Определяет перспективу стейкхолдера"""
        perspective_scores = {}
        
        for perspective, perspective_keywords in self.stakeholder_patterns.items():
            score = sum(1 for keyword in keywords if keyword in perspective_keywords)
            if score > 0:
                perspective_scores[perspective] = score
        
        if perspective_scores:
            return max(perspective_scores, key=perspective_scores.get)
        return "analyst"  # по умолчанию
    
    def generate_follow_up_questions(self, context: QuestionContext) -> List[str]:
        """Генерирует умные последующие вопросы на основе контекста"""
        follow_ups = []
        
        if context.intent == QuestionIntent.ANALYZE:
            follow_ups.extend([
                "Какие критерии приемки можно предложить?",
                "Какие вопросы нужно задать стейкхолдерам?",
                "Какие подводные камни могут быть при реализации?",
                "Как это требование связано с другими?"
            ])
        
        elif context.intent == QuestionIntent.COMPARE:
            follow_ups.extend([
                "Какие общие проблемы у этих требований?",
                "Можно ли объединить эти требования?",
                "Какие рекомендации по улучшению каждого?",
                "Какие риски при реализации обоих?"
            ])
        
        elif context.intent == QuestionIntent.EXPLAIN:
            follow_ups.extend([
                "Какие неочевидные аспекты этого требования?",
                "Какие альтернативные способы реализации?",
                "Какие зависимости от других требований?",
                "Как это влияет на пользователей?"
            ])
        
        # Добавляем вопросы в зависимости от домена
        if context.domain == "technical":
            follow_ups.extend([
                "Какие технические ограничения?",
                "Как это интегрируется с существующими системами?",
                "Какие технологии лучше использовать?"
            ])
        
        elif context.domain == "risk":
            follow_ups.extend([
                "Какие риски реализации?",
                "Что может пойти не так?",
                "Какие меры по снижению рисков?"
            ])
        
        return follow_ups[:3]  # Возвращаем максимум 3 вопроса
    
    def suggest_improvement_areas(self, context: QuestionContext) -> List[str]:
        """Предлагает области для улучшения на основе контекста"""
        improvements = []
        
        if context.complexity == QuestionComplexity.SIMPLE:
            improvements.extend([
                "Можно ли детализировать это требование?",
                "Какие аспекты не покрыты?",
                "Как это связано с бизнес-целями?"
            ])
        
        elif context.complexity == QuestionComplexity.COMPLEX:
            improvements.extend([
                "Можно ли разбить на более простые требования?",
                "Какие приоритеты у компонентов?",
                "Как обеспечить согласованность?"
            ])
        
        if context.stakeholder_perspective == "developer":
            improvements.extend([
                "Какие технические детали нужно добавить?",
                "Как тестировать это требование?",
                "Какие API нужны?"
            ])
        
        elif context.stakeholder_perspective == "manager":
            improvements.extend([
                "Какие ресурсы потребуются?",
                "Какие сроки реализации?",
                "Как измерить успех?"
            ])
        
        return improvements[:3]

# Глобальный экземпляр
enhanced_question_understanding = EnhancedQuestionUnderstanding()
