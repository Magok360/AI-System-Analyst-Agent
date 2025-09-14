"""
Интеллектуальный процессор запросов
Объединяет анализ на уровне слов с улучшенным пониманием контекста
"""

import json
import re
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from datetime import datetime

from word_level_analyzer import word_level_analyzer, WordAnalysis, QueryAnalysis, WordType, WordImportance
from enhanced_context_understanding import enhanced_context_understanding, EnhancedContext, ContextType, ContextStrength

class ProcessingStrategy(Enum):
    """Стратегии обработки запросов"""
    WORD_BY_WORD = "word_by_word"           # Анализ каждого слова отдельно
    CONTEXT_AWARE = "context_aware"         # Контекстно-ориентированная обработка
    SEMANTIC_DEEP = "semantic_deep"         # Глубокий семантический анализ
    ADAPTIVE = "adaptive"                   # Адаптивная обработка

class QueryComplexity(Enum):
    """Сложность запроса"""
    SIMPLE = "simple"                      # Простой запрос
    MODERATE = "moderate"                   # Умеренно сложный
    COMPLEX = "complex"                     # Сложный
    EXPERT = "expert"                       # Экспертный уровень

@dataclass
class ProcessingResult:
    """Результат обработки запроса"""
    original_query: str
    processed_query: str
    strategy: ProcessingStrategy
    complexity: QueryComplexity
    word_analysis: QueryAnalysis
    context_analysis: EnhancedContext
    confidence: float
    interpretation: str
    suggested_actions: List[str]
    enhanced_response: str
    processing_time: float
    insights: List[str]
    recommendations: List[str]

class IntelligentQueryProcessor:
    """Интеллектуальный процессор запросов"""
    
    def __init__(self):
        self.word_analyzer = word_level_analyzer
        self.context_understanding = enhanced_context_understanding
        self.processing_history = []
        self.performance_metrics = {
            "total_processed": 0,
            "successful_interpretations": 0,
            "average_confidence": 0.0,
            "strategy_usage": {},
            "complexity_distribution": {}
        }
        
        # Стратегии обработки
        self.processing_strategies = {
            ProcessingStrategy.WORD_BY_WORD: self._process_word_by_word,
            ProcessingStrategy.CONTEXT_AWARE: self._process_context_aware,
            ProcessingStrategy.SEMANTIC_DEEP: self._process_semantic_deep,
            ProcessingStrategy.ADAPTIVE: self._process_adaptive
        }
        
        # Паттерны для улучшения запросов
        self.query_enhancement_patterns = {
            "single_word": {
                "требования": "Проанализируй все требования проекта",
                "requirements": "Проанализируй все требования проекта",
                "анализ": "Проанализируй все требования проекта",
                "analysis": "Проанализируй все требования проекта",
                "документ": "Проанализируй документ с требованиями",
                "document": "Проанализируй документ с требованиями",
                "проект": "Проанализируй проект и его требования",
                "project": "Проанализируй проект и его требования"
            },
            "context_expansion": {
                "детальнее": "Детально раскрой предыдущую тему",
                "подробнее": "Подробно объясни предыдущий вопрос",
                "глубже": "Глубоко проанализируй предыдущую тему",
                "расширенно": "Расширенно опиши предыдущую тему"
            },
            "intent_clarification": {
                "что": "Что именно вас интересует?",
                "как": "Как именно это работает?",
                "где": "Где именно это находится?",
                "когда": "Когда именно это происходит?",
                "кто": "Кто именно за это отвечает?",
                "зачем": "Зачем именно это нужно?",
                "почему": "Почему именно так сделано?"
            }
        }
        
        # Семантические улучшения
        self.semantic_enhancements = {
            "analysis": {
                "keywords": ["анализ", "анализировать", "оценить", "проверить", "изучить"],
                "enhancement": "Провести комплексный анализ с оценкой качества, выявлением проблем и рекомендациями",
                "follow_up": ["Какие проблемы выявлены?", "Какие рекомендации можно дать?", "Как улучшить требования?"]
            },
            "explanation": {
                "keywords": ["объяснить", "рассказать", "описать", "показать", "демонстрировать"],
                "enhancement": "Дать подробное объяснение с примерами и практическими рекомендациями",
                "follow_up": ["Можете привести примеры?", "Как это применить на практике?", "Что еще нужно знать?"]
            },
            "comparison": {
                "keywords": ["сравнить", "сопоставить", "противопоставить", "различия", "сходства"],
                "enhancement": "Провести детальное сравнение с выделением ключевых различий и сходств",
                "follow_up": ["Какие основные различия?", "Что общего между ними?", "Какой вариант лучше?"]
            }
        }
    
    def process_query(self, query: str, previous_context: Dict[str, Any] = None) -> ProcessingResult:
        """Основная функция обработки запроса"""
        start_time = datetime.now()
        
        # Очищаем и нормализуем запрос
        cleaned_query = self._clean_and_normalize_query(query)
        
        # Определяем стратегию обработки
        strategy = self._determine_processing_strategy(cleaned_query, previous_context)
        
        # Определяем сложность
        complexity = self._determine_query_complexity(cleaned_query)
        
        # Анализируем на уровне слов
        word_analysis = self.word_analyzer.analyze_query(cleaned_query)
        
        # Анализируем контекст
        context_analysis = self.context_understanding.understand_context(cleaned_query, previous_context)
        
        # Обрабатываем запрос по выбранной стратегии
        processed_query = self._process_by_strategy(strategy, cleaned_query, word_analysis, context_analysis)
        
        # Вычисляем уверенность
        confidence = self._calculate_overall_confidence(word_analysis, context_analysis)
        
        # Генерируем интерпретацию
        interpretation = self._generate_interpretation(word_analysis, context_analysis)
        
        # Генерируем предложения по действиям
        suggested_actions = self._generate_suggested_actions(word_analysis, context_analysis)
        
        # Создаем улучшенный ответ
        enhanced_response = self._create_enhanced_response(processed_query, word_analysis, context_analysis)
        
        # Вычисляем время обработки
        processing_time = (datetime.now() - start_time).total_seconds()
        
        # Генерируем инсайты
        insights = self._generate_insights(word_analysis, context_analysis)
        
        # Генерируем рекомендации
        recommendations = self._generate_recommendations(word_analysis, context_analysis)
        
        # Создаем результат
        result = ProcessingResult(
            original_query=query,
            processed_query=processed_query,
            strategy=strategy,
            complexity=complexity,
            word_analysis=word_analysis,
            context_analysis=context_analysis,
            confidence=confidence,
            interpretation=interpretation,
            suggested_actions=suggested_actions,
            enhanced_response=enhanced_response,
            processing_time=processing_time,
            insights=insights,
            recommendations=recommendations
        )
        
        # Обновляем метрики
        self._update_metrics(result)
        
        # Сохраняем в историю
        self._save_to_history(result)
        
        return result
    
    def _clean_and_normalize_query(self, query: str) -> str:
        """Очищает и нормализует запрос"""
        # Удаляем лишние пробелы
        cleaned = re.sub(r'\s+', ' ', query.strip())
        
        # Удаляем знаки препинания в конце
        cleaned = re.sub(r'[.!?]+$', '', cleaned)
        
        # Нормализуем регистр
        cleaned = cleaned.lower()
        
        return cleaned
    
    def _determine_processing_strategy(self, query: str, previous_context: Dict[str, Any] = None) -> ProcessingStrategy:
        """Определяет стратегию обработки"""
        # Анализируем длину запроса
        word_count = len(query.split())
        
        # Анализируем сложность
        if word_count == 1:
            return ProcessingStrategy.WORD_BY_WORD
        elif word_count <= 5:
            return ProcessingStrategy.CONTEXT_AWARE
        elif word_count <= 15:
            return ProcessingStrategy.SEMANTIC_DEEP
        else:
            return ProcessingStrategy.ADAPTIVE
    
    def _determine_query_complexity(self, query: str) -> QueryComplexity:
        """Определяет сложность запроса"""
        word_count = len(query.split())
        
        # Анализируем наличие сложных конструкций
        complex_patterns = [
            r'\b(если|когда|пока|до тех пор пока)\b',  # Условные конструкции
            r'\b(сравни|сопоставь|противопоставь)\b',  # Сравнительные конструкции
            r'\b(детально|подробно|глубоко|расширенно)\b',  # Квалификаторы
            r'\b(анализ|оценка|исследование|изучение)\b',  # Сложные действия
        ]
        
        complex_count = sum(1 for pattern in complex_patterns if re.search(pattern, query, re.IGNORECASE))
        
        if word_count == 1 and complex_count == 0:
            return QueryComplexity.SIMPLE
        elif word_count <= 5 and complex_count <= 1:
            return QueryComplexity.MODERATE
        elif word_count <= 15 and complex_count <= 2:
            return QueryComplexity.COMPLEX
        else:
            return QueryComplexity.EXPERT
    
    def _process_by_strategy(self, strategy: ProcessingStrategy, query: str, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Обрабатывает запрос по выбранной стратегии"""
        processor = self.processing_strategies[strategy]
        return processor(query, word_analysis, context_analysis)
    
    def _process_word_by_word(self, query: str, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Обработка слово за словом"""
        # Для однословных запросов используем паттерны улучшения
        if query in self.query_enhancement_patterns["single_word"]:
            return self.query_enhancement_patterns["single_word"][query]
        
        # Специальная обработка для контекстных запросов
        if query in self.query_enhancement_patterns["context_expansion"]:
            return self.query_enhancement_patterns["context_expansion"][query]
        
        # Анализируем каждое слово отдельно
        enhanced_words = []
        for word_analysis_item in word_analysis.words:
            if word_analysis_item.importance != WordImportance.IGNORE:
                enhanced_word = self._enhance_word(word_analysis_item)
                enhanced_words.append(enhanced_word)
        
        # Собираем улучшенный запрос
        if enhanced_words:
            return " ".join(enhanced_words)
        else:
            return query
    
    def _process_context_aware(self, query: str, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Контекстно-ориентированная обработка"""
        # Используем контекстные элементы для улучшения
        enhanced_query = query
        
        # Добавляем контекст из предыдущих взаимодействий
        if context_analysis.context_elements:
            for element in context_analysis.context_elements:
                if element.type == ContextType.EXPLICIT and element.strength == ContextStrength.STRONG:
                    enhanced_query = f"{enhanced_query} {element.content}"
        
        # Добавляем доменный контекст
        if context_analysis.domain_context != "general":
            enhanced_query = f"{enhanced_query} в контексте {context_analysis.domain_context}"
        
        return enhanced_query
    
    def _process_semantic_deep(self, query: str, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Глубокий семантический анализ"""
        # Определяем семантическое намерение
        intent = word_analysis.overall_intent
        
        if intent in self.semantic_enhancements:
            enhancement = self.semantic_enhancements[intent]
            enhanced_query = f"{query} - {enhancement['enhancement']}"
            return enhanced_query
        
        return query
    
    def _process_adaptive(self, query: str, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Адаптивная обработка"""
        # Комбинируем различные стратегии
        strategies = [
            self._process_word_by_word(query, word_analysis, context_analysis),
            self._process_context_aware(query, word_analysis, context_analysis),
            self._process_semantic_deep(query, word_analysis, context_analysis)
        ]
        
        # Выбираем лучший результат
        best_strategy = max(strategies, key=len)  # Выбираем наиболее детальный
        
        return best_strategy
    
    def _enhance_word(self, word_analysis: WordAnalysis) -> str:
        """Улучшает отдельное слово"""
        word = word_analysis.word
        
        # Для действий добавляем контекст
        if word_analysis.word_type == WordType.ACTION:
            if "анализ" in word:
                return "проанализируй требования"
            elif "объясн" in word:
                return "объясни требование"
            elif "сравн" in word:
                return "сравни требования"
        
        # Для объектов добавляем специфику
        elif word_analysis.word_type == WordType.OBJECT:
            if "требование" in word:
                return "требования проекта"
            elif "документ" in word:
                return "документ с требованиями"
            elif "проект" in word:
                return "проект и его требования"
        
        # Для квалификаторов добавляем объект
        elif word_analysis.word_type == WordType.QUALIFIER:
            if "детально" in word or "подробно" in word:
                return "детально проанализируй требования"
            elif "кратко" in word:
                return "кратко резюмируй требования"
        
        return word
    
    def _calculate_overall_confidence(self, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> float:
        """Вычисляет общую уверенность"""
        word_confidence = word_analysis.confidence
        context_confidence = context_analysis.confidence_score
        
        # Взвешенная комбинация
        return (word_confidence * 0.4 + context_confidence * 0.6)
    
    def _generate_interpretation(self, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Генерирует интерпретацию запроса"""
        interpretations = context_analysis.suggested_interpretations
        
        if interpretations:
            return interpretations[0]  # Берем первую интерпретацию
        
        # Генерируем базовую интерпретацию
        intent = word_analysis.overall_intent
        domain = context_analysis.domain_context
        
        base_interpretations = {
            "analyze": f"Пользователь хочет проанализировать {domain} требования",
            "explain": f"Пользователь просит объяснить {domain} требование",
            "compare": f"Пользователь хочет сравнить {domain} требования",
            "specific_requirement": f"Пользователь спрашивает о конкретном {domain} требовании",
            "question_answer": f"Пользователь задает вопрос о {domain} проекте",
            "general_inquiry": f"Пользователь делает общий запрос о {domain} проекте"
        }
        
        return base_interpretations.get(intent, f"Пользователь делает запрос о {domain} проекте")
    
    def _generate_suggested_actions(self, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> List[str]:
        """Генерирует предложения по действиям"""
        suggestions = []
        
        # Базовые предложения из анализа слов
        suggestions.extend(word_analysis.suggested_actions)
        
        # Предложения из контекста
        suggestions.extend(context_analysis.suggested_interpretations)
        
        # Дополнительные предложения на основе сложности
        if word_analysis.complexity_score > 0.7:
            suggestions.append("Разбейте сложный запрос на более простые части")
        
        if context_analysis.overall_context_strength == ContextStrength.WEAK:
            suggestions.append("Уточните контекст запроса")
        
        # Удаляем дубликаты и ограничиваем количество
        unique_suggestions = list(dict.fromkeys(suggestions))
        return unique_suggestions[:5]
    
    def _create_enhanced_response(self, processed_query: str, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> str:
        """Создает улучшенный ответ"""
        # Базовый ответ
        response_parts = [processed_query]
        
        # Добавляем контекстную информацию
        if context_analysis.domain_context != "general":
            response_parts.append(f"Домен: {context_analysis.domain_context}")
        
        if context_analysis.temporal_context != "normal":
            response_parts.append(f"Приоритет: {context_analysis.temporal_context}")
        
        # Добавляем информацию о сложности
        complexity_info = f"Сложность: {word_analysis.complexity_score:.2f}"
        response_parts.append(complexity_info)
        
        # Добавляем информацию об уверенности
        confidence_info = f"Уверенность: {context_analysis.confidence_score:.2f}"
        response_parts.append(confidence_info)
        
        return " | ".join(response_parts)
    
    def _generate_insights(self, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> List[str]:
        """Генерирует инсайты"""
        insights = []
        
        # Инсайты о сложности
        if word_analysis.complexity_score > 0.8:
            insights.append("Запрос имеет высокую сложность и требует детального анализа")
        
        # Инсайты о контексте
        if context_analysis.overall_context_strength == ContextStrength.STRONG:
            insights.append("Контекст запроса хорошо определен")
        elif context_analysis.overall_context_strength == ContextStrength.WEAK:
            insights.append("Контекст запроса требует уточнения")
        
        # Инсайты о домене
        if context_analysis.domain_context != "general":
            insights.append(f"Запрос относится к домену: {context_analysis.domain_context}")
        
        # Инсайты о намерении
        intent = word_analysis.overall_intent
        if intent == "specific_requirement":
            insights.append("Пользователь интересуется конкретным требованием")
        elif intent == "analyze":
            insights.append("Пользователь хочет провести анализ")
        
        return insights
    
    def _generate_recommendations(self, word_analysis: QueryAnalysis, context_analysis: EnhancedContext) -> List[str]:
        """Генерирует рекомендации"""
        recommendations = []
        
        # Рекомендации на основе недостающего контекста
        for missing in context_analysis.missing_context:
            recommendations.append(f"Добавьте: {missing}")
        
        # Рекомендации на основе неоднозначных элементов
        if context_analysis.ambiguous_elements:
            recommendations.append("Уточните неоднозначные элементы запроса")
        
        # Рекомендации на основе сложности
        if word_analysis.complexity_score > 0.7:
            recommendations.append("Рассмотрите разбиение сложного запроса на части")
        
        # Рекомендации на основе уверенности
        if context_analysis.confidence_score < 0.6:
            recommendations.append("Повысьте точность формулировки запроса")
        
        return recommendations
    
    def _update_metrics(self, result: ProcessingResult):
        """Обновляет метрики производительности"""
        self.performance_metrics["total_processed"] += 1
        
        if result.confidence > 0.7:
            self.performance_metrics["successful_interpretations"] += 1
        
        # Обновляем среднюю уверенность
        total = self.performance_metrics["total_processed"]
        current_avg = self.performance_metrics["average_confidence"]
        self.performance_metrics["average_confidence"] = (current_avg * (total - 1) + result.confidence) / total
        
        # Обновляем статистику стратегий
        strategy = result.strategy.value
        self.performance_metrics["strategy_usage"][strategy] = self.performance_metrics["strategy_usage"].get(strategy, 0) + 1
        
        # Обновляем статистику сложности
        complexity = result.complexity.value
        self.performance_metrics["complexity_distribution"][complexity] = self.performance_metrics["complexity_distribution"].get(complexity, 0) + 1
    
    def _save_to_history(self, result: ProcessingResult):
        """Сохраняет результат в историю"""
        history_entry = {
            "timestamp": datetime.now().isoformat(),
            "original_query": result.original_query,
            "processed_query": result.processed_query,
            "strategy": result.strategy.value,
            "complexity": result.complexity.value,
            "confidence": result.confidence,
            "interpretation": result.interpretation,
            "processing_time": result.processing_time
        }
        
        self.processing_history.append(history_entry)
        
        # Ограничиваем размер истории
        if len(self.processing_history) > 100:
            self.processing_history.pop(0)
    
    def get_performance_report(self) -> Dict[str, Any]:
        """Возвращает отчет о производительности"""
        total = self.performance_metrics["total_processed"]
        successful = self.performance_metrics["successful_interpretations"]
        
        return {
            "total_processed": total,
            "success_rate": successful / total if total > 0 else 0,
            "average_confidence": self.performance_metrics["average_confidence"],
            "strategy_usage": self.performance_metrics["strategy_usage"],
            "complexity_distribution": self.performance_metrics["complexity_distribution"],
            "recent_history": self.processing_history[-10:] if self.processing_history else []
        }

# Глобальный экземпляр интеллектуального процессора
intelligent_query_processor = IntelligentQueryProcessor()
