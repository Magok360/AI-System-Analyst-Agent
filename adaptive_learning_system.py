"""
Система адаптивного обучения и памяти
Обеспечивает непрерывное улучшение понимания и анализа
"""

import json
import pickle
import hashlib
from typing import Dict, List, Any, Optional, Tuple, Set
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from collections import defaultdict, deque
import numpy as np
from enum import Enum

class LearningType(Enum):
    PATTERN_RECOGNITION = "pattern_recognition"
    CONCEPT_FORMATION = "concept_formation"
    SKILL_ACQUISITION = "skill_acquisition"
    METACOGNITIVE = "metacognitive"
    ADAPTIVE_RESPONSE = "adaptive_response"

class MemoryType(Enum):
    EPISODIC = "episodic"           # Эпизодическая память
    SEMANTIC = "semantic"           # Семантическая память
    PROCEDURAL = "procedural"       # Процедурная память
    WORKING = "working"             # Рабочая память
    LONG_TERM = "long_term"         # Долговременная память

@dataclass
class LearningEpisode:
    """Эпизод обучения"""
    episode_id: str
    timestamp: datetime
    input_data: str
    analysis_result: Dict[str, Any]
    user_feedback: Optional[str] = None
    success_metrics: Dict[str, float] = field(default_factory=dict)
    learning_type: LearningType = LearningType.PATTERN_RECOGNITION
    confidence: float = 0.0
    insights_gained: List[str] = field(default_factory=list)

@dataclass
class MemoryItem:
    """Элемент памяти"""
    item_id: str
    memory_type: MemoryType
    content: Dict[str, Any]
    strength: float
    last_accessed: datetime
    access_count: int = 0
    associations: Set[str] = field(default_factory=set)
    decay_rate: float = 0.1

@dataclass
class AdaptivePattern:
    """Адаптивный паттерн"""
    pattern_id: str
    pattern_type: str
    trigger_conditions: Dict[str, Any]
    response_template: str
    success_rate: float
    usage_count: int
    last_updated: datetime
    confidence: float

class AdaptiveLearningSystem:
    """Система адаптивного обучения и памяти"""
    
    def __init__(self):
        self.learning_episodes: deque = deque(maxlen=1000)  # Последние 1000 эпизодов
        self.memory_store: Dict[str, MemoryItem] = {}
        self.adaptive_patterns: Dict[str, AdaptivePattern] = {}
        self.knowledge_graph: Dict[str, Dict[str, Any]] = {}
        self.performance_metrics: Dict[str, List[float]] = defaultdict(list)
        self.learning_history: List[LearningEpisode] = []
        
        self._init_learning_algorithms()
        self._init_memory_management()
        self._init_pattern_recognition()
    
    def _init_learning_algorithms(self):
        """Инициализация алгоритмов обучения"""
        self.learning_algorithms = {
            LearningType.PATTERN_RECOGNITION: {
                "algorithm": "neural_pattern_matching",
                "parameters": {"learning_rate": 0.01, "threshold": 0.7},
                "description": "Распознавание паттернов в требованиях"
            },
            LearningType.CONCEPT_FORMATION: {
                "algorithm": "conceptual_clustering",
                "parameters": {"similarity_threshold": 0.8, "min_cluster_size": 3},
                "description": "Формирование концептуальных кластеров"
            },
            LearningType.SKILL_ACQUISITION: {
                "algorithm": "reinforcement_learning",
                "parameters": {"reward_weight": 0.5, "exploration_rate": 0.1},
                "description": "Приобретение навыков анализа"
            },
            LearningType.METACOGNITIVE: {
                "algorithm": "meta_learning",
                "parameters": {"reflection_depth": 3, "adaptation_rate": 0.05},
                "description": "Метакогнитивное обучение"
            },
            LearningType.ADAPTIVE_RESPONSE: {
                "algorithm": "adaptive_response_generation",
                "parameters": {"context_weight": 0.7, "history_weight": 0.3},
                "description": "Адаптивная генерация ответов"
            }
        }
    
    def _init_memory_management(self):
        """Инициализация управления памятью"""
        self.memory_config = {
            MemoryType.EPISODIC: {
                "capacity": 1000,
                "decay_rate": 0.05,
                "consolidation_threshold": 0.8
            },
            MemoryType.SEMANTIC: {
                "capacity": 5000,
                "decay_rate": 0.01,
                "consolidation_threshold": 0.9
            },
            MemoryType.PROCEDURAL: {
                "capacity": 2000,
                "decay_rate": 0.02,
                "consolidation_threshold": 0.85
            },
            MemoryType.WORKING: {
                "capacity": 100,
                "decay_rate": 0.2,
                "consolidation_threshold": 0.6
            },
            MemoryType.LONG_TERM: {
                "capacity": 10000,
                "decay_rate": 0.001,
                "consolidation_threshold": 0.95
            }
        }
    
    def _init_pattern_recognition(self):
        """Инициализация распознавания паттернов"""
        self.pattern_types = {
            "requirement_structure": {
                "description": "Структура требований",
                "features": ["id", "title", "description", "criteria"],
                "similarity_threshold": 0.8
            },
            "analysis_pattern": {
                "description": "Паттерны анализа",
                "features": ["approach", "depth", "focus", "outcome"],
                "similarity_threshold": 0.7
            },
            "user_interaction": {
                "description": "Паттерны взаимодействия с пользователем",
                "features": ["question_type", "complexity", "domain", "response_style"],
                "similarity_threshold": 0.6
            },
            "quality_assessment": {
                "description": "Паттерны оценки качества",
                "features": ["clarity", "completeness", "consistency", "testability"],
                "similarity_threshold": 0.75
            }
        }
    
    def learn_from_interaction(self, input_data: str, analysis_result: Dict[str, Any],
                             user_feedback: Optional[str] = None) -> LearningEpisode:
        """
        Обучение на основе взаимодействия
        """
        episode_id = self._generate_episode_id(input_data)
        
        # Определяем тип обучения
        learning_type = self._determine_learning_type(input_data, analysis_result)
        
        # Вычисляем метрики успеха
        success_metrics = self._calculate_success_metrics(analysis_result, user_feedback)
        
        # Извлекаем инсайты
        insights_gained = self._extract_insights(input_data, analysis_result)
        
        # Создаем эпизод обучения
        episode = LearningEpisode(
            episode_id=episode_id,
            timestamp=datetime.now(),
            input_data=input_data,
            analysis_result=analysis_result,
            user_feedback=user_feedback,
            success_metrics=success_metrics,
            learning_type=learning_type,
            confidence=self._calculate_confidence(analysis_result),
            insights_gained=insights_gained
        )
        
        # Добавляем в историю обучения
        self.learning_episodes.append(episode)
        self.learning_history.append(episode)
        
        # Выполняем обучение
        self._perform_learning(episode)
        
        # Обновляем память
        self._update_memory(episode)
        
        # Обновляем паттерны
        self._update_patterns(episode)
        
        return episode
    
    def _determine_learning_type(self, input_data: str, analysis_result: Dict[str, Any]) -> LearningType:
        """Определяет тип обучения на основе данных"""
        # Анализируем сложность входных данных
        complexity_score = self._analyze_complexity(input_data)
        
        # Анализируем качество результата
        quality_score = self._analyze_quality(analysis_result)
        
        # Определяем тип обучения
        if complexity_score > 0.8 and quality_score > 0.7:
            return LearningType.METACOGNITIVE
        elif "pattern" in str(analysis_result).lower():
            return LearningType.PATTERN_RECOGNITION
        elif "concept" in str(analysis_result).lower():
            return LearningType.CONCEPT_FORMATION
        elif "skill" in str(analysis_result).lower():
            return LearningType.SKILL_ACQUISITION
        else:
            return LearningType.ADAPTIVE_RESPONSE
    
    def _calculate_success_metrics(self, analysis_result: Dict[str, Any], 
                                 user_feedback: Optional[str]) -> Dict[str, float]:
        """Вычисляет метрики успеха"""
        metrics = {}
        
        # Метрика качества анализа
        if "confidence" in analysis_result:
            metrics["analysis_quality"] = analysis_result["confidence"]
        
        # Метрика полноты
        completeness_score = self._assess_completeness(analysis_result)
        metrics["completeness"] = completeness_score
        
        # Метрика точности (если есть обратная связь)
        if user_feedback:
            accuracy_score = self._assess_accuracy_from_feedback(user_feedback)
            metrics["accuracy"] = accuracy_score
        
        # Метрика полезности
        usefulness_score = self._assess_usefulness(analysis_result)
        metrics["usefulness"] = usefulness_score
        
        return metrics
    
    def _extract_insights(self, input_data: str, analysis_result: Dict[str, Any]) -> List[str]:
        """Извлекает инсайты из взаимодействия"""
        insights = []
        
        # Инсайты о структуре требований
        if "requirement" in input_data.lower():
            insights.append("requirement_structure_insight")
        
        # Инсайты о паттернах анализа
        if "analysis" in str(analysis_result):
            insights.append("analysis_pattern_insight")
        
        # Инсайты о пользовательских предпочтениях
        if "user" in str(analysis_result):
            insights.append("user_preference_insight")
        
        return insights
    
    def _perform_learning(self, episode: LearningEpisode):
        """Выполняет обучение на основе эпизода"""
        learning_type = episode.learning_type
        algorithm_config = self.learning_algorithms[learning_type]
        
        # Выполняем специфичное для типа обучение
        if learning_type == LearningType.PATTERN_RECOGNITION:
            self._learn_patterns(episode)
        elif learning_type == LearningType.CONCEPT_FORMATION:
            self._learn_concepts(episode)
        elif learning_type == LearningType.SKILL_ACQUISITION:
            self._learn_skills(episode)
        elif learning_type == LearningType.METACOGNITIVE:
            self._learn_metacognitive(episode)
        elif learning_type == LearningType.ADAPTIVE_RESPONSE:
            self._learn_adaptive_responses(episode)
        
        # Обновляем общие метрики производительности
        self._update_performance_metrics(episode)
    
    def _learn_patterns(self, episode: LearningEpisode):
        """Обучение распознаванию паттернов"""
        # Извлекаем паттерны из входных данных
        patterns = self._extract_patterns_from_data(episode.input_data)
        
        # Обновляем базу паттернов
        for pattern_type, pattern_data in patterns.items():
            if pattern_type not in self.adaptive_patterns:
                self.adaptive_patterns[pattern_type] = AdaptivePattern(
                    pattern_id=f"{pattern_type}_{episode.episode_id}",
                    pattern_type=pattern_type,
                    trigger_conditions=pattern_data,
                    response_template="",
                    success_rate=0.5,
                    usage_count=1,
                    last_updated=datetime.now(),
                    confidence=0.5
                )
            else:
                # Обновляем существующий паттерн
                existing_pattern = self.adaptive_patterns[pattern_type]
                existing_pattern.success_rate = self._update_success_rate(
                    existing_pattern.success_rate, episode.success_metrics
                )
                existing_pattern.usage_count += 1
                existing_pattern.last_updated = datetime.now()
    
    def _learn_concepts(self, episode: LearningEpisode):
        """Обучение формированию концепций"""
        # Извлекаем концепции из анализа
        concepts = self._extract_concepts_from_analysis(episode.analysis_result)
        
        # Обновляем граф знаний
        for concept_id, concept_data in concepts.items():
            if concept_id not in self.knowledge_graph:
                self.knowledge_graph[concept_id] = concept_data
            else:
                # Обновляем существующую концепцию
                self._merge_concept_data(self.knowledge_graph[concept_id], concept_data)
    
    def _learn_skills(self, episode: LearningEpisode):
        """Обучение навыкам анализа"""
        # Определяем навыки, которые были использованы
        skills_used = self._identify_skills_used(episode.analysis_result)
        
        # Обновляем уровень навыков
        for skill_name, skill_level in skills_used.items():
            skill_key = f"skill_{skill_name}"
            if skill_key not in self.memory_store:
                self.memory_store[skill_key] = MemoryItem(
                    item_id=skill_key,
                    memory_type=MemoryType.PROCEDURAL,
                    content={"skill_name": skill_name, "level": skill_level},
                    strength=0.5,
                    last_accessed=datetime.now()
                )
            else:
                # Улучшаем навык
                self._improve_skill(self.memory_store[skill_key], episode.success_metrics)
    
    def _learn_metacognitive(self, episode: LearningEpisode):
        """Метакогнитивное обучение"""
        # Анализируем собственное мышление
        thinking_analysis = self._analyze_thinking_process(episode)
        
        # Обновляем метакогнитивные знания
        meta_key = f"meta_{episode.episode_id}"
        self.memory_store[meta_key] = MemoryItem(
            item_id=meta_key,
            memory_type=MemoryType.SEMANTIC,
            content=thinking_analysis,
            strength=0.8,
            last_accessed=datetime.now()
        )
    
    def _learn_adaptive_responses(self, episode: LearningEpisode):
        """Обучение адаптивным ответам"""
        # Извлекаем паттерны ответов
        response_patterns = self._extract_response_patterns(episode)
        
        # Обновляем адаптивные паттерны ответов
        for pattern_id, pattern_data in response_patterns.items():
            if pattern_id not in self.adaptive_patterns:
                self.adaptive_patterns[pattern_id] = AdaptivePattern(
                    pattern_id=pattern_id,
                    pattern_type="adaptive_response",
                    trigger_conditions=pattern_data["conditions"],
                    response_template=pattern_data["template"],
                    success_rate=pattern_data["success_rate"],
                    usage_count=1,
                    last_updated=datetime.now(),
                    confidence=pattern_data["confidence"]
                )
    
    def _update_memory(self, episode: LearningEpisode):
        """Обновляет память на основе эпизода обучения"""
        # Определяем тип памяти для эпизода
        memory_type = self._determine_memory_type(episode)
        
        # Создаем элемент памяти
        memory_item = MemoryItem(
            item_id=episode.episode_id,
            memory_type=memory_type,
            content={
                "input_data": episode.input_data,
                "analysis_result": episode.analysis_result,
                "success_metrics": episode.success_metrics,
                "insights": episode.insights_gained
            },
            strength=self._calculate_memory_strength(episode),
            last_accessed=datetime.now()
        )
        
        # Добавляем в хранилище памяти
        self.memory_store[episode.episode_id] = memory_item
        
        # Выполняем консолидацию памяти
        self._consolidate_memory()
    
    def _consolidate_memory(self):
        """Консолидирует память - переносит важные элементы в долговременную память"""
        for item_id, memory_item in self.memory_store.items():
            if memory_item.strength > self.memory_config[memory_item.memory_type]["consolidation_threshold"]:
                # Переносим в долговременную память
                if memory_item.memory_type != MemoryType.LONG_TERM:
                    long_term_item = MemoryItem(
                        item_id=f"lt_{item_id}",
                        memory_type=MemoryType.LONG_TERM,
                        content=memory_item.content,
                        strength=memory_item.strength,
                        last_accessed=memory_item.last_accessed,
                        access_count=memory_item.access_count,
                        associations=memory_item.associations,
                        decay_rate=0.001
                    )
                    self.memory_store[f"lt_{item_id}"] = long_term_item
    
    def _update_patterns(self, episode: LearningEpisode):
        """Обновляет адаптивные паттерны"""
        # Анализируем успешность паттернов
        for pattern_id, pattern in self.adaptive_patterns.items():
            if self._pattern_applies_to_episode(pattern, episode):
                # Обновляем успешность паттерна
                pattern.success_rate = self._update_success_rate(
                    pattern.success_rate, episode.success_metrics
                )
                pattern.usage_count += 1
                pattern.last_updated = datetime.now()
    
    def get_adaptive_response(self, input_data: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Получает адаптивный ответ на основе обучения"""
        # Ищем подходящие паттерны
        matching_patterns = self._find_matching_patterns(input_data, context)
        
        # Выбираем лучший паттерн
        best_pattern = self._select_best_pattern(matching_patterns)
        
        # Генерируем адаптивный ответ
        if best_pattern:
            adaptive_response = {
                "pattern_used": best_pattern.pattern_id,
                "confidence": best_pattern.confidence,
                "success_rate": best_pattern.success_rate,
                "adaptations": self._generate_adaptations(best_pattern, context)
            }
        else:
            adaptive_response = {
                "pattern_used": "default",
                "confidence": 0.5,
                "success_rate": 0.5,
                "adaptations": []
            }
        
        return adaptive_response
    
    def _find_matching_patterns(self, input_data: str, context: Dict[str, Any]) -> List[AdaptivePattern]:
        """Находит подходящие паттерны"""
        matching_patterns = []
        
        for pattern in self.adaptive_patterns.values():
            if self._pattern_matches(pattern, input_data, context):
                matching_patterns.append(pattern)
        
        return matching_patterns
    
    def _select_best_pattern(self, patterns: List[AdaptivePattern]) -> Optional[AdaptivePattern]:
        """Выбирает лучший паттерн"""
        if not patterns:
            return None
        
        # Сортируем по комбинации успешности и уверенности
        best_pattern = max(patterns, key=lambda p: p.success_rate * p.confidence)
        return best_pattern
    
    def _generate_adaptations(self, pattern: AdaptivePattern, context: Dict[str, Any]) -> List[str]:
        """Генерирует адаптации на основе паттерна"""
        adaptations = []
        
        # Адаптации на основе контекста
        if "user_level" in context:
            adaptations.append(f"adapted_for_{context['user_level']}_user")
        
        if "domain" in context:
            adaptations.append(f"adapted_for_{context['domain']}_domain")
        
        if "urgency" in context:
            adaptations.append(f"adapted_for_{context['urgency']}_urgency")
        
        return adaptations
    
    # Вспомогательные методы
    def _generate_episode_id(self, input_data: str) -> str:
        """Генерирует уникальный ID эпизода"""
        data_hash = hashlib.md5(input_data.encode()).hexdigest()[:8]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"episode_{timestamp}_{data_hash}"
    
    def _analyze_complexity(self, input_data: str) -> float:
        """Анализирует сложность входных данных"""
        complexity_score = 0.0
        
        # Количество слов
        word_count = len(input_data.split())
        complexity_score += min(word_count / 100, 0.3)
        
        # Технические термины
        technical_terms = len(re.findall(r'\b[A-Z]{2,}\b', input_data))
        complexity_score += min(technical_terms / 10, 0.3)
        
        # Сложные конструкции
        complex_structures = len(re.findall(r'\b(если|когда|при условии|в случае)\b', input_data.lower()))
        complexity_score += min(complex_structures / 5, 0.2)
        
        # Количественные выражения
        quantifiers = len(re.findall(r'\b(все|каждый|любой|некоторые|многие)\b', input_data.lower()))
        complexity_score += min(quantifiers / 5, 0.2)
        
        return min(complexity_score, 1.0)
    
    def _analyze_quality(self, analysis_result: Dict[str, Any]) -> float:
        """Анализирует качество результата анализа"""
        quality_score = 0.5  # Базовая оценка
        
        # Проверяем наличие ключевых компонентов
        if "confidence" in analysis_result:
            quality_score += analysis_result["confidence"] * 0.3
        
        if "analysis_results" in analysis_result:
            quality_score += 0.2
        
        return min(quality_score, 1.0)
    
    def _calculate_confidence(self, analysis_result: Dict[str, Any]) -> float:
        """Вычисляет уверенность в анализе"""
        if "confidence" in analysis_result:
            return analysis_result["confidence"]
        return 0.5
    
    def _assess_completeness(self, analysis_result: Dict[str, Any]) -> float:
        """Оценивает полноту анализа"""
        required_fields = ["summary", "analysis_results", "recommendations"]
        present_fields = sum(1 for field in required_fields if field in analysis_result)
        return present_fields / len(required_fields)
    
    def _assess_accuracy_from_feedback(self, user_feedback: str) -> float:
        """Оценивает точность на основе обратной связи"""
        positive_indicators = ["правильно", "точно", "верно", "корректно", "хорошо"]
        negative_indicators = ["неправильно", "неточно", "неверно", "некорректно", "плохо"]
        
        feedback_lower = user_feedback.lower()
        positive_count = sum(1 for indicator in positive_indicators if indicator in feedback_lower)
        negative_count = sum(1 for indicator in negative_indicators if indicator in feedback_lower)
        
        if positive_count > negative_count:
            return 0.8
        elif negative_count > positive_count:
            return 0.2
        else:
            return 0.5
    
    def _assess_usefulness(self, analysis_result: Dict[str, Any]) -> float:
        """Оценивает полезность анализа"""
        usefulness_score = 0.5
        
        # Проверяем наличие практических рекомендаций
        if "recommendations" in analysis_result:
            usefulness_score += 0.3
        
        # Проверяем наличие конкретных действий
        if "actions" in analysis_result:
            usefulness_score += 0.2
        
        return min(usefulness_score, 1.0)
    
    def _extract_patterns_from_data(self, input_data: str) -> Dict[str, Any]:
        """Извлекает паттерны из данных"""
        patterns = {}
        
        # Паттерн структуры требования
        if re.search(r'br-\d+|requirement-\d+', input_data.lower()):
            patterns["requirement_structure"] = {
                "has_id": True,
                "id_pattern": "br-xxx"
            }
        
        # Паттерн сложности
        if len(input_data.split()) > 20:
            patterns["complexity"] = {
                "level": "high",
                "word_count": len(input_data.split())
            }
        
        return patterns
    
    def _extract_concepts_from_analysis(self, analysis_result: Dict[str, Any]) -> Dict[str, Any]:
        """Извлекает концепции из анализа"""
        concepts = {}
        
        # Концепция качества требования
        if "quality" in str(analysis_result):
            concepts["requirement_quality"] = {
                "definition": "Качество требования",
                "attributes": ["clarity", "completeness", "consistency"],
                "confidence": 0.8
            }
        
        return concepts
    
    def _identify_skills_used(self, analysis_result: Dict[str, Any]) -> Dict[str, float]:
        """Определяет использованные навыки"""
        skills = {}
        
        if "analysis" in str(analysis_result):
            skills["analytical_thinking"] = 0.8
        
        if "comparison" in str(analysis_result):
            skills["comparative_analysis"] = 0.7
        
        return skills
    
    def _analyze_thinking_process(self, episode: LearningEpisode) -> Dict[str, Any]:
        """Анализирует процесс мышления"""
        return {
            "thinking_steps": len(episode.insights_gained),
            "complexity_handled": episode.confidence,
            "learning_type": episode.learning_type.value,
            "success_rate": sum(episode.success_metrics.values()) / len(episode.success_metrics) if episode.success_metrics else 0
        }
    
    def _extract_response_patterns(self, episode: LearningEpisode) -> Dict[str, Any]:
        """Извлекает паттерны ответов"""
        patterns = {}
        
        # Паттерн структурированного ответа
        if "analysis_results" in episode.analysis_result:
            patterns["structured_response"] = {
                "conditions": {"has_analysis": True},
                "template": "structured_analysis",
                "success_rate": episode.success_metrics.get("usefulness", 0.5),
                "confidence": episode.confidence
            }
        
        return patterns
    
    def _determine_memory_type(self, episode: LearningEpisode) -> MemoryType:
        """Определяет тип памяти для эпизода"""
        if episode.learning_type == LearningType.METACOGNITIVE:
            return MemoryType.SEMANTIC
        elif episode.learning_type == LearningType.SKILL_ACQUISITION:
            return MemoryType.PROCEDURAL
        else:
            return MemoryType.EPISODIC
    
    def _calculate_memory_strength(self, episode: LearningEpisode) -> float:
        """Вычисляет силу памяти"""
        base_strength = 0.5
        
        # Увеличиваем силу на основе успешности
        if episode.success_metrics:
            avg_success = sum(episode.success_metrics.values()) / len(episode.success_metrics)
            base_strength += avg_success * 0.3
        
        # Увеличиваем силу на основе уверенности
        base_strength += episode.confidence * 0.2
        
        return min(base_strength, 1.0)
    
    def _pattern_applies_to_episode(self, pattern: AdaptivePattern, episode: LearningEpisode) -> bool:
        """Проверяет, применим ли паттерн к эпизоду"""
        # Простая проверка на основе типа паттерна
        return pattern.pattern_type in str(episode.analysis_result).lower()
    
    def _update_success_rate(self, current_rate: float, success_metrics: Dict[str, float]) -> float:
        """Обновляет коэффициент успешности"""
        if not success_metrics:
            return current_rate
        
        avg_success = sum(success_metrics.values()) / len(success_metrics)
        # Экспоненциальное скользящее среднее
        alpha = 0.1
        return alpha * avg_success + (1 - alpha) * current_rate
    
    def _merge_concept_data(self, existing: Dict[str, Any], new: Dict[str, Any]):
        """Объединяет данные концепций"""
        for key, value in new.items():
            if key in existing:
                if isinstance(value, (int, float)) and isinstance(existing[key], (int, float)):
                    existing[key] = (existing[key] + value) / 2
                else:
                    existing[key] = value
            else:
                existing[key] = value
    
    def _improve_skill(self, skill_item: MemoryItem, success_metrics: Dict[str, float]):
        """Улучшает навык"""
        if success_metrics:
            avg_success = sum(success_metrics.values()) / len(success_metrics)
            skill_item.content["level"] = min(skill_item.content["level"] + avg_success * 0.1, 1.0)
            skill_item.strength = min(skill_item.strength + avg_success * 0.1, 1.0)
    
    def _update_performance_metrics(self, episode: LearningEpisode):
        """Обновляет метрики производительности"""
        if episode.success_metrics:
            for metric_name, metric_value in episode.success_metrics.items():
                self.performance_metrics[metric_name].append(metric_value)
                
                # Ограничиваем размер истории метрик
                if len(self.performance_metrics[metric_name]) > 100:
                    self.performance_metrics[metric_name].pop(0)
    
    def _pattern_matches(self, pattern: AdaptivePattern, input_data: str, context: Dict[str, Any]) -> bool:
        """Проверяет соответствие паттерна"""
        # Простая проверка на основе условий триггера
        for condition, value in pattern.trigger_conditions.items():
            if condition in context and context[condition] == value:
                return True
        return False
    
    def get_learning_statistics(self) -> Dict[str, Any]:
        """Возвращает статистику обучения"""
        total_episodes = len(self.learning_episodes)
        
        if total_episodes == 0:
            return {"total_episodes": 0, "learning_types": {}, "performance_trends": {}}
        
        # Статистика по типам обучения
        learning_types = defaultdict(int)
        for episode in self.learning_episodes:
            learning_types[episode.learning_type.value] += 1
        
        # Тренды производительности
        performance_trends = {}
        for metric_name, values in self.performance_metrics.items():
            if len(values) > 1:
                performance_trends[metric_name] = {
                    "current": values[-1],
                    "average": sum(values) / len(values),
                    "trend": "improving" if values[-1] > values[0] else "declining"
                }
        
        return {
            "total_episodes": total_episodes,
            "learning_types": dict(learning_types),
            "performance_trends": performance_trends,
            "memory_items": len(self.memory_store),
            "adaptive_patterns": len(self.adaptive_patterns),
            "knowledge_concepts": len(self.knowledge_graph)
        }

# Глобальный экземпляр системы адаптивного обучения
adaptive_learning_system = AdaptiveLearningSystem()
