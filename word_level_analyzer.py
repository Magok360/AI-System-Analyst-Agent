"""
Система анализа на уровне отдельных слов
Позволяет модели самостоятельно понимать и анализировать каждое слово в запросе
"""

import re
import json
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False
from collections import Counter

class WordType(Enum):
    """Типы слов в запросе"""
    ACTION = "action"           # Действие (анализировать, объяснить)
    OBJECT = "object"           # Объект (требование, документ)
    QUALIFIER = "qualifier"     # Квалификатор (детально, подробно)
    QUESTION_WORD = "question_word"  # Вопросительное слово (что, как)
    IDENTIFIER = "identifier"   # Идентификатор (AP-001, BR-002)
    CONTEXT = "context"         # Контекстное слово (проект, система)
    EMOTION = "emotion"         # Эмоциональное слово (отлично, плохо)
    CONNECTOR = "connector"     # Соединительное слово (и, или, но)

class WordImportance(Enum):
    """Важность слова в контексте"""
    CRITICAL = "critical"       # Критически важное
    HIGH = "high"              # Высокое
    MEDIUM = "medium"          # Среднее
    LOW = "low"                # Низкое
    IGNORE = "ignore"          # Игнорировать

@dataclass
class WordAnalysis:
    """Анализ отдельного слова"""
    word: str
    original_word: str
    position: int
    word_type: WordType
    importance: WordImportance
    confidence: float
    semantic_meaning: str
    synonyms: List[str]
    related_concepts: List[str]
    context_clues: List[str]
    potential_intent: Optional[str] = None

@dataclass
class QueryAnalysis:
    """Анализ всего запроса"""
    original_query: str
    words: List[WordAnalysis]
    overall_intent: str
    confidence: float
    complexity_score: float
    domain: str
    urgency: str
    suggested_actions: List[str]
    missing_context: List[str]
    ambiguous_words: List[str]

class WordLevelAnalyzer:
    """Анализатор на уровне отдельных слов"""
    
    def __init__(self):
        # Загружаем модель spaCy для русского языка (если доступна)
        if SPACY_AVAILABLE:
            try:
                self.nlp = spacy.load("ru_core_news_sm")
                print("[WORD_ANALYZER] Модель spaCy загружена")
            except OSError:
                print("[WORD_ANALYZER] Модель spaCy не найдена, используем базовый анализ")
                self.nlp = None
        else:
            print("[WORD_ANALYZER] spaCy недоступен, используем базовый анализ")
            self.nlp = None
        
        # Словари для анализа
        self.word_patterns = {
            WordType.ACTION: {
                # Анализ и оценка
                "анализировать", "анализ", "анализируй", "проанализировать", "проанализируй",
                "оценить", "оценка", "оцени", "оценивай", "оценивание",
                "проверить", "проверка", "проверь", "проверяй",
                "изучить", "изучение", "изучи", "изучай",
                "исследовать", "исследование", "исследуй", "исследуй",
                "рассмотреть", "рассмотрение", "рассмотри", "рассматривай",
                "разобрать", "разбор", "разбери", "разбирай",
                "разложить", "разложение", "разложи", "разлагай",
                
                # Объяснение и описание
                "объяснить", "объяснение", "объясни", "объясняй",
                "рассказать", "рассказ", "расскажи", "рассказывай",
                "описать", "описание", "опиши", "описывай",
                "показать", "показ", "покажи", "показывай",
                "продемонстрировать", "демонстрация", "продемонстрируй", "демонстрируй",
                "раскрыть", "раскрытие", "раскрой", "раскрывай",
                "пояснить", "пояснение", "поясни", "поясняй",
                "разъяснить", "разъяснение", "разъясни", "разъясняй",
                "истолковать", "толкование", "истолкуй", "истолковывай",
                "интерпретировать", "интерпретация", "интерпретируй", "интерпретируй",
                
                # Сравнение
                "сравнить", "сравнение", "сравни", "сравнивай",
                "сопоставить", "сопоставление", "сопоставь", "сопоставляй",
                "противопоставить", "противопоставление", "противопоставь", "противопоставляй",
                "соотнести", "соотношение", "соотнеси", "соотноси",
                
                # Резюме
                "резюмировать", "резюмирование", "резюмируй", "резюмируй",
                "обобщить", "обобщение", "обобщи", "обобщай",
                "синтезировать", "синтез", "синтезируй", "синтезируй",
                "консолидировать", "консолидация", "консолидируй", "консолидируй",
                
                # Поиск и выявление
                "найти", "поиск", "найди", "ищи",
                "выявить", "выявление", "выяви", "выявляй",
                "определить", "определение", "определи", "определяй",
                "обнаружить", "обнаружение", "обнаружь", "обнаруживай",
                
                # Управление
                "управлять", "управление", "управляй", "управляй",
                "контролировать", "контроль", "контролируй", "контролируй",
                "администрировать", "администрирование", "администрируй", "администрируй",
                "вести", "ведение", "веди", "веди",
                "обрабатывать", "обработка", "обрабатывай", "обрабатывай",
                "реализовать", "реализация", "реализуй", "реализуй",
                "внедрить", "внедрение", "внедряй", "внедряй",
                "разработать", "разработка", "разрабатывай", "разрабатывай"
            },
            
            WordType.OBJECT: {
                # Основные объекты
                "требование", "требования", "требовательный", "требовательная", "требовательные",
                "requirement", "requirements", "requisite", "requisites",
                "документ", "документы", "document", "documents", "doc", "docs",
                "проект", "проекты", "project", "projects",
                "система", "системы", "system", "systems",
                "модуль", "модули", "module", "modules",
                "компонент", "компоненты", "component", "components",
                "функция", "функции", "function", "functions",
                "возможность", "возможности", "capability", "capabilities",
                "функционал", "функционалы", "functionality", "functionalities",
                "интерфейс", "интерфейсы", "interface", "interfaces",
                "процесс", "процессы", "process", "processes",
                "процедура", "процедуры", "procedure", "procedures",
                "алгоритм", "алгоритмы", "algorithm", "algorithms",
                
                # Синонимы требований
                "спецификация", "спецификации", "specification", "specifications", "spec", "specs",
                "условие", "условия", "condition", "conditions",
                "критерий", "критерии", "criterion", "criteria",
                "стандарт", "стандарты", "standard", "standards",
                "норма", "нормы", "norm", "norms",
                "правило", "правила", "rule", "rules",
                "директива", "директивы", "directive", "directives",
                
                # Дополнительные объекты
                "задача", "задачи", "task", "tasks",
                "цель", "цели", "goal", "goals", "objective", "objectives",
                "результат", "результаты", "result", "results", "outcome", "outcomes",
                "продукт", "продукты", "product", "products",
                "решение", "решения", "solution", "solutions",
                "подход", "подходы", "approach", "approaches",
                "метод", "методы", "method", "methods", "methodology", "methodologies",
                "технология", "технологии", "technology", "technologies",
                "инструмент", "инструменты", "tool", "tools",
                "платформа", "платформы", "platform", "platforms",
                "архитектура", "архитектуры", "architecture", "architectures",
                "дизайн", "дизайны", "design", "designs",
                "модель", "модели", "model", "models",
                "схема", "схемы", "schema", "schemas", "scheme", "schemes",
                "структура", "структуры", "structure", "structures",
                "формат", "форматы", "format", "formats",
                "шаблон", "шаблоны", "template", "templates",
                "пример", "примеры", "example", "examples", "instance", "instances",
                "случай", "случаи", "case", "cases",
                "сценарий", "сценарии", "scenario", "scenarios",
                "вариант", "варианты", "variant", "variants", "option", "options",
                "альтернатива", "альтернативы", "alternative", "alternatives",
                "выбор", "выборы", "choice", "choices", "selection", "selections"
            },
            
            WordType.QUALIFIER: {
                # Детализация
                "детально", "детальный", "детальная", "детальные", "детальнее",
                "подробно", "подробный", "подробная", "подробные", "подробнее",
                "глубоко", "глубокий", "глубокая", "глубокие", "глубже",
                "расширенно", "расширенный", "расширенная", "расширенные", "расширенно",
                "полно", "полный", "полная", "полные", "полнее",
                "всесторонне", "всесторонний", "всесторонняя", "всесторонние", "всесторонне",
                "комплексно", "комплексный", "комплексная", "комплексные", "комплексно",
                "тщательно", "тщательный", "тщательная", "тщательные", "тщательно",
                "углубленно", "углубленный", "углубленная", "углубленные", "углубленно",
                "исчерпывающе", "исчерпывающий", "исчерпывающая", "исчерпывающие", "исчерпывающе",
                "досконально", "доскональный", "доскональная", "доскональные", "досконально",
                
                # Краткость
                "кратко", "краткий", "краткая", "краткие", "краткое",
                "сжато", "сжатый", "сжатая", "сжатые", "сжатое",
                "лаконично", "лаконичный", "лаконичная", "лаконичные", "лаконичное",
                "сжато", "сжатый", "сжатая", "сжатые", "сжатое",
                
                # Степени
                "более", "менее", "очень", "крайне", "довольно", "достаточно",
                "чрезвычайно", "исключительно", "особенно", "главным образом",
                "преимущественно", "в основном", "в первую очередь", "в первую очередь"
            },
            
            WordType.QUESTION_WORD: {
                "что", "как", "где", "когда", "кто", "зачем", "почему", "какой", "какая", "какие",
                "что такое", "что означает", "что представляет", "что включает", "что предполагает",
                "что нужно знать", "что важно", "что необходимо", "что требуется",
                "как работает", "как функционирует", "как действует", "как происходит", "как реализуется",
                "где находится", "где располагается", "где размещается", "где используется",
                "когда происходит", "когда выполняется", "когда реализуется", "когда внедряется",
                "кто отвечает", "кто ответственен", "кто выполняет", "кто реализует",
                "зачем нужно", "зачем требуется", "зачем необходимо", "зачем используется",
                "почему выбрано", "почему используется", "почему применяется", "почему реализовано"
            },
            
            WordType.CONTEXT: {
                "проект", "проекты", "project", "projects",
                "документ", "документы", "document", "documents", "doc", "docs",
                "система", "системы", "system", "systems",
                "бизнес", "business", "бизнес-требование", "business requirement",
                "функциональное", "functional", "функциональное требование", "functional requirement",
                "техническое", "technical", "техническое требование", "technical requirement",
                "системное", "system", "системное требование", "system requirement",
                "пользователь", "пользователи", "user", "users",
                "клиент", "клиенты", "client", "clients",
                "заказчик", "заказчики", "customer", "customers",
                "разработчик", "разработчики", "developer", "developers",
                "аналитик", "аналитики", "analyst", "analysts",
                "менеджер", "менеджеры", "manager", "managers",
                "администратор", "администраторы", "administrator", "administrators"
            },
            
            WordType.EMOTION: {
                "отлично", "прекрасно", "замечательно", "великолепно", "потрясающе",
                "ужасно", "плохо", "ужасно", "кошмарно", "ужасно",
                "хорошо", "нормально", "приемлемо", "удовлетворительно",
                "great", "awesome", "terrible", "bad", "good", "excellent",
                "проблема", "проблемы", "проблемный", "проблемная", "проблемные",
                "ошибка", "ошибки", "ошибочный", "ошибочная", "ошибочные",
                "недостаток", "недостатки", "недостаточный", "недостаточная", "недостаточные",
                "риск", "риски", "рискованный", "рискованная", "рискованные",
                "угроза", "угрозы", "угрожающий", "угрожающая", "угрожающие",
                "возможность", "возможности", "возможный", "возможная", "возможные"
            },
            
            WordType.CONNECTOR: {
                "и", "или", "но", "а", "однако", "тем не менее", "в то же время",
                "также", "кроме того", "более того", "кроме того", "плюс",
                "и", "or", "but", "however", "nevertheless", "at the same time",
                "also", "moreover", "furthermore", "in addition", "plus",
                "поэтому", "следовательно", "таким образом", "в результате",
                "therefore", "consequently", "thus", "as a result",
                "если", "когда", "пока", "до тех пор пока", "в случае если",
                "if", "when", "while", "until", "in case"
            }
        }
        
        # Паттерны для идентификаторов
        self.identifier_patterns = [
            r'[A-Z]{2,3}-\d{3}',  # AP-001, BR-002, etc.
            r'[a-z]{2,3}-\d{3}',  # ap-001, br-002, etc.
            r'requirement[-\s]*\d+',  # requirement-123, requirement 123
            r'треб[-\s]*\d+',  # треб-123, треб 123
            r'требование[-\s]*\d+',  # требование-123, требование 123
            r'req[-\s]*\d+',  # req-123, req 123
        ]
        
        # Словари синонимов
        self.synonym_groups = {
            "анализ": ["анализировать", "анализ", "анализируй", "проанализировать", "проанализируй", "анализирование"],
            "объяснение": ["объяснить", "объяснение", "объясни", "объясняй", "объяснение", "разъяснить", "разъяснение"],
            "требование": ["требование", "требования", "requirement", "requirements", "спецификация", "specification"],
            "детально": ["детально", "детальный", "детальная", "детальные", "детальнее", "подробно", "подробный"],
            "проект": ["проект", "проекты", "project", "projects", "документ", "document", "система", "system"]
        }
        
        # Контекстные подсказки
        self.context_clues = {
            "анализ": ["оценка", "проверка", "изучение", "исследование", "рассмотрение"],
            "объяснение": ["рассказ", "описание", "демонстрация", "раскрытие", "пояснение"],
            "требование": ["спецификация", "условие", "критерий", "стандарт", "норма"],
            "детально": ["подробно", "глубоко", "расширенно", "полно", "всесторонне"],
            "проект": ["документ", "система", "задача", "цель", "решение"]
        }
    
    def analyze_word(self, word: str, position: int, context: List[str] = None) -> WordAnalysis:
        """Анализирует отдельное слово"""
        word_lower = word.lower().strip()
        original_word = word
        
        # Определяем тип слова
        word_type = self._determine_word_type(word_lower)
        
        # Определяем важность
        importance = self._determine_importance(word_lower, word_type, position, context)
        
        # Вычисляем уверенность
        confidence = self._calculate_confidence(word_lower, word_type)
        
        # Определяем семантическое значение
        semantic_meaning = self._get_semantic_meaning(word_lower, word_type)
        
        # Находим синонимы
        synonyms = self._find_synonyms(word_lower)
        
        # Находим связанные концепты
        related_concepts = self._find_related_concepts(word_lower, word_type)
        
        # Находим контекстные подсказки
        context_clues = self._find_context_clues(word_lower, word_type)
        
        # Определяем потенциальное намерение
        potential_intent = self._determine_potential_intent(word_lower, word_type, context)
        
        return WordAnalysis(
            word=word_lower,
            original_word=original_word,
            position=position,
            word_type=word_type,
            importance=importance,
            confidence=confidence,
            semantic_meaning=semantic_meaning,
            synonyms=synonyms,
            related_concepts=related_concepts,
            context_clues=context_clues,
            potential_intent=potential_intent
        )
    
    def analyze_query(self, query: str) -> QueryAnalysis:
        """Анализирует весь запрос на уровне отдельных слов"""
        # Очищаем запрос
        cleaned_query = self._clean_query(query)
        
        # Разбиваем на слова
        words = self._tokenize_query(cleaned_query)
        
        # Анализируем каждое слово
        word_analyses = []
        for i, word in enumerate(words):
            word_analysis = self.analyze_word(word, i, words)
            word_analyses.append(word_analysis)
        
        # Определяем общее намерение
        overall_intent = self._determine_overall_intent(word_analyses)
        
        # Вычисляем общую уверенность
        overall_confidence = self._calculate_overall_confidence(word_analyses)
        
        # Вычисляем сложность
        complexity_score = self._calculate_complexity(word_analyses)
        
        # Определяем домен
        domain = self._determine_domain(word_analyses)
        
        # Определяем срочность
        urgency = self._determine_urgency(word_analyses)
        
        # Генерируем предложения по действиям
        suggested_actions = self._generate_suggested_actions(word_analyses, overall_intent)
        
        # Определяем недостающий контекст
        missing_context = self._identify_missing_context(word_analyses, overall_intent)
        
        # Определяем неоднозначные слова
        ambiguous_words = self._identify_ambiguous_words(word_analyses)
        
        return QueryAnalysis(
            original_query=query,
            words=word_analyses,
            overall_intent=overall_intent,
            confidence=overall_confidence,
            complexity_score=complexity_score,
            domain=domain,
            urgency=urgency,
            suggested_actions=suggested_actions,
            missing_context=missing_context,
            ambiguous_words=ambiguous_words
        )
    
    def _determine_word_type(self, word: str) -> WordType:
        """Определяет тип слова"""
        # Проверяем на идентификатор
        for pattern in self.identifier_patterns:
            if re.search(pattern, word):
                return WordType.IDENTIFIER
        
        # Проверяем по словарям
        for word_type, words in self.word_patterns.items():
            if word in words:
                return word_type
        
        # Проверяем части слов
        for word_type, words in self.word_patterns.items():
            for dict_word in words:
                if word in dict_word or dict_word in word:
                    return word_type
        
        # По умолчанию - объект
        return WordType.OBJECT
    
    def _determine_importance(self, word: str, word_type: WordType, position: int, context: List[str] = None) -> WordImportance:
        """Определяет важность слова"""
        # Критически важные слова
        if word_type == WordType.ACTION:
            return WordImportance.CRITICAL
        
        if word_type == WordType.IDENTIFIER:
            return WordImportance.CRITICAL
        
        if word_type == WordType.QUESTION_WORD:
            return WordImportance.HIGH
        
        # Высокая важность для ключевых объектов
        if word_type == WordType.OBJECT and word in ["требование", "требования", "requirement", "requirements"]:
            return WordImportance.HIGH
        
        # Средняя важность для квалификаторов
        if word_type == WordType.QUALIFIER:
            return WordImportance.MEDIUM
        
        # Низкая важность для соединительных слов
        if word_type == WordType.CONNECTOR:
            return WordImportance.LOW
        
        # Игнорировать эмоциональные слова в контексте анализа
        if word_type == WordType.EMOTION:
            return WordImportance.IGNORE
        
        return WordImportance.MEDIUM
    
    def _calculate_confidence(self, word: str, word_type: WordType) -> float:
        """Вычисляет уверенность в анализе слова"""
        base_confidence = 0.5
        
        # Повышаем уверенность для точных совпадений
        if word_type in self.word_patterns and word in self.word_patterns[word_type]:
            base_confidence += 0.3
        
        # Повышаем уверенность для идентификаторов
        if word_type == WordType.IDENTIFIER:
            base_confidence += 0.2
        
        # Понижаем уверенность для неоднозначных слов
        if len(word) < 3:
            base_confidence -= 0.2
        
        return min(1.0, max(0.0, base_confidence))
    
    def _get_semantic_meaning(self, word: str, word_type: WordType) -> str:
        """Определяет семантическое значение слова"""
        meanings = {
            WordType.ACTION: "действие или команда",
            WordType.OBJECT: "объект или сущность",
            WordType.QUALIFIER: "квалификатор или модификатор",
            WordType.QUESTION_WORD: "вопросительное слово",
            WordType.IDENTIFIER: "идентификатор или ссылка",
            WordType.CONTEXT: "контекстная информация",
            WordType.EMOTION: "эмоциональная оценка",
            WordType.CONNECTOR: "соединительное слово"
        }
        
        return meanings.get(word_type, "неопределенное значение")
    
    def _find_synonyms(self, word: str) -> List[str]:
        """Находит синонимы слова"""
        synonyms = []
        
        for group_name, group_words in self.synonym_groups.items():
            if word in group_words:
                synonyms.extend([w for w in group_words if w != word])
        
        return synonyms[:5]  # Ограничиваем количество
    
    def _find_related_concepts(self, word: str, word_type: WordType) -> List[str]:
        """Находит связанные концепты"""
        related = []
        
        if word_type == WordType.ACTION:
            if "анализ" in word:
                related.extend(["оценка", "проверка", "изучение", "исследование"])
            elif "объясн" in word:
                related.extend(["рассказ", "описание", "демонстрация", "раскрытие"])
        
        elif word_type == WordType.OBJECT:
            if "требование" in word:
                related.extend(["спецификация", "условие", "критерий", "стандарт"])
            elif "проект" in word:
                related.extend(["документ", "система", "задача", "цель"])
        
        return related[:5]  # Ограничиваем количество
    
    def _find_context_clues(self, word: str, word_type: WordType) -> List[str]:
        """Находит контекстные подсказки"""
        clues = []
        
        for concept, clue_words in self.context_clues.items():
            if concept in word:
                clues.extend(clue_words)
        
        return clues[:3]  # Ограничиваем количество
    
    def _determine_potential_intent(self, word: str, word_type: WordType, context: List[str] = None) -> Optional[str]:
        """Определяет потенциальное намерение слова"""
        if word_type == WordType.ACTION:
            if "анализ" in word:
                return "analyze"
            elif "объясн" in word:
                return "explain"
            elif "сравн" in word:
                return "compare"
            elif "резюм" in word:
                return "summarize"
        
        elif word_type == WordType.QUESTION_WORD:
            if word in ["что", "что такое"]:
                return "what"
            elif word in ["как", "как работает"]:
                return "how"
            elif word in ["где", "где находится"]:
                return "where"
            elif word in ["когда", "когда происходит"]:
                return "when"
            elif word in ["кто", "кто отвечает"]:
                return "who"
            elif word in ["зачем", "зачем нужно"]:
                return "why"
        
        elif word_type == WordType.IDENTIFIER:
            return "specific_requirement"
        
        return None
    
    def _clean_query(self, query: str) -> str:
        """Очищает запрос"""
        # Удаляем лишние пробелы
        cleaned = re.sub(r'\s+', ' ', query.strip())
        
        # Удаляем знаки препинания в конце
        cleaned = re.sub(r'[.!?]+$', '', cleaned)
        
        return cleaned
    
    def _tokenize_query(self, query: str) -> List[str]:
        """Разбивает запрос на токены"""
        if self.nlp:
            # Используем spaCy для токенизации
            doc = self.nlp(query)
            return [token.text.lower() for token in doc if not token.is_space and not token.is_punct]
        else:
            # Простая токенизация
            return re.findall(r'\b\w+\b', query.lower())
    
    def _determine_overall_intent(self, word_analyses: List[WordAnalysis]) -> str:
        """Определяет общее намерение запроса"""
        # Собираем намерения из слов
        intents = []
        for analysis in word_analyses:
            if analysis.potential_intent:
                intents.append(analysis.potential_intent)
        
        # Подсчитываем частоту намерений
        intent_counts = Counter(intents)
        
        # Возвращаем наиболее частое намерение
        if intent_counts:
            return intent_counts.most_common(1)[0][0]
        
        # Анализируем типы слов
        action_words = [w for w in word_analyses if w.word_type == WordType.ACTION]
        question_words = [w for w in word_analyses if w.word_type == WordType.QUESTION_WORD]
        identifier_words = [w for w in word_analyses if w.word_type == WordType.IDENTIFIER]
        
        if identifier_words:
            return "specific_requirement"
        elif action_words:
            return "analysis"
        elif question_words:
            return "question_answer"
        else:
            return "general_inquiry"
    
    def _calculate_overall_confidence(self, word_analyses: List[WordAnalysis]) -> float:
        """Вычисляет общую уверенность"""
        if not word_analyses:
            return 0.0
        
        # Берем только важные слова
        important_words = [w for w in word_analyses if w.importance != WordImportance.IGNORE]
        
        if not important_words:
            return 0.0
        
        # Вычисляем средневзвешенную уверенность
        total_confidence = sum(w.confidence for w in important_words)
        return total_confidence / len(important_words)
    
    def _calculate_complexity(self, word_analyses: List[WordAnalysis]) -> float:
        """Вычисляет сложность запроса"""
        complexity_factors = []
        
        # Количество слов
        word_count = len(word_analyses)
        complexity_factors.append(min(word_count / 10, 1.0))
        
        # Разнообразие типов слов
        word_types = set(w.word_type for w in word_analyses)
        complexity_factors.append(len(word_types) / len(WordType))
        
        # Наличие квалификаторов
        qualifiers = [w for w in word_analyses if w.word_type == WordType.QUALIFIER]
        complexity_factors.append(min(len(qualifiers) / 3, 1.0))
        
        # Наличие неоднозначных слов
        ambiguous = [w for w in word_analyses if w.confidence < 0.6]
        complexity_factors.append(min(len(ambiguous) / 2, 1.0))
        
        return sum(complexity_factors) / len(complexity_factors)
    
    def _determine_domain(self, word_analyses: List[WordAnalysis]) -> str:
        """Определяет домен запроса"""
        # Ищем ключевые слова домена
        domain_keywords = {
            "technical": ["техническое", "технический", "technical", "архитектура", "architecture"],
            "business": ["бизнес", "business", "функциональное", "functional", "пользователь", "user"],
            "system": ["система", "system", "модуль", "module", "компонент", "component"],
            "risk": ["риск", "risk", "угроза", "threat", "проблема", "problem", "ошибка", "error"]
        }
        
        for domain, keywords in domain_keywords.items():
            for analysis in word_analyses:
                if any(keyword in analysis.word for keyword in keywords):
                    return domain
        
        return "general"
    
    def _determine_urgency(self, word_analyses: List[WordAnalysis]) -> str:
        """Определяет срочность запроса"""
        urgent_keywords = ["срочно", "urgent", "быстро", "quickly", "немедленно", "immediately"]
        
        for analysis in word_analyses:
            if any(keyword in analysis.word for keyword in urgent_keywords):
                return "high"
        
        return "normal"
    
    def _generate_suggested_actions(self, word_analyses: List[WordAnalysis], overall_intent: str) -> List[str]:
        """Генерирует предложения по действиям"""
        suggestions = []
        
        # Базовые предложения на основе намерения
        intent_suggestions = {
            "analyze": ["Проанализируй требования", "Оцени качество требований", "Найди проблемы в требованиях"],
            "explain": ["Объясни требование", "Расскажи о проекте", "Опиши систему"],
            "compare": ["Сравни требования", "Найди различия", "Выяви сходства"],
            "summarize": ["Создай резюме", "Подведи итоги", "Выдели ключевые моменты"],
            "specific_requirement": ["Объясни конкретное требование", "Детально опиши требование", "Найди связанные требования"],
            "question_answer": ["Ответь на вопрос", "Предоставь информацию", "Дай разъяснение"],
            "general_inquiry": ["Проанализируй документ", "Изучи требования", "Оцени проект"]
        }
        
        suggestions.extend(intent_suggestions.get(overall_intent, []))
        
        # Дополнительные предложения на основе слов
        for analysis in word_analyses:
            if analysis.word_type == WordType.QUALIFIER:
                if "детально" in analysis.word or "подробно" in analysis.word:
                    suggestions.append("Детально раскрой тему")
                elif "кратко" in analysis.word:
                    suggestions.append("Создай краткое резюме")
        
        return suggestions[:5]  # Ограничиваем количество
    
    def _identify_missing_context(self, word_analyses: List[WordAnalysis], overall_intent: str) -> List[str]:
        """Определяет недостающий контекст"""
        missing = []
        
        # Проверяем наличие объекта
        objects = [w for w in word_analyses if w.word_type == WordType.OBJECT]
        if not objects:
            missing.append("Не указан объект анализа (требование, документ, проект)")
        
        # Проверяем наличие действия
        actions = [w for w in word_analyses if w.word_type == WordType.ACTION]
        if not actions:
            missing.append("Не указано действие (анализировать, объяснить, сравнить)")
        
        # Проверяем наличие идентификатора для конкретных требований
        if overall_intent == "specific_requirement":
            identifiers = [w for w in word_analyses if w.word_type == WordType.IDENTIFIER]
            if not identifiers:
                missing.append("Не указан ID требования (например, AP-001)")
        
        return missing
    
    def _identify_ambiguous_words(self, word_analyses: List[WordAnalysis]) -> List[str]:
        """Определяет неоднозначные слова"""
        ambiguous = []
        
        for analysis in word_analyses:
            if analysis.confidence < 0.6:
                ambiguous.append(analysis.word)
        
        return ambiguous

# Глобальный экземпляр анализатора
word_level_analyzer = WordLevelAnalyzer()
