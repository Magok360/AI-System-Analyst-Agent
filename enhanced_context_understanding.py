"""
Улучшенная система понимания контекста
Интегрируется с анализом на уровне слов для более точного понимания запросов
"""

import json
import re
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from datetime import datetime
from word_level_analyzer import word_level_analyzer, WordAnalysis, QueryAnalysis, WordType, WordImportance

class ContextType(Enum):
    """Типы контекста"""
    EXPLICIT = "explicit"           # Явно выраженный контекст
    IMPLICIT = "implicit"          # Подразумеваемый контекст
    HISTORICAL = "historical"      # Исторический контекст
    SEMANTIC = "semantic"          # Семантический контекст
    PRAGMATIC = "pragmatic"        # Прагматический контекст

class ContextStrength(Enum):
    """Сила контекста"""
    STRONG = "strong"              # Сильный контекст
    MODERATE = "moderate"           # Умеренный контекст
    WEAK = "weak"                  # Слабый контекст
    AMBIGUOUS = "ambiguous"        # Неоднозначный контекст

@dataclass
class ContextElement:
    """Элемент контекста"""
    type: ContextType
    strength: ContextStrength
    content: str
    confidence: float
    source: str
    relevance_score: float
    semantic_links: List[str]
    temporal_markers: List[str]

@dataclass
class EnhancedContext:
    """Улучшенный контекст запроса"""
    query_analysis: QueryAnalysis
    context_elements: List[ContextElement]
    overall_context_strength: ContextStrength
    domain_context: str
    temporal_context: str
    user_intent: str
    suggested_interpretations: List[str]
    confidence_score: float
    missing_context: List[str]
    ambiguous_elements: List[str]
    context_evolution: List[Dict[str, Any]]

class EnhancedContextUnderstanding:
    """Улучшенная система понимания контекста"""
    
    def __init__(self):
        self.word_analyzer = word_level_analyzer
        self.context_history = []
        self.user_preferences = {}
        self.domain_knowledge = {}
        
        # Контекстные паттерны
        self.context_patterns = {
            "project_reference": [
                r"проект\s+([а-яё\w\s]+)",
                r"project\s+([a-z\w\s]+)",
                r"документ\s+([а-яё\w\s]+)",
                r"document\s+([a-z\w\s]+)"
            ],
            "requirement_reference": [
                r"требование\s+([A-Z]{2,3}-\d{3})",
                r"requirement\s+([A-Z]{2,3}-\d{3})",
                r"([A-Z]{2,3}-\d{3})",
                r"треб-(\d+)",
                r"req-(\d+)"
            ],
            "time_reference": [
                r"сейчас", r"теперь", r"в данный момент",
                r"раньше", r"ранее", r"в прошлом",
                r"позже", r"потом", r"в будущем",
                r"сегодня", r"вчера", r"завтра",
                r"на этой неделе", r"на прошлой неделе",
                r"в этом месяце", r"в прошлом месяце"
            ],
            "urgency_markers": [
                r"срочно", r"urgent", r"быстро", r"quickly",
                r"немедленно", r"immediately", r"asap",
                r"приоритет", r"priority", r"важно", r"important"
            ],
            "detail_level": [
                r"детально", r"подробно", r"глубоко", r"расширенно",
                r"кратко", r"сжато", r"лаконично",
                r"поверхностно", r"обзорно", r"в общих чертах"
            ],
            "comparison_markers": [
                r"сравни", r"сравнить", r"сопоставь", r"противопоставь",
                r"разница", r"различия", r"отличие", r"отличия",
                r"сходство", r"сходства", r"похожесть", r"похожести"
            ]
        }
        
        # Семантические связи
        self.semantic_networks = {
            "analysis": {
                "related_actions": ["оценить", "проверить", "изучить", "исследовать", "рассмотреть"],
                "related_objects": ["требование", "документ", "проект", "система"],
                "related_qualifiers": ["детально", "подробно", "глубоко", "всесторонне"],
                "expected_outputs": ["анализ", "оценка", "отчет", "резюме", "рекомендации"]
            },
            "explanation": {
                "related_actions": ["рассказать", "описать", "показать", "демонстрировать", "раскрыть"],
                "related_objects": ["требование", "функция", "процесс", "система"],
                "related_qualifiers": ["понятно", "ясно", "доступно", "просто"],
                "expected_outputs": ["объяснение", "описание", "инструкция", "руководство"]
            },
            "comparison": {
                "related_actions": ["сравнить", "сопоставить", "противопоставить", "соотнести"],
                "related_objects": ["требование", "вариант", "подход", "решение"],
                "related_qualifiers": ["детально", "подробно", "тщательно"],
                "expected_outputs": ["сравнение", "сопоставление", "анализ различий", "рекомендации"]
            }
        }
        
        # Доменные знания
        self.domain_knowledge = {
            "autoparts": {
                "key_concepts": ["автозапчасти", "автомобиль", "склад", "поставщик", "клиент"],
                "typical_requirements": ["каталог", "управление", "совместимость", "лояльность"],
                "business_processes": ["заказ", "доставка", "оплата", "возврат", "гарантия"]
            },
            "gym": {
                "key_concepts": ["тренажерный зал", "тренировка", "тренер", "абонемент", "расписание"],
                "typical_requirements": ["бронирование", "платежи", "программа", "мониторинг"],
                "business_processes": ["регистрация", "оплата", "тренировка", "отчетность"]
            },
            "barbershop": {
                "key_concepts": ["парикмахерская", "стрижка", "мастер", "клиент", "услуга"],
                "typical_requirements": ["запись", "расписание", "платежи", "клиентская база"],
                "business_processes": ["запись", "услуга", "оплата", "обратная связь"]
            }
        }
    
    def understand_context(self, query: str, previous_context: Dict[str, Any] = None) -> EnhancedContext:
        """Основная функция понимания контекста"""
        # Анализируем запрос на уровне слов
        query_analysis = self.word_analyzer.analyze_query(query)
        
        # Извлекаем контекстные элементы
        context_elements = self._extract_context_elements(query, query_analysis)
        
        # Определяем общую силу контекста
        overall_strength = self._determine_overall_context_strength(context_elements)
        
        # Определяем доменный контекст
        domain_context = self._determine_domain_context(query_analysis, context_elements)
        
        # Определяем временной контекст
        temporal_context = self._determine_temporal_context(query_analysis, context_elements)
        
        # Определяем намерение пользователя
        user_intent = self._determine_user_intent(query_analysis, context_elements, previous_context)
        
        # Генерируем предложения по интерпретации
        suggested_interpretations = self._generate_interpretations(query_analysis, context_elements)
        
        # Вычисляем общую уверенность
        confidence_score = self._calculate_context_confidence(query_analysis, context_elements)
        
        # Определяем недостающий контекст
        missing_context = self._identify_missing_context(query_analysis, context_elements)
        
        # Определяем неоднозначные элементы
        ambiguous_elements = self._identify_ambiguous_elements(query_analysis, context_elements)
        
        # Отслеживаем эволюцию контекста
        context_evolution = self._track_context_evolution(query_analysis, context_elements)
        
        # Создаем улучшенный контекст
        enhanced_context = EnhancedContext(
            query_analysis=query_analysis,
            context_elements=context_elements,
            overall_context_strength=overall_strength,
            domain_context=domain_context,
            temporal_context=temporal_context,
            user_intent=user_intent,
            suggested_interpretations=suggested_interpretations,
            confidence_score=confidence_score,
            missing_context=missing_context,
            ambiguous_elements=ambiguous_elements,
            context_evolution=context_evolution
        )
        
        # Сохраняем в историю
        self._save_to_history(enhanced_context)
        
        return enhanced_context
    
    def _extract_context_elements(self, query: str, query_analysis: QueryAnalysis) -> List[ContextElement]:
        """Извлекает контекстные элементы из запроса"""
        elements = []
        
        # Явные контекстные элементы
        explicit_elements = self._extract_explicit_context(query, query_analysis)
        elements.extend(explicit_elements)
        
        # Подразумеваемые контекстные элементы
        implicit_elements = self._extract_implicit_context(query_analysis)
        elements.extend(implicit_elements)
        
        # Семантические контекстные элементы
        semantic_elements = self._extract_semantic_context(query_analysis)
        elements.extend(semantic_elements)
        
        # Прагматические контекстные элементы
        pragmatic_elements = self._extract_pragmatic_context(query_analysis)
        elements.extend(pragmatic_elements)
        
        return elements
    
    def _extract_explicit_context(self, query: str, query_analysis: QueryAnalysis) -> List[ContextElement]:
        """Извлекает явные контекстные элементы"""
        elements = []
        
        # Поиск ссылок на проекты
        for pattern in self.context_patterns["project_reference"]:
            matches = re.finditer(pattern, query, re.IGNORECASE)
            for match in matches:
                elements.append(ContextElement(
                    type=ContextType.EXPLICIT,
                    strength=ContextStrength.STRONG,
                    content=match.group(1).strip(),
                    confidence=0.9,
                    source="explicit_reference",
                    relevance_score=0.8,
                    semantic_links=["project", "document"],
                    temporal_markers=[]
                ))
        
        # Поиск ссылок на требования
        for pattern in self.context_patterns["requirement_reference"]:
            matches = re.finditer(pattern, query, re.IGNORECASE)
            for match in matches:
                elements.append(ContextElement(
                    type=ContextType.EXPLICIT,
                    strength=ContextStrength.STRONG,
                    content=match.group(1).strip(),
                    confidence=0.95,
                    source="requirement_id",
                    relevance_score=0.9,
                    semantic_links=["requirement", "specification"],
                    temporal_markers=[]
                ))
        
        # Поиск временных маркеров
        for pattern in self.context_patterns["time_reference"]:
            if re.search(pattern, query, re.IGNORECASE):
                elements.append(ContextElement(
                    type=ContextType.EXPLICIT,
                    strength=ContextStrength.MODERATE,
                    content=pattern,
                    confidence=0.8,
                    source="temporal_marker",
                    relevance_score=0.6,
                    semantic_links=["time", "temporal"],
                    temporal_markers=[pattern]
                ))
        
        return elements
    
    def _extract_implicit_context(self, query_analysis: QueryAnalysis) -> List[ContextElement]:
        """Извлекает подразумеваемые контекстные элементы"""
        elements = []
        
        # Анализируем важные слова
        for word_analysis in query_analysis.words:
            if word_analysis.importance in [WordImportance.CRITICAL, WordImportance.HIGH]:
                # Определяем подразумеваемый контекст
                implicit_context = self._infer_implicit_context(word_analysis)
                if implicit_context:
                    elements.append(ContextElement(
                        type=ContextType.IMPLICIT,
                        strength=ContextStrength.MODERATE,
                        content=implicit_context,
                        confidence=word_analysis.confidence,
                        source="word_analysis",
                        relevance_score=0.7,
                        semantic_links=word_analysis.related_concepts,
                        temporal_markers=[]
                    ))
        
        return elements
    
    def _extract_semantic_context(self, query_analysis: QueryAnalysis) -> List[ContextElement]:
        """Извлекает семантические контекстные элементы"""
        elements = []
        
        # Определяем семантическую сеть на основе намерения
        intent = query_analysis.overall_intent
        if intent in self.semantic_networks:
            network = self.semantic_networks[intent]
            
            # Создаем семантический контекст
            semantic_context = {
                "intent": intent,
                "related_actions": network["related_actions"],
                "related_objects": network["related_objects"],
                "related_qualifiers": network["related_qualifiers"],
                "expected_outputs": network["expected_outputs"]
            }
            
            elements.append(ContextElement(
                type=ContextType.SEMANTIC,
                strength=ContextStrength.STRONG,
                content=json.dumps(semantic_context, ensure_ascii=False),
                confidence=0.8,
                source="semantic_network",
                relevance_score=0.8,
                semantic_links=network["related_actions"] + network["related_objects"],
                temporal_markers=[]
            ))
        
        return elements
    
    def _extract_pragmatic_context(self, query_analysis: QueryAnalysis) -> List[ContextElement]:
        """Извлекает прагматические контекстные элементы"""
        elements = []
        
        # Анализируем срочность
        if query_analysis.urgency == "high":
            elements.append(ContextElement(
                type=ContextType.PRAGMATIC,
                strength=ContextStrength.STRONG,
                content="urgent_request",
                confidence=0.9,
                source="urgency_analysis",
                relevance_score=0.9,
                semantic_links=["urgency", "priority"],
                temporal_markers=["immediate"]
            ))
        
        # Анализируем сложность
        if query_analysis.complexity_score > 0.7:
            elements.append(ContextElement(
                type=ContextType.PRAGMATIC,
                strength=ContextStrength.MODERATE,
                content="complex_request",
                confidence=0.8,
                source="complexity_analysis",
                relevance_score=0.7,
                semantic_links=["complexity", "detailed"],
                temporal_markers=[]
            ))
        
        return elements
    
    def _infer_implicit_context(self, word_analysis: WordAnalysis) -> Optional[str]:
        """Выводит подразумеваемый контекст из анализа слова"""
        if word_analysis.word_type == WordType.ACTION:
            if "анализ" in word_analysis.word:
                return "analysis_context"
            elif "объясн" in word_analysis.word:
                return "explanation_context"
            elif "сравн" in word_analysis.word:
                return "comparison_context"
        
        elif word_analysis.word_type == WordType.OBJECT:
            if "требование" in word_analysis.word:
                return "requirement_context"
            elif "проект" in word_analysis.word:
                return "project_context"
            elif "документ" in word_analysis.word:
                return "document_context"
        
        elif word_analysis.word_type == WordType.QUALIFIER:
            if "детально" in word_analysis.word or "подробно" in word_analysis.word:
                return "detailed_context"
            elif "кратко" in word_analysis.word:
                return "brief_context"
        
        return None
    
    def _determine_overall_context_strength(self, context_elements: List[ContextElement]) -> ContextStrength:
        """Определяет общую силу контекста"""
        if not context_elements:
            return ContextStrength.WEAK
        
        # Подсчитываем силы контекста
        strength_counts = {
            ContextStrength.STRONG: 0,
            ContextStrength.MODERATE: 0,
            ContextStrength.WEAK: 0,
            ContextStrength.AMBIGUOUS: 0
        }
        
        for element in context_elements:
            strength_counts[element.strength] += 1
        
        # Определяем доминирующую силу
        total_elements = len(context_elements)
        strong_ratio = strength_counts[ContextStrength.STRONG] / total_elements
        moderate_ratio = strength_counts[ContextStrength.MODERATE] / total_elements
        
        if strong_ratio > 0.5:
            return ContextStrength.STRONG
        elif moderate_ratio > 0.5:
            return ContextStrength.MODERATE
        elif strength_counts[ContextStrength.WEAK] > strength_counts[ContextStrength.AMBIGUOUS]:
            return ContextStrength.WEAK
        else:
            return ContextStrength.AMBIGUOUS
    
    def _determine_domain_context(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> str:
        """Определяет доменный контекст"""
        # Анализируем слова запроса
        domain_keywords = []
        for word_analysis in query_analysis.words:
            if word_analysis.word_type == WordType.OBJECT:
                domain_keywords.append(word_analysis.word)
        
        # Проверяем доменные знания
        for domain, knowledge in self.domain_knowledge.items():
            for keyword in domain_keywords:
                if keyword in knowledge["key_concepts"]:
                    return domain
        
        # Используем домен из анализа запроса
        return query_analysis.domain
    
    def _determine_temporal_context(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> str:
        """Определяет временной контекст"""
        # Ищем временные маркеры в контекстных элементах
        temporal_markers = []
        for element in context_elements:
            temporal_markers.extend(element.temporal_markers)
        
        if temporal_markers:
            return " ".join(temporal_markers)
        
        # Используем срочность из анализа запроса
        return query_analysis.urgency
    
    def _determine_user_intent(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement], previous_context: Dict[str, Any] = None) -> str:
        """Определяет намерение пользователя"""
        # Базовое намерение из анализа запроса
        base_intent = query_analysis.overall_intent
        
        # Уточняем намерение на основе контекстных элементов
        for element in context_elements:
            if element.type == ContextType.SEMANTIC:
                try:
                    semantic_data = json.loads(element.content)
                    if "intent" in semantic_data:
                        base_intent = semantic_data["intent"]
                except json.JSONDecodeError:
                    pass
        
        # Учитываем предыдущий контекст
        if previous_context:
            if "last_intent" in previous_context:
                # Если текущий запрос неясен, используем предыдущее намерение
                if base_intent == "general_inquiry":
                    base_intent = previous_context["last_intent"]
        
        return base_intent
    
    def _generate_interpretations(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> List[str]:
        """Генерирует предложения по интерпретации"""
        interpretations = []
        
        # Базовые интерпретации на основе намерения
        intent_interpretations = {
            "analyze": [
                "Пользователь хочет проанализировать требования",
                "Требуется оценка качества документа",
                "Нужен детальный анализ проекта"
            ],
            "explain": [
                "Пользователь просит объяснить требование",
                "Требуется разъяснение функциональности",
                "Нужно описание системы"
            ],
            "compare": [
                "Пользователь хочет сравнить требования",
                "Требуется сопоставление вариантов",
                "Нужен анализ различий"
            ],
            "specific_requirement": [
                "Пользователь спрашивает о конкретном требовании",
                "Требуется информация о специфическом элементе",
                "Нужны детали по определенному требованию"
            ]
        }
        
        base_intent = query_analysis.overall_intent
        if base_intent in intent_interpretations:
            interpretations.extend(intent_interpretations[base_intent])
        
        # Дополнительные интерпретации на основе контекстных элементов
        for element in context_elements:
            if element.type == ContextType.EXPLICIT and "requirement" in element.content.lower():
                interpretations.append(f"Пользователь ссылается на требование {element.content}")
            elif element.type == ContextType.PRAGMATIC and "urgent" in element.content:
                interpretations.append("Запрос имеет высокий приоритет")
        
        return interpretations[:5]  # Ограничиваем количество
    
    def _calculate_context_confidence(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> float:
        """Вычисляет общую уверенность в контексте"""
        if not context_elements:
            return query_analysis.confidence
        
        # Вычисляем средневзвешенную уверенность
        total_confidence = 0
        total_weight = 0
        
        for element in context_elements:
            weight = element.relevance_score
            total_confidence += element.confidence * weight
            total_weight += weight
        
        if total_weight > 0:
            context_confidence = total_confidence / total_weight
        else:
            context_confidence = query_analysis.confidence
        
        # Комбинируем с уверенностью анализа запроса
        return (context_confidence + query_analysis.confidence) / 2
    
    def _identify_missing_context(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> List[str]:
        """Определяет недостающий контекст"""
        missing = []
        
        # Проверяем наличие явных ссылок
        explicit_elements = [e for e in context_elements if e.type == ContextType.EXPLICIT]
        if not explicit_elements:
            missing.append("Отсутствуют явные ссылки на проект или требование")
        
        # Проверяем наличие семантического контекста
        semantic_elements = [e for e in context_elements if e.type == ContextType.SEMANTIC]
        if not semantic_elements:
            missing.append("Неясно семантическое намерение запроса")
        
        # Проверяем наличие объектов для анализа
        object_words = [w for w in query_analysis.words if w.word_type == WordType.OBJECT]
        if not object_words:
            missing.append("Не указан объект для анализа")
        
        return missing
    
    def _identify_ambiguous_elements(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> List[str]:
        """Определяет неоднозначные элементы"""
        ambiguous = []
        
        # Неоднозначные слова
        ambiguous.extend(query_analysis.ambiguous_words)
        
        # Неоднозначные контекстные элементы
        for element in context_elements:
            if element.confidence < 0.6:
                ambiguous.append(element.content)
        
        return ambiguous
    
    def _track_context_evolution(self, query_analysis: QueryAnalysis, context_elements: List[ContextElement]) -> List[Dict[str, Any]]:
        """Отслеживает эволюцию контекста"""
        evolution_entry = {
            "timestamp": datetime.now().isoformat(),
            "query_intent": query_analysis.overall_intent,
            "context_strength": len(context_elements),
            "domain": query_analysis.domain,
            "complexity": query_analysis.complexity_score,
            "confidence": query_analysis.confidence
        }
        
        self.context_history.append(evolution_entry)
        
        # Ограничиваем размер истории
        if len(self.context_history) > 50:
            self.context_history.pop(0)
        
        return self.context_history[-10:]  # Возвращаем последние 10 записей
    
    def _save_to_history(self, enhanced_context: EnhancedContext):
        """Сохраняет контекст в историю"""
        history_entry = {
            "timestamp": datetime.now().isoformat(),
            "query": enhanced_context.query_analysis.original_query,
            "intent": enhanced_context.user_intent,
            "domain": enhanced_context.domain_context,
            "confidence": enhanced_context.confidence_score,
            "context_strength": enhanced_context.overall_context_strength.value
        }
        
        # Здесь можно добавить сохранение в файл или базу данных
        pass
    
    def get_context_suggestions(self, enhanced_context: EnhancedContext) -> List[str]:
        """Генерирует предложения на основе контекста"""
        suggestions = []
        
        # Базовые предложения из анализа запроса
        suggestions.extend(enhanced_context.query_analysis.suggested_actions)
        
        # Дополнительные предложения на основе контекста
        if enhanced_context.overall_context_strength == ContextStrength.WEAK:
            suggestions.append("Уточните, о каком проекте или требовании идет речь")
        
        if enhanced_context.domain_context != "general":
            suggestions.append(f"Расскажи подробнее о {enhanced_context.domain_context}")
        
        if enhanced_context.temporal_context == "high":
            suggestions.append("Это срочный запрос - нужен быстрый ответ")
        
        # Предложения на основе недостающего контекста
        for missing in enhanced_context.missing_context:
            suggestions.append(f"Добавьте: {missing}")
        
        return suggestions[:5]  # Ограничиваем количество

# Глобальный экземпляр улучшенного понимания контекста
enhanced_context_understanding = EnhancedContextUnderstanding()
