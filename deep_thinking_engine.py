"""
Система глубокого мышления и анализа для агента
Обеспечивает многоуровневый анализ и рассуждения
"""

import json
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import re

class ThinkingLevel(Enum):
    SURFACE = "surface"         # Поверхностный анализ
    DETAILED = "detailed"       # Детальный анализ
    DEEP = "deep"              # Глубокий анализ
    EXPERT = "expert"          # Экспертный анализ

class AnalysisDimension(Enum):
    FUNCTIONAL = "functional"   # Функциональные аспекты
    TECHNICAL = "technical"     # Технические аспекты
    BUSINESS = "business"       # Бизнес-аспекты
    RISK = "risk"              # Риски и угрозы
    QUALITY = "quality"        # Качество и метрики
    USER_EXPERIENCE = "user_experience"  # Пользовательский опыт

@dataclass
class AnalysisFramework:
    """Фреймворк для структурированного анализа"""
    dimension: AnalysisDimension
    questions: List[str]
    criteria: List[str]
    red_flags: List[str]
    improvement_suggestions: List[str]

class DeepThinkingEngine:
    """Движок глубокого мышления и анализа"""
    
    def __init__(self):
        self._init_analysis_frameworks()
        self._init_thinking_patterns()
        self._init_quality_metrics()
        self._init_risk_assessment()
    
    def _init_analysis_frameworks(self):
        """Инициализация фреймворков анализа"""
        self.frameworks = {
            AnalysisDimension.FUNCTIONAL: AnalysisFramework(
                dimension=AnalysisDimension.FUNCTIONAL,
                questions=[
                    "Что именно должно делать это требование?",
                    "Какие входные данные принимает?",
                    "Какие выходные данные производит?",
                    "Какие исключительные ситуации обрабатывает?",
                    "Какие бизнес-правила применяются?",
                    "Как требование взаимодействует с другими?",
                    "Какие сценарии использования покрывает?",
                    "Какие ограничения и предварительные условия?"
                ],
                criteria=[
                    "Ясность и однозначность описания",
                    "Полнота покрытия всех сценариев",
                    "Согласованность с другими требованиями",
                    "Тестируемость и проверяемость",
                    "Реализуемость в рамках архитектуры"
                ],
                red_flags=[
                    "Неопределенные формулировки ('как-то', 'где-то', 'примерно')",
                    "Отсутствие граничных условий",
                    "Конфликты с другими требованиями",
                    "Невозможность тестирования",
                    "Техническая нереализуемость"
                ],
                improvement_suggestions=[
                    "Добавить конкретные метрики и измерения",
                    "Уточнить граничные условия",
                    "Добавить примеры использования",
                    "Определить критерии приемки",
                    "Указать зависимости от других требований"
                ]
            ),
            
            AnalysisDimension.TECHNICAL: AnalysisFramework(
                dimension=AnalysisDimension.TECHNICAL,
                questions=[
                    "Какие технологии нужны для реализации?",
                    "Какие API и интерфейсы требуются?",
                    "Какие данные нужно хранить и обрабатывать?",
                    "Какие производительные характеристики нужны?",
                    "Какие ограничения безопасности?",
                    "Как обеспечить масштабируемость?",
                    "Какие интеграции с внешними системами?",
                    "Какие требования к развертыванию?"
                ],
                criteria=[
                    "Техническая реализуемость",
                    "Соответствие архитектурным принципам",
                    "Производительность и масштабируемость",
                    "Безопасность и защита данных",
                    "Интегрируемость с существующими системами"
                ],
                red_flags=[
                    "Использование устаревших технологий",
                    "Отсутствие требований к производительности",
                    "Неопределенные требования к безопасности",
                    "Сложные зависимости от внешних систем",
                    "Недостижимые технические характеристики"
                ],
                improvement_suggestions=[
                    "Добавить технические спецификации",
                    "Указать требования к производительности",
                    "Определить требования к безопасности",
                    "Добавить план интеграции",
                    "Уточнить требования к развертыванию"
                ]
            ),
            
            AnalysisDimension.BUSINESS: AnalysisFramework(
                dimension=AnalysisDimension.BUSINESS,
                questions=[
                    "Какая бизнес-ценность от этого требования?",
                    "Какие бизнес-процессы затрагиваются?",
                    "Какие стейкхолдеры заинтересованы?",
                    "Как это влияет на пользователей?",
                    "Какие метрики успеха?",
                    "Как это связано с бизнес-целями?",
                    "Какие альтернативные решения?",
                    "Какой ROI от реализации?"
                ],
                criteria=[
                    "Ясность бизнес-ценности",
                    "Выравнивание с бизнес-целями",
                    "Понятность для стейкхолдеров",
                    "Измеримость результатов",
                    "Обоснованность инвестиций"
                ],
                red_flags=[
                    "Неясная бизнес-ценность",
                    "Отсутствие связи с бизнес-целями",
                    "Высокая стоимость при низкой ценности",
                    "Негативное влияние на пользователей",
                    "Отсутствие метрик успеха"
                ],
                improvement_suggestions=[
                    "Добавить описание бизнес-ценности",
                    "Связать с конкретными бизнес-целями",
                    "Определить метрики успеха",
                    "Добавить анализ ROI",
                    "Уточнить влияние на пользователей"
                ]
            ),
            
            AnalysisDimension.RISK: AnalysisFramework(
                dimension=AnalysisDimension.RISK,
                questions=[
                    "Какие риски реализации?",
                    "Какие технические риски?",
                    "Какие бизнес-риски?",
                    "Какие зависимости и их риски?",
                    "Что может пойти не так?",
                    "Какие альтернативные планы?",
                    "Как минимизировать риски?",
                    "Какие early warning signs?"
                ],
                criteria=[
                    "Идентификация всех значимых рисков",
                    "Оценка вероятности и воздействия",
                    "Планы по снижению рисков",
                    "Альтернативные сценарии",
                    "Мониторинг и контроль"
                ],
                red_flags=[
                    "Игнорирование рисков",
                    "Высокие риски без планов митигации",
                    "Сложные зависимости",
                    "Отсутствие альтернативных планов",
                    "Неопределенность в реализации"
                ],
                improvement_suggestions=[
                    "Добавить анализ рисков",
                    "Определить планы митигации",
                    "Указать альтернативные решения",
                    "Добавить критерии мониторинга",
                    "Уточнить зависимости и их риски"
                ]
            ),
            
            AnalysisDimension.QUALITY: AnalysisFramework(
                dimension=AnalysisDimension.QUALITY,
                questions=[
                    "Какие критерии качества?",
                    "Как измерить качество?",
                    "Какие метрики использовать?",
                    "Как обеспечить тестируемость?",
                    "Какие стандарты соблюдать?",
                    "Как валидировать результат?",
                    "Какие критерии приемки?",
                    "Как обеспечить поддержку?"
                ],
                criteria=[
                    "Определенность критериев качества",
                    "Измеримость характеристик",
                    "Тестируемость требований",
                    "Соответствие стандартам",
                    "Поддерживаемость решения"
                ],
                red_flags=[
                    "Неопределенные критерии качества",
                    "Невозможность измерения",
                    "Сложность тестирования",
                    "Несоответствие стандартам",
                    "Высокая сложность поддержки"
                ],
                improvement_suggestions=[
                    "Добавить конкретные критерии качества",
                    "Определить метрики измерения",
                    "Упростить тестирование",
                    "Указать стандарты соответствия",
                    "Добавить требования к поддержке"
                ]
            ),
            
            AnalysisDimension.USER_EXPERIENCE: AnalysisFramework(
                dimension=AnalysisDimension.USER_EXPERIENCE,
                questions=[
                    "Как это влияет на пользователей?",
                    "Какие пользовательские сценарии?",
                    "Как обеспечить удобство использования?",
                    "Какие требования к доступности?",
                    "Как обеспечить интуитивность?",
                    "Какие требования к производительности UX?",
                    "Как обеспечить обратную связь?",
                    "Какие требования к обучению?"
                ],
                criteria=[
                    "Фокус на пользователях",
                    "Удобство использования",
                    "Доступность для всех пользователей",
                    "Интуитивность интерфейса",
                    "Быстрый отклик системы"
                ],
                red_flags=[
                    "Игнорирование пользователей",
                    "Сложность использования",
                    "Недоступность для части пользователей",
                    "Неинтуитивный интерфейс",
                    "Медленная работа системы"
                ],
                improvement_suggestions=[
                    "Добавить пользовательские сценарии",
                    "Упростить интерфейс",
                    "Обеспечить доступность",
                    "Добавить требования к UX",
                    "Улучшить производительность"
                ]
            )
        }
    
    def _init_thinking_patterns(self):
        """Инициализация паттернов мышления"""
        self.thinking_patterns = {
            ThinkingLevel.SURFACE: {
                "description": "Поверхностный анализ - базовое понимание",
                "depth": 1,
                "questions_per_dimension": 2,
                "focus": "Основные аспекты и очевидные проблемы"
            },
            ThinkingLevel.DETAILED: {
                "description": "Детальный анализ - углубленное рассмотрение",
                "depth": 2,
                "questions_per_dimension": 4,
                "focus": "Детали, связи, потенциальные проблемы"
            },
            ThinkingLevel.DEEP: {
                "description": "Глубокий анализ - системное мышление",
                "depth": 3,
                "questions_per_dimension": 6,
                "focus": "Системные связи, риски, альтернативы"
            },
            ThinkingLevel.EXPERT: {
                "description": "Экспертный анализ - профессиональная экспертиза",
                "depth": 4,
                "questions_per_dimension": 8,
                "focus": "Глубокие инсайты, экспертные рекомендации, стратегическое мышление"
            }
        }
    
    def _init_quality_metrics(self):
        """Инициализация метрик качества"""
        self.quality_metrics = {
            "clarity": {
                "description": "Ясность и понятность требования",
                "indicators": [
                    "Отсутствие двусмысленностей",
                    "Конкретные формулировки",
                    "Понятность для всех стейкхолдеров",
                    "Отсутствие технического жаргона"
                ],
                "score_weights": [0.3, 0.3, 0.2, 0.2]
            },
            "completeness": {
                "description": "Полнота требования",
                "indicators": [
                    "Покрытие всех сценариев",
                    "Учет граничных условий",
                    "Определение исключений",
                    "Указание зависимостей"
                ],
                "score_weights": [0.4, 0.3, 0.2, 0.1]
            },
            "consistency": {
                "description": "Согласованность с другими требованиями",
                "indicators": [
                    "Отсутствие конфликтов",
                    "Согласованность терминологии",
                    "Совместимость с архитектурой",
                    "Соответствие стандартам"
                ],
                "score_weights": [0.4, 0.2, 0.2, 0.2]
            },
            "testability": {
                "description": "Возможность тестирования",
                "indicators": [
                    "Четкие критерии приемки",
                    "Возможность автоматизации тестов",
                    "Измеримые результаты",
                    "Определенные входы и выходы"
                ],
                "score_weights": [0.4, 0.3, 0.2, 0.1]
            },
            "feasibility": {
                "description": "Реализуемость требования",
                "indicators": [
                    "Техническая реализуемость",
                    "Доступность ресурсов",
                    "Реалистичные сроки",
                    "Соответствие бюджету"
                ],
                "score_weights": [0.3, 0.3, 0.2, 0.2]
            }
        }
    
    def _init_risk_assessment(self):
        """Инициализация оценки рисков"""
        self.risk_categories = {
            "technical": {
                "description": "Технические риски",
                "examples": [
                    "Сложность реализации",
                    "Зависимости от внешних систем",
                    "Производительность",
                    "Безопасность",
                    "Интеграция"
                ]
            },
            "business": {
                "description": "Бизнес-риски",
                "examples": [
                    "Изменение требований",
                    "Конкуренция",
                    "Рыночные условия",
                    "Регулятивные изменения",
                    "Пользовательское принятие"
                ]
            },
            "resource": {
                "description": "Риски ресурсов",
                "examples": [
                    "Недостаток экспертизы",
                    "Ограниченный бюджет",
                    "Недоступность ключевых людей",
                    "Временные ограничения",
                    "Технические ограничения"
                ]
            },
            "operational": {
                "description": "Операционные риски",
                "examples": [
                    "Сбои в работе",
                    "Проблемы с развертыванием",
                    "Обучение пользователей",
                    "Поддержка и обслуживание",
                    "Мониторинг и контроль"
                ]
            }
        }
    
    def analyze_requirement(self, requirement_text: str, thinking_level: ThinkingLevel = ThinkingLevel.DEEP) -> Dict[str, Any]:
        """
        Проводит глубокий анализ требования
        """
        analysis_result = {
            "thinking_level": thinking_level.value,
            "dimensions": {},
            "overall_quality_score": 0,
            "risk_assessment": {},
            "improvement_recommendations": [],
            "critical_issues": [],
            "follow_up_questions": []
        }
        
        # Анализируем каждое измерение
        for dimension in AnalysisDimension:
            dimension_analysis = self._analyze_dimension(requirement_text, dimension, thinking_level)
            analysis_result["dimensions"][dimension.value] = dimension_analysis
        
        # Оцениваем общее качество
        analysis_result["overall_quality_score"] = self._calculate_quality_score(analysis_result["dimensions"])
        
        # Проводим оценку рисков
        analysis_result["risk_assessment"] = self._assess_risks(requirement_text)
        
        # Генерируем рекомендации
        analysis_result["improvement_recommendations"] = self._generate_improvement_recommendations(
            analysis_result["dimensions"], analysis_result["risk_assessment"]
        )
        
        # Выявляем критические проблемы
        analysis_result["critical_issues"] = self._identify_critical_issues(analysis_result)
        
        # Генерируем последующие вопросы
        analysis_result["follow_up_questions"] = self._generate_follow_up_questions(
            requirement_text, analysis_result
        )
        
        return analysis_result
    
    def _analyze_dimension(self, requirement_text: str, dimension: AnalysisDimension, 
                          thinking_level: ThinkingLevel) -> Dict[str, Any]:
        """Анализирует конкретное измерение"""
        framework = self.frameworks[dimension]
        pattern = self.thinking_patterns[thinking_level]
        
        # Выбираем вопросы в зависимости от уровня мышления
        questions_to_ask = framework.questions[:pattern["questions_per_dimension"]]
        
        # Анализируем по критериям
        criteria_scores = {}
        for criterion in framework.criteria:
            score = self._evaluate_criterion(requirement_text, criterion, dimension)
            criteria_scores[criterion] = score
        
        # Ищем красные флаги
        red_flags_found = []
        for red_flag in framework.red_flags:
            if self._check_red_flag(requirement_text, red_flag):
                red_flags_found.append(red_flag)
        
        # Генерируем предложения по улучшению
        improvements = []
        for suggestion in framework.improvement_suggestions:
            if self._needs_improvement(requirement_text, suggestion, dimension):
                improvements.append(suggestion)
        
        return {
            "dimension": dimension.value,
            "questions_analyzed": questions_to_ask,
            "criteria_scores": criteria_scores,
            "average_score": sum(criteria_scores.values()) / len(criteria_scores),
            "red_flags": red_flags_found,
            "improvements_needed": improvements,
            "analysis_depth": pattern["depth"]
        }
    
    def _evaluate_criterion(self, requirement_text: str, criterion: str, dimension: AnalysisDimension) -> float:
        """Оценивает критерий по шкале 0-1"""
        # Простая эвристическая оценка на основе ключевых слов
        text_lower = requirement_text.lower()
        
        # Определяем ключевые слова для каждого критерия
        criterion_keywords = {
            "Ясность и однозначность описания": ["четко", "точно", "конкретно", "определено"],
            "Полнота покрытия всех сценариев": ["все", "каждый", "любой", "сценарий", "случай"],
            "Согласованность с другими требованиями": ["согласовано", "связано", "зависит"],
            "Тестируемость и проверяемость": ["тест", "проверка", "критерий", "результат"],
            "Реализуемость в рамках архитектуры": ["реализуемо", "возможно", "технически"]
        }
        
        if criterion in criterion_keywords:
            keywords = criterion_keywords[criterion]
            matches = sum(1 for keyword in keywords if keyword in text_lower)
            return min(matches / len(keywords), 1.0)
        
        return 0.5  # Средняя оценка по умолчанию
    
    def _check_red_flag(self, requirement_text: str, red_flag: str) -> bool:
        """Проверяет наличие красного флага"""
        text_lower = requirement_text.lower()
        red_flag_lower = red_flag.lower()
        
        # Простая проверка на наличие ключевых слов из красного флага
        red_flag_keywords = red_flag_lower.split()
        return any(keyword in text_lower for keyword in red_flag_keywords if len(keyword) > 3)
    
    def _needs_improvement(self, requirement_text: str, improvement: str, dimension: AnalysisDimension) -> bool:
        """Определяет, нужно ли улучшение"""
        text_lower = requirement_text.lower()
        improvement_lower = improvement.lower()
        
        # Определяем ключевые слова, которые указывают на отсутствие улучшения
        missing_keywords = {
            "добавить конкретные метрики": ["метрика", "измерение", "количество", "число"],
            "уточнить граничные условия": ["граница", "предел", "максимум", "минимум"],
            "добавить примеры использования": ["пример", "например", "как в случае"],
            "определить критерии приемки": ["критерий приемки", "приемочный", "тест"]
        }
        
        for key, keywords in missing_keywords.items():
            if key in improvement_lower:
                return not any(keyword in text_lower for keyword in keywords)
        
        return True
    
    def _calculate_quality_score(self, dimensions: Dict[str, Any]) -> float:
        """Вычисляет общую оценку качества"""
        total_score = 0
        total_weight = 0
        
        # Веса для разных измерений
        dimension_weights = {
            "functional": 0.25,
            "technical": 0.20,
            "business": 0.20,
            "risk": 0.15,
            "quality": 0.10,
            "user_experience": 0.10
        }
        
        for dimension_name, dimension_analysis in dimensions.items():
            if dimension_name in dimension_weights:
                weight = dimension_weights[dimension_name]
                score = dimension_analysis.get("average_score", 0)
                total_score += score * weight
                total_weight += weight
        
        return total_score / total_weight if total_weight > 0 else 0
    
    def _assess_risks(self, requirement_text: str) -> Dict[str, Any]:
        """Оценивает риски"""
        risk_assessment = {
            "overall_risk_level": "medium",
            "risk_categories": {},
            "mitigation_suggestions": []
        }
        
        text_lower = requirement_text.lower()
        
        for category, category_info in self.risk_categories.items():
            risks_found = []
            for risk_example in category_info["examples"]:
                if any(word in text_lower for word in risk_example.lower().split()):
                    risks_found.append(risk_example)
            
            risk_assessment["risk_categories"][category] = {
                "description": category_info["description"],
                "risks_identified": risks_found,
                "risk_level": "high" if len(risks_found) > 2 else "medium" if len(risks_found) > 0 else "low"
            }
        
        # Определяем общий уровень риска
        high_risk_categories = sum(1 for cat in risk_assessment["risk_categories"].values() 
                                 if cat["risk_level"] == "high")
        if high_risk_categories > 1:
            risk_assessment["overall_risk_level"] = "high"
        elif high_risk_categories == 0:
            risk_assessment["overall_risk_level"] = "low"
        
        return risk_assessment
    
    def _generate_improvement_recommendations(self, dimensions: Dict[str, Any], 
                                            risk_assessment: Dict[str, Any]) -> List[str]:
        """Генерирует рекомендации по улучшению"""
        recommendations = []
        
        # Рекомендации на основе анализа измерений
        for dimension_name, dimension_analysis in dimensions.items():
            if dimension_analysis.get("average_score", 1) < 0.6:
                recommendations.append(f"Улучшить {dimension_name} аспекты требования")
        
        # Рекомендации на основе рисков
        if risk_assessment["overall_risk_level"] == "high":
            recommendations.append("Разработать план снижения рисков")
        
        for category, category_info in risk_assessment["risk_categories"].items():
            if category_info["risk_level"] == "high":
                recommendations.append(f"Обратить особое внимание на {category} риски")
        
        return recommendations
    
    def _identify_critical_issues(self, analysis_result: Dict[str, Any]) -> List[str]:
        """Выявляет критические проблемы"""
        critical_issues = []
        
        # Низкая общая оценка качества
        if analysis_result["overall_quality_score"] < 0.4:
            critical_issues.append("Критически низкое качество требования")
        
        # Высокие риски
        if analysis_result["risk_assessment"]["overall_risk_level"] == "high":
            critical_issues.append("Высокие риски реализации")
        
        # Множественные красные флаги
        total_red_flags = sum(len(dim.get("red_flags", [])) 
                            for dim in analysis_result["dimensions"].values())
        if total_red_flags > 3:
            critical_issues.append("Множественные проблемы в требовании")
        
        return critical_issues
    
    def _generate_follow_up_questions(self, requirement_text: str, 
                                    analysis_result: Dict[str, Any]) -> List[str]:
        """Генерирует последующие вопросы для углубления анализа"""
        questions = []
        
        # Вопросы на основе низких оценок
        for dimension_name, dimension_analysis in analysis_result["dimensions"].items():
            if dimension_analysis.get("average_score", 1) < 0.6:
                questions.append(f"Как можно улучшить {dimension_name} аспекты этого требования?")
        
        # Вопросы на основе рисков
        if analysis_result["risk_assessment"]["overall_risk_level"] == "high":
            questions.append("Какие меры можно предпринять для снижения рисков?")
        
        # Вопросы на основе красных флагов
        for dimension_name, dimension_analysis in analysis_result["dimensions"].items():
            red_flags = dimension_analysis.get("red_flags", [])
            if red_flags:
                questions.append(f"Как решить проблемы в {dimension_name} измерении?")
        
        return questions[:5]  # Максимум 5 вопросов

# Глобальный экземпляр
deep_thinking_engine = DeepThinkingEngine()
