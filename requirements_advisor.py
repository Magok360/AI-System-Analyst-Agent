"""
Система советов и рекомендаций по улучшению требований
Предоставляет экспертные советы по разработке и улучшению требований
"""

import json
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import re

class AdviceCategory(Enum):
    CLARITY = "clarity"           # Ясность и понятность
    COMPLETENESS = "completeness"  # Полнота
    CONSISTENCY = "consistency"    # Согласованность
    TESTABILITY = "testability"    # Тестируемость
    FEASIBILITY = "feasibility"    # Реализуемость
    BUSINESS_VALUE = "business_value"  # Бизнес-ценность
    TECHNICAL_QUALITY = "technical_quality"  # Техническое качество
    RISK_MANAGEMENT = "risk_management"  # Управление рисками

class AdvicePriority(Enum):
    CRITICAL = "critical"         # Критический приоритет
    HIGH = "high"                # Высокий приоритет
    MEDIUM = "medium"            # Средний приоритет
    LOW = "low"                  # Низкий приоритет

@dataclass
class RequirementAdvice:
    """Совет по улучшению требования"""
    category: AdviceCategory
    priority: AdvicePriority
    title: str
    description: str
    specific_suggestion: str
    example: Optional[str] = None
    rationale: str = ""
    implementation_effort: str = "low"  # low, medium, high
    business_impact: str = "medium"     # low, medium, high

class RequirementsAdvisor:
    """Советник по требованиям - экспертная система рекомендаций"""
    
    def __init__(self):
        self._init_advice_templates()
        self._init_quality_patterns()
        self._init_improvement_strategies()
        self._init_best_practices()
    
    def _init_advice_templates(self):
        """Инициализация шаблонов советов"""
        self.advice_templates = {
            AdviceCategory.CLARITY: [
                {
                    "pattern": r"(как-то|где-то|примерно|возможно|может быть)",
                    "priority": AdvicePriority.HIGH,
                    "title": "Неопределенные формулировки",
                    "description": "В требовании используются неопределенные слова",
                    "suggestion": "Замените неопределенные слова на конкретные значения",
                    "example": "Вместо 'как-то быстро' используйте 'в течение 3 секунд'",
                    "rationale": "Неопределенные формулировки приводят к разному пониманию требования"
                },
                {
                    "pattern": r"(пользователь|клиент|система)(?!\s+(?:может|должен|будет))",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Отсутствие четкого субъекта действия",
                    "description": "Не указано, кто выполняет действие",
                    "suggestion": "Четко укажите, кто выполняет каждое действие",
                    "example": "Вместо 'система обрабатывает' используйте 'система должна обрабатывать'",
                    "rationale": "Четкий субъект действия улучшает понимание требования"
                }
            ],
            
            AdviceCategory.COMPLETENESS: [
                {
                    "pattern": r"(?!.*(?:если|когда|в случае|при условии)).*(?:должен|может|будет)",
                    "priority": AdvicePriority.HIGH,
                    "title": "Отсутствие условий и исключений",
                    "description": "Не указаны условия выполнения требования",
                    "suggestion": "Добавьте условия и исключения",
                    "example": "Добавьте: 'Если пользователь не авторизован, система должна...'",
                    "rationale": "Условия и исключения предотвращают неоднозначность"
                },
                {
                    "pattern": r"(?!.*(?:вход|входные|input|данные)).*(?:обрабатывает|анализирует|проверяет)",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Не указаны входные данные",
                    "description": "Не описаны входные данные для обработки",
                    "suggestion": "Укажите формат и структуру входных данных",
                    "example": "Добавьте: 'Входные данные: JSON с полями name, email, phone'",
                    "rationale": "Описание входных данных улучшает понимание требования"
                }
            ],
            
            AdviceCategory.CONSISTENCY: [
                {
                    "pattern": r"(пользователь|клиент|юзер|user)",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Непоследовательная терминология",
                    "description": "Используются разные термины для одного понятия",
                    "suggestion": "Используйте единую терминологию во всех требованиях",
                    "example": "Выберите один термин: 'пользователь' или 'клиент'",
                    "rationale": "Единая терминология улучшает понимание и снижает ошибки"
                },
                {
                    "pattern": r"(система|приложение|платформа|сервис)",
                    "priority": AdvicePriority.LOW,
                    "title": "Неконсистентное именование системы",
                    "description": "Система называется по-разному в разных требованиях",
                    "suggestion": "Используйте единое название системы",
                    "example": "Выберите одно название: 'система управления' или 'платформа CRM'",
                    "rationale": "Единое именование системы улучшает читаемость требований"
                }
            ],
            
            AdviceCategory.TESTABILITY: [
                {
                    "pattern": r"(?!.*(?:критерий|тест|проверка|валидация)).*(?:должен|может|будет)",
                    "priority": AdvicePriority.HIGH,
                    "title": "Отсутствие критериев приемки",
                    "description": "Не указано, как проверить выполнение требования",
                    "suggestion": "Добавьте четкие критерии приемки",
                    "example": "Добавьте: 'Критерий приемки: система отвечает в течение 3 секунд в 95% случаев'",
                    "rationale": "Критерии приемки позволяют проверить выполнение требования"
                },
                {
                    "pattern": r"(?!.*(?:результат|выход|output|ответ)).*(?:обрабатывает|вычисляет|анализирует)",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Не указан ожидаемый результат",
                    "description": "Не описано, что должно получиться в результате",
                    "suggestion": "Укажите ожидаемый результат или выходные данные",
                    "example": "Добавьте: 'Результат: JSON с полями status, message, data'",
                    "rationale": "Описание результата необходимо для тестирования"
                }
            ],
            
            AdviceCategory.FEASIBILITY: [
                {
                    "pattern": r"(мгновенно|сразу|немедленно|в реальном времени)(?!\s+(?:в течение|за|до))",
                    "priority": AdvicePriority.HIGH,
                    "title": "Нереалистичные временные требования",
                    "description": "Указаны нереалистичные временные ограничения",
                    "suggestion": "Укажите реалистичные временные ограничения",
                    "example": "Вместо 'мгновенно' используйте 'в течение 1 секунды'",
                    "rationale": "Реалистичные временные требования обеспечивают выполнимость"
                },
                {
                    "pattern": r"(все|любой|каждый|любые)(?!\s+(?:пользователь|файл|запрос))",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Слишком широкие требования",
                    "description": "Требование слишком широкое и может быть невыполнимым",
                    "suggestion": "Ограничьте область применения требования",
                    "example": "Вместо 'все файлы' укажите 'файлы размером до 100 МБ'",
                    "rationale": "Ограниченные требования легче реализовать и тестировать"
                }
            ],
            
            AdviceCategory.BUSINESS_VALUE: [
                {
                    "pattern": r"(?!.*(?:бизнес|ценность|польза|выгода|roi)).*(?:функция|возможность|фича)",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Отсутствие обоснования бизнес-ценности",
                    "description": "Не указано, зачем нужно это требование",
                    "suggestion": "Добавьте обоснование бизнес-ценности",
                    "example": "Добавьте: 'Цель: увеличить конверсию на 15%'",
                    "rationale": "Бизнес-обоснование помогает приоритизировать требования"
                },
                {
                    "pattern": r"(?!.*(?:метрика|kpi|показатель|измерение)).*(?:улучшить|повысить|сократить)",
                    "priority": AdvicePriority.LOW,
                    "title": "Отсутствие измеримых результатов",
                    "description": "Не указано, как измерить улучшение",
                    "suggestion": "Добавьте измеримые показатели",
                    "example": "Добавьте: 'Ожидаемый результат: сокращение времени на 30%'",
                    "rationale": "Измеримые результаты позволяют оценить успех"
                }
            ],
            
            AdviceCategory.TECHNICAL_QUALITY: [
                {
                    "pattern": r"(?!.*(?:api|интерфейс|endpoint)).*(?:интегрирует|подключает|связывает)",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Не указаны технические детали интеграции",
                    "description": "Не описано, как будет происходить интеграция",
                    "suggestion": "Добавьте технические детали интеграции",
                    "example": "Добавьте: 'Интеграция через REST API с аутентификацией OAuth 2.0'",
                    "rationale": "Технические детали необходимы для реализации"
                },
                {
                    "pattern": r"(?!.*(?:безопасность|защита|шифрование|аутентификация)).*(?:данные|информация|персональные)",
                    "priority": AdvicePriority.HIGH,
                    "title": "Отсутствие требований безопасности",
                    "description": "Не указаны требования по безопасности данных",
                    "suggestion": "Добавьте требования по безопасности",
                    "example": "Добавьте: 'Данные должны шифроваться по стандарту AES-256'",
                    "rationale": "Безопасность данных критически важна"
                }
            ],
            
            AdviceCategory.RISK_MANAGEMENT: [
                {
                    "pattern": r"(?!.*(?:риск|проблема|ошибка|исключение|fallback)).*(?:зависит|требует|нуждается)",
                    "priority": AdvicePriority.MEDIUM,
                    "title": "Не учтены риски зависимостей",
                    "description": "Не указаны риски и планы на случай сбоев",
                    "suggestion": "Добавьте анализ рисков и планы митигации",
                    "example": "Добавьте: 'При недоступности внешнего сервиса система должна...'",
                    "rationale": "Учет рисков предотвращает проблемы в продакшене"
                },
                {
                    "pattern": r"(?!.*(?:альтернатива|резерв|backup|запасной)).*(?:использует|применяет|основан)",
                    "priority": AdvicePriority.LOW,
                    "title": "Отсутствие альтернативных решений",
                    "description": "Не предусмотрены альтернативные способы решения",
                    "suggestion": "Добавьте альтернативные решения",
                    "example": "Добавьте: 'Альтернативное решение: использование локального кэша'",
                    "rationale": "Альтернативные решения повышают надежность"
                }
            ]
        }
    
    def _init_quality_patterns(self):
        """Инициализация паттернов качества"""
        self.quality_patterns = {
            "good_practices": [
                r"должен\s+(?:быть|иметь|поддерживать|обеспечивать)",
                r"критерий\s+приемки",
                r"в\s+случае\s+(?:ошибки|сбоя|недоступности)",
                r"при\s+условии",
                r"если\s+(?:пользователь|система|данные)"
            ],
            "warning_signs": [
                r"(как-то|где-то|примерно|возможно|может быть)",
                r"(все|любой|каждый|всегда|никогда)",
                r"(мгновенно|сразу|немедленно)(?!\s+в\s+течение)",
                r"(должен|может|будет)(?!\s+(?:быть|иметь|поддерживать))",
                r"(?!.*(?:критерий|тест|проверка)).*(?:должен|может|будет)"
            ]
        }
    
    def _init_improvement_strategies(self):
        """Инициализация стратегий улучшения"""
        self.improvement_strategies = {
            "clarity_improvements": [
                "Используйте активный залог вместо пассивного",
                "Замените неопределенные слова на конкретные значения",
                "Добавьте примеры для сложных концепций",
                "Используйте единую терминологию",
                "Разбивайте сложные предложения на простые"
            ],
            "completeness_improvements": [
                "Добавьте условия и исключения",
                "Укажите входные и выходные данные",
                "Добавьте граничные условия",
                "Укажите зависимости от других требований",
                "Добавьте примеры использования"
            ],
            "testability_improvements": [
                "Добавьте четкие критерии приемки",
                "Укажите измеримые результаты",
                "Добавьте тестовые сценарии",
                "Укажите ожидаемые результаты",
                "Добавьте критерии валидации"
            ],
            "business_value_improvements": [
                "Добавьте обоснование бизнес-ценности",
                "Укажите измеримые показатели успеха",
                "Свяжите с бизнес-целями",
                "Оцените влияние на пользователей",
                "Добавьте анализ ROI"
            ]
        }
    
    def _init_best_practices(self):
        """Инициализация лучших практик"""
        self.best_practices = {
            "requirement_structure": [
                "ID требования (уникальный)",
                "Название (краткое и описательное)",
                "Описание (подробное и ясное)",
                "Критерии приемки (измеримые)",
                "Приоритет (High/Medium/Low)",
                "Зависимости (связи с другими требованиями)",
                "Стейкхолдеры (заинтересованные стороны)"
            ],
            "writing_guidelines": [
                "Используйте простые и понятные предложения",
                "Один глагол на предложение",
                "Избегайте отрицательных формулировок",
                "Используйте единую терминологию",
                "Добавляйте примеры для сложных концепций"
            ],
            "quality_checklist": [
                "Ясность: понятно ли требование?",
                "Полнота: покрыты ли все сценарии?",
                "Согласованность: нет ли конфликтов?",
                "Тестируемость: можно ли проверить?",
                "Реализуемость: возможно ли выполнить?",
                "Бизнес-ценность: зачем это нужно?"
            ]
        }
    
    def analyze_requirement(self, requirement_text: str) -> List[RequirementAdvice]:
        """
        Анализирует требование и генерирует советы по улучшению
        
        Args:
            requirement_text: Текст требования для анализа
            
        Returns:
            Список советов по улучшению
        """
        advice_list = []
        text_lower = requirement_text.lower()
        
        # Анализируем каждую категорию
        for category, templates in self.advice_templates.items():
            for template in templates:
                pattern = template["pattern"]
                if re.search(pattern, text_lower):
                    advice = RequirementAdvice(
                        category=category,
                        priority=template["priority"],
                        title=template["title"],
                        description=template["description"],
                        specific_suggestion=template["suggestion"],
                        example=template.get("example"),
                        rationale=template.get("rationale", ""),
                        implementation_effort=self._estimate_effort(template["suggestion"]),
                        business_impact=self._estimate_business_impact(category)
                    )
                    advice_list.append(advice)
        
        # Сортируем по приоритету
        priority_order = {
            AdvicePriority.CRITICAL: 0,
            AdvicePriority.HIGH: 1,
            AdvicePriority.MEDIUM: 2,
            AdvicePriority.LOW: 3
        }
        
        advice_list.sort(key=lambda x: priority_order[x.priority])
        
        return advice_list
    
    def _estimate_effort(self, suggestion: str) -> str:
        """Оценивает сложность реализации предложения"""
        suggestion_lower = suggestion.lower()
        
        if any(word in suggestion_lower for word in ["замените", "выберите", "используйте"]):
            return "low"
        elif any(word in suggestion_lower for word in ["добавьте", "укажите", "опишите"]):
            return "medium"
        elif any(word in suggestion_lower for word in ["разработайте", "создайте", "реализуйте"]):
            return "high"
        else:
            return "medium"
    
    def _estimate_business_impact(self, category: AdviceCategory) -> str:
        """Оценивает влияние на бизнес"""
        high_impact_categories = [
            AdviceCategory.CLARITY,
            AdviceCategory.TESTABILITY,
            AdviceCategory.FEASIBILITY,
            AdviceCategory.TECHNICAL_QUALITY
        ]
        
        if category in high_impact_categories:
            return "high"
        elif category in [AdviceCategory.BUSINESS_VALUE, AdviceCategory.RISK_MANAGEMENT]:
            return "medium"
        else:
            return "low"
    
    def generate_improvement_plan(self, advice_list: List[RequirementAdvice]) -> Dict[str, Any]:
        """
        Генерирует план улучшения на основе советов
        
        Args:
            advice_list: Список советов
            
        Returns:
            План улучшения
        """
        # Группируем советы по категориям
        grouped_advice = {}
        for advice in advice_list:
            if advice.category not in grouped_advice:
                grouped_advice[advice.category] = []
            grouped_advice[advice.category].append(advice)
        
        # Создаем план улучшения
        improvement_plan = {
            "total_advice_count": len(advice_list),
            "critical_issues": [advice for advice in advice_list if advice.priority == AdvicePriority.CRITICAL],
            "high_priority_issues": [advice for advice in advice_list if advice.priority == AdvicePriority.HIGH],
            "categories": {},
            "implementation_order": [],
            "estimated_effort": self._calculate_total_effort(advice_list)
        }
        
        # Анализируем каждую категорию
        for category, advice_list in grouped_advice.items():
            improvement_plan["categories"][category.value] = {
                "advice_count": len(advice_list),
                "priority_distribution": self._analyze_priority_distribution(advice_list),
                "specific_advice": [
                    {
                        "title": advice.title,
                        "suggestion": advice.specific_suggestion,
                        "priority": advice.priority.value,
                        "effort": advice.implementation_effort
                    }
                    for advice in advice_list
                ]
            }
        
        # Определяем порядок реализации
        improvement_plan["implementation_order"] = self._determine_implementation_order(advice_list)
        
        return improvement_plan
    
    def _calculate_total_effort(self, advice_list: List[RequirementAdvice]) -> Dict[str, int]:
        """Вычисляет общие усилия по реализации"""
        effort_count = {"low": 0, "medium": 0, "high": 0}
        
        for advice in advice_list:
            effort_count[advice.implementation_effort] += 1
        
        return effort_count
    
    def _analyze_priority_distribution(self, advice_list: List[RequirementAdvice]) -> Dict[str, int]:
        """Анализирует распределение приоритетов в категории"""
        priority_count = {"critical": 0, "high": 0, "medium": 0, "low": 0}
        
        for advice in advice_list:
            priority_count[advice.priority.value] += 1
        
        return priority_count
    
    def _determine_implementation_order(self, advice_list: List[RequirementAdvice]) -> List[str]:
        """Определяет порядок реализации улучшений"""
        # Сначала критические, потом по приоритету
        critical_advice = [advice for advice in advice_list if advice.priority == AdvicePriority.CRITICAL]
        high_advice = [advice for advice in advice_list if advice.priority == AdvicePriority.HIGH]
        medium_advice = [advice for advice in advice_list if advice.priority == AdvicePriority.MEDIUM]
        low_advice = [advice for advice in advice_list if advice.priority == AdvicePriority.LOW]
        
        # Сортируем по усилию (сначала простые)
        def sort_by_effort(advice_list):
            effort_order = {"low": 0, "medium": 1, "high": 2}
            return sorted(advice_list, key=lambda x: effort_order[x.implementation_effort])
        
        ordered_advice = []
        ordered_advice.extend(sort_by_effort(critical_advice))
        ordered_advice.extend(sort_by_effort(high_advice))
        ordered_advice.extend(sort_by_effort(medium_advice))
        ordered_advice.extend(sort_by_effort(low_advice))
        
        return [advice.title for advice in ordered_advice]
    
    def get_best_practices_guide(self) -> Dict[str, Any]:
        """Возвращает руководство по лучшим практикам"""
        return {
            "requirement_structure": self.best_practices["requirement_structure"],
            "writing_guidelines": self.best_practices["writing_guidelines"],
            "quality_checklist": self.best_practices["quality_checklist"],
            "improvement_strategies": self.improvement_strategies
        }
    
    def generate_requirement_template(self, requirement_type: str = "functional") -> str:
        """
        Генерирует шаблон для типа требования
        
        Args:
            requirement_type: Тип требования (functional, non-functional, business)
            
        Returns:
            Шаблон требования
        """
        templates = {
            "functional": """
ID: REQ-{number}
Название: {title}
Описание: {description}

Критерии приемки:
- Критерий 1: {specific_measurable_criteria}
- Критерий 2: {specific_measurable_criteria}

Условия:
- При условии: {condition}
- В случае ошибки: {error_handling}

Приоритет: {priority}
Стейкхолдеры: {stakeholders}
Зависимости: {dependencies}
""",
            "non-functional": """
ID: NFR-{number}
Название: {title}
Описание: {description}

Метрики:
- Производительность: {performance_metrics}
- Надежность: {reliability_metrics}
- Безопасность: {security_requirements}

Критерии приемки:
- Критерий 1: {specific_measurable_criteria}
- Критерий 2: {specific_measurable_criteria}

Приоритет: {priority}
Стейкхолдеры: {stakeholders}
""",
            "business": """
ID: BR-{number}
Название: {title}
Описание: {description}

Бизнес-цель: {business_goal}
Бизнес-ценность: {business_value}
Ожидаемый результат: {expected_outcome}

Измеримые показатели:
- KPI 1: {kpi_1}
- KPI 2: {kpi_2}

Приоритет: {priority}
Стейкхолдеры: {stakeholders}
Владелец: {owner}
"""
        }
        
        return templates.get(requirement_type, templates["functional"])

# Глобальный экземпляр советника
requirements_advisor = RequirementsAdvisor()
