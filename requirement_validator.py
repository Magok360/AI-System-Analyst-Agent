"""
Система валидации и оценки адекватности требований
Определяет, подходит ли требование для разработки и развития
"""

import json
import re
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum

class ValidationSeverity(Enum):
    CRITICAL = "critical"     # Критическая проблема - требование неприемлемо
    HIGH = "high"            # Высокая проблема - требует серьезной доработки
    MEDIUM = "medium"        # Средняя проблема - можно улучшить
    LOW = "low"             # Низкая проблема - минорные улучшения
    INFO = "info"           # Информация - требование в порядке

class RequirementType(Enum):
    FUNCTIONAL = "functional"        # Функциональное требование
    NON_FUNCTIONAL = "non_functional"  # Нефункциональное требование
    BUSINESS = "business"            # Бизнес-требование
    TECHNICAL = "technical"          # Техническое требование
    SECURITY = "security"            # Требование безопасности
    PERFORMANCE = "performance"      # Требование производительности
    USABILITY = "usability"          # Требование удобства использования

@dataclass
class ValidationIssue:
    """Проблема валидации требования"""
    severity: ValidationSeverity
    category: str
    title: str
    description: str
    suggestion: str
    example: Optional[str] = None
    confidence: float = 1.0  # Уверенность в проблеме (0-1)

@dataclass
class ValidationResult:
    """Результат валидации требования"""
    is_valid: bool
    overall_score: float  # 0-1, где 1 = идеальное требование
    requirement_type: RequirementType
    issues: List[ValidationIssue]
    strengths: List[str]
    recommendations: List[str]
    should_develop: bool  # Стоит ли развивать требование
    development_priority: str  # high, medium, low, none

class RequirementValidator:
    """Валидатор требований - определяет адекватность и пригодность"""
    
    def __init__(self):
        self._init_absurdity_patterns()
        self._init_business_logic_patterns()
        self._init_technical_feasibility_patterns()
        self._init_common_issues()
        self._init_quality_indicators()
    
    def _init_absurdity_patterns(self):
        """Паттерны абсурдных или неподходящих требований"""
        self.absurdity_patterns = [
            {
                "pattern": r"(отрыжк|пукани|икот|чихани|кашел)",
                "severity": ValidationSeverity.CRITICAL,
                "category": "absurd_biological",
                "title": "Биологическая функция не может быть требованием системы",
                "description": "Требование касается биологических процессов, которые не могут контролироваться программной системой",
                "suggestion": "Пересмотрите требование - возможно, имелось в виду что-то другое",
                "example": "Вместо 'отрыжка 1 раз в час' возможно 'уведомление о приеме пищи каждые 4 часа'"
            },
            {
                "pattern": r"(думать|мыслить|чувствовать|любить|ненавидеть|мечтать)",
                "severity": ValidationSeverity.CRITICAL,
                "category": "absurd_emotional",
                "title": "Эмоциональные или когнитивные процессы не реализуемы",
                "description": "Требование касается эмоций или мышления, которые не могут быть программно реализованы",
                "suggestion": "Переформулируйте требование в терминах конкретных действий или поведения системы",
                "example": "Вместо 'система должна любить пользователей' используйте 'система должна предоставлять персонализированный опыт'"
            },
            {
                "pattern": r"(создать|произвести|изготовить|сделать)\s+(?:материал|предмет|вещь|объект)(?!\s+(?:в|на|для))",
                "severity": ValidationSeverity.HIGH,
                "category": "absurd_physical",
                "title": "Физическое создание объектов не является задачей ПО",
                "description": "Требование касается физического создания материальных объектов",
                "suggestion": "Переформулируйте в терминах информационных процессов или заказов",
                "example": "Вместо 'создать автомобиль' используйте 'принять заказ на автомобиль'"
            },
            {
                "pattern": r"(управлять|контролировать|изменять)\s+(?:погодой|климатом|землетрясением|приливом)",
                "severity": ValidationSeverity.CRITICAL,
                "category": "absurd_natural",
                "title": "Управление природными явлениями нереально",
                "description": "Требование касается управления природными явлениями, что технически невозможно",
                "suggestion": "Переформулируйте в терминах мониторинга или уведомлений",
                "example": "Вместо 'управлять погодой' используйте 'предоставлять прогноз погоды'"
            },
            {
                "pattern": r"(читать мысли|предсказывать будущее|видеть прошлое|телепортировать)",
                "severity": ValidationSeverity.CRITICAL,
                "category": "absurd_impossible",
                "title": "Невозможные с научной точки зрения функции",
                "description": "Требование касается функций, которые противоречат законам физики",
                "suggestion": "Пересмотрите требование - возможно, имеется в виду аналитика или прогнозирование",
                "example": "Вместо 'читать мысли' используйте 'анализировать поведение пользователя'"
            }
        ]
    
    def _init_business_logic_patterns(self):
        """Паттерны для проверки бизнес-логики"""
        self.business_logic_patterns = [
            {
                "pattern": r"(всегда|никогда|все|каждый|любой)(?!\s+(?:пользователь|файл|запрос))",
                "severity": ValidationSeverity.HIGH,
                "category": "business_logic",
                "title": "Слишком абсолютные требования",
                "description": "Использование абсолютных терминов может быть нереалистичным",
                "suggestion": "Добавьте исключения или ограничения",
                "example": "Вместо 'всегда работает' используйте 'работает в 99.9% случаев'"
            },
            {
                "pattern": r"(бесплатно|без ограничений|неограниченно)(?!\s+(?:для|в|на))",
                "severity": ValidationSeverity.MEDIUM,
                "category": "business_logic",
                "title": "Неограниченные ресурсы нереалистичны",
                "description": "Требование не учитывает ограничения ресурсов",
                "suggestion": "Добавьте разумные ограничения",
                "example": "Вместо 'бесплатно' укажите 'до 1000 запросов в месяц'"
            },
            {
                "pattern": r"(мгновенно|сразу|немедленно)(?!\s+(?:в течение|за|до))",
                "severity": ValidationSeverity.MEDIUM,
                "category": "business_logic",
                "title": "Нереалистичные временные требования",
                "description": "Мгновенная обработка технически невозможна",
                "suggestion": "Укажите реалистичные временные рамки",
                "example": "Вместо 'мгновенно' используйте 'в течение 1 секунды'"
            }
        ]
    
    def _init_technical_feasibility_patterns(self):
        """Паттерны для проверки технической реализуемости"""
        self.technical_feasibility_patterns = [
            {
                "pattern": r"(?!.*(?:api|интерфейс|протокол|стандарт)).*(?:интегрирует|подключает|связывает)\s+(?:с|к)",
                "severity": ValidationSeverity.HIGH,
                "category": "technical_feasibility",
                "title": "Не указаны технические детали интеграции",
                "description": "Не описано, как будет происходить интеграция",
                "suggestion": "Добавьте технические детали интеграции",
                "example": "Добавьте: 'через REST API с аутентификацией OAuth 2.0'"
            },
            {
                "pattern": r"(?!.*(?:база данных|хранилище|storage|database)).*(?:сохраняет|хранит|запоминает)\s+(?:данные|информацию)",
                "severity": ValidationSeverity.MEDIUM,
                "category": "technical_feasibility",
                "title": "Не указано, где хранятся данные",
                "description": "Не описано техническое решение для хранения",
                "suggestion": "Укажите решение для хранения данных",
                "example": "Добавьте: 'в PostgreSQL базе данных'"
            },
            {
                "pattern": r"(?!.*(?:алгоритм|метод|способ|подход)).*(?:анализирует|обрабатывает|вычисляет)\s+(?:данные|информацию)",
                "severity": ValidationSeverity.MEDIUM,
                "category": "technical_feasibility",
                "title": "Не указан способ обработки данных",
                "description": "Не описано, как будет происходить обработка",
                "suggestion": "Добавьте описание алгоритма или метода",
                "example": "Добавьте: 'используя машинное обучение'"
            }
        ]
    
    def _init_common_issues(self):
        """Общие проблемы в требованиях"""
        self.common_issues = [
            {
                "pattern": r"(как-то|где-то|примерно|возможно|может быть)",
                "severity": ValidationSeverity.HIGH,
                "category": "clarity",
                "title": "Неопределенные формулировки",
                "description": "Использование неопределенных слов делает требование неясным",
                "suggestion": "Замените неопределенные слова на конкретные значения",
                "example": "Вместо 'как-то быстро' используйте 'в течение 3 секунд'"
            },
            {
                "pattern": r"(?!.*(?:критерий|тест|проверка|валидация)).*(?:должен|может|будет)",
                "severity": ValidationSeverity.MEDIUM,
                "category": "testability",
                "title": "Отсутствие критериев приемки",
                "description": "Не указано, как проверить выполнение требования",
                "suggestion": "Добавьте четкие критерии приемки",
                "example": "Добавьте: 'Критерий приемки: система отвечает в течение 3 секунд'"
            },
            {
                "pattern": r"(?!.*(?:если|когда|в случае|при условии)).*(?:должен|может|будет)",
                "severity": ValidationSeverity.MEDIUM,
                "category": "completeness",
                "title": "Отсутствие условий выполнения",
                "description": "Не указаны условия, при которых требование выполняется",
                "suggestion": "Добавьте условия выполнения",
                "example": "Добавьте: 'При условии, что пользователь авторизован'"
            }
        ]
    
    def _init_quality_indicators(self):
        """Индикаторы качественных требований"""
        self.quality_indicators = {
            "good_patterns": [
                r"должен\s+(?:быть|иметь|поддерживать|обеспечивать)",
                r"критерий\s+приемки",
                r"в\s+случае\s+(?:ошибки|сбоя|недоступности)",
                r"при\s+условии",
                r"если\s+(?:пользователь|система|данные)",
                r"в\s+течение\s+\d+\s+(?:секунд|минут|часов|дней)",
                r"не\s+более\s+\d+",
                r"не\s+менее\s+\d+",
                r"в\s+соответствии\s+с\s+(?:стандартом|протоколом|API)"
            ],
            "measurable_patterns": [
                r"\d+\s*%",
                r"\d+\s+(?:секунд|минут|часов|дней|месяцев|лет)",
                r"\d+\s+(?:байт|кб|мб|гб|тб)",
                r"\d+\s+(?:пользователей|запросов|файлов|записей)",
                r"\d+\s+(?:мс|сек|мин|час)"
            ],
            "specific_patterns": [
                r"(?:json|xml|csv|pdf|docx?|xlsx?)",
                r"(?:http|https|ftp|sftp)",
                r"(?:oauth|jwt|api\s+key)",
                r"(?:postgresql|mysql|mongodb|redis)",
                r"(?:aws|azure|gcp|docker|kubernetes)"
            ]
        }
    
    def validate_requirement(self, requirement_text: str, context: Dict[str, Any] = None) -> ValidationResult:
        """
        Валидирует требование и определяет его адекватность
        
        Args:
            requirement_text: Текст требования
            context: Дополнительный контекст (проект, домен, etc.)
            
        Returns:
            Результат валидации
        """
        text_lower = requirement_text.lower()
        issues = []
        strengths = []
        
        # 1. Проверяем на абсурдность
        absurdity_score = self._check_absurdity(text_lower, issues)
        
        # 2. Проверяем бизнес-логику
        business_logic_score = self._check_business_logic(text_lower, issues)
        
        # 3. Проверяем техническую реализуемость
        technical_feasibility_score = self._check_technical_feasibility(text_lower, issues)
        
        # 4. Проверяем общие проблемы
        common_issues_score = self._check_common_issues(text_lower, issues)
        
        # 5. Выявляем сильные стороны
        strengths = self._identify_strengths(text_lower)
        
        # 6. Определяем тип требования
        requirement_type = self._determine_requirement_type(text_lower)
        
        # 7. Вычисляем общую оценку
        overall_score = self._calculate_overall_score([
            absurdity_score,
            business_logic_score, 
            technical_feasibility_score,
            common_issues_score
        ])
        
        # 8. Определяем, стоит ли развивать
        should_develop = self._should_develop_requirement(overall_score, issues, context)
        
        # 9. Определяем приоритет развития
        development_priority = self._determine_development_priority(overall_score, issues)
        
        # 10. Генерируем рекомендации
        recommendations = self._generate_recommendations(issues, strengths, requirement_type)
        
        return ValidationResult(
            is_valid=overall_score >= 0.6 and not any(i.severity == ValidationSeverity.CRITICAL for i in issues),
            overall_score=overall_score,
            requirement_type=requirement_type,
            issues=issues,
            strengths=strengths,
            recommendations=recommendations,
            should_develop=should_develop,
            development_priority=development_priority
        )
    
    def _check_absurdity(self, text: str, issues: List[ValidationIssue]) -> float:
        """Проверяет на абсурдность"""
        score = 1.0
        
        for pattern_info in self.absurdity_patterns:
            if re.search(pattern_info["pattern"], text):
                issue = ValidationIssue(
                    severity=pattern_info["severity"],
                    category=pattern_info["category"],
                    title=pattern_info["title"],
                    description=pattern_info["description"],
                    suggestion=pattern_info["suggestion"],
                    example=pattern_info.get("example")
                )
                issues.append(issue)
                
                # Критические проблемы сильно снижают оценку
                if pattern_info["severity"] == ValidationSeverity.CRITICAL:
                    # Особенно строго к абсурдным требованиям
                    if pattern_info["category"] in ["absurd_biological", "absurd_emotional", "absurd_natural", "absurd_impossible"]:
                        score = 0.0
                    else:
                        score = 0.1
                elif pattern_info["severity"] == ValidationSeverity.HIGH:
                    score = min(score, 0.3)
        
        return score
    
    def _check_business_logic(self, text: str, issues: List[ValidationIssue]) -> float:
        """Проверяет бизнес-логику"""
        score = 1.0
        
        for pattern_info in self.business_logic_patterns:
            if re.search(pattern_info["pattern"], text):
                issue = ValidationIssue(
                    severity=pattern_info["severity"],
                    category=pattern_info["category"],
                    title=pattern_info["title"],
                    description=pattern_info["description"],
                    suggestion=pattern_info["suggestion"],
                    example=pattern_info.get("example")
                )
                issues.append(issue)
                
                if pattern_info["severity"] == ValidationSeverity.HIGH:
                    score = min(score, 0.5)
                elif pattern_info["severity"] == ValidationSeverity.MEDIUM:
                    score = min(score, 0.7)
        
        return score
    
    def _check_technical_feasibility(self, text: str, issues: List[ValidationIssue]) -> float:
        """Проверяет техническую реализуемость"""
        score = 1.0
        
        for pattern_info in self.technical_feasibility_patterns:
            if re.search(pattern_info["pattern"], text):
                issue = ValidationIssue(
                    severity=pattern_info["severity"],
                    category=pattern_info["category"],
                    title=pattern_info["title"],
                    description=pattern_info["description"],
                    suggestion=pattern_info["suggestion"],
                    example=pattern_info.get("example")
                )
                issues.append(issue)
                
                if pattern_info["severity"] == ValidationSeverity.HIGH:
                    score = min(score, 0.4)
                elif pattern_info["severity"] == ValidationSeverity.MEDIUM:
                    score = min(score, 0.6)
        
        return score
    
    def _check_common_issues(self, text: str, issues: List[ValidationIssue]) -> float:
        """Проверяет общие проблемы"""
        score = 1.0
        
        for pattern_info in self.common_issues:
            if re.search(pattern_info["pattern"], text):
                issue = ValidationIssue(
                    severity=pattern_info["severity"],
                    category=pattern_info["category"],
                    title=pattern_info["title"],
                    description=pattern_info["description"],
                    suggestion=pattern_info["suggestion"],
                    example=pattern_info.get("example")
                )
                issues.append(issue)
                
                if pattern_info["severity"] == ValidationSeverity.HIGH:
                    score = min(score, 0.6)
                elif pattern_info["severity"] == ValidationSeverity.MEDIUM:
                    score = min(score, 0.8)
        
        return score
    
    def _identify_strengths(self, text: str) -> List[str]:
        """Выявляет сильные стороны требования"""
        strengths = []
        
        # Проверяем наличие хороших паттернов
        for pattern in self.quality_indicators["good_patterns"]:
            if re.search(pattern, text):
                strengths.append("Использует четкие формулировки")
                break
        
        # Проверяем измеримость
        for pattern in self.quality_indicators["measurable_patterns"]:
            if re.search(pattern, text):
                strengths.append("Содержит измеримые параметры")
                break
        
        # Проверяем техническую специфичность
        for pattern in self.quality_indicators["specific_patterns"]:
            if re.search(pattern, text):
                strengths.append("Содержит технические детали")
                break
        
        # Проверяем структуру
        if "критерий приемки" in text:
            strengths.append("Включает критерии приемки")
        
        if any(word in text for word in ["если", "при условии", "в случае"]):
            strengths.append("Учитывает условия выполнения")
        
        if any(word in text for word in ["при ошибке", "при сбое", "fallback"]):
            strengths.append("Предусматривает обработку ошибок")
        
        return strengths
    
    def _determine_requirement_type(self, text: str) -> RequirementType:
        """Определяет тип требования"""
        if any(word in text for word in ["функция", "действие", "операция", "может", "должен"]):
            return RequirementType.FUNCTIONAL
        elif any(word in text for word in ["производительность", "скорость", "время", "нагрузка"]):
            return RequirementType.PERFORMANCE
        elif any(word in text for word in ["безопасность", "защита", "шифрование", "аутентификация"]):
            return RequirementType.SECURITY
        elif any(word in text for word in ["удобство", "интерфейс", "usability", "ux"]):
            return RequirementType.USABILITY
        elif any(word in text for word in ["интеграция", "api", "протокол", "технический"]):
            return RequirementType.TECHNICAL
        elif any(word in text for word in ["бизнес", "процесс", "workflow", "стоимость"]):
            return RequirementType.BUSINESS
        else:
            return RequirementType.NON_FUNCTIONAL
    
    def _calculate_overall_score(self, scores: List[float]) -> float:
        """Вычисляет общую оценку"""
        if not scores:
            return 0.0
        
        # Используем минимальное значение (худший аспект определяет общую оценку)
        return min(scores)
    
    def _should_develop_requirement(self, score: float, issues: List[ValidationIssue], 
                                  context: Dict[str, Any] = None) -> bool:
        """Определяет, стоит ли развивать требование"""
        # Если есть критические проблемы - не развиваем
        critical_issues = [issue for issue in issues if issue.severity == ValidationSeverity.CRITICAL]
        if critical_issues:
            # Особенно строго к абсурдным биологическим и физическим требованиям
            absurd_biological = [issue for issue in critical_issues if issue.category == "absurd_biological"]
            absurd_emotional = [issue for issue in critical_issues if issue.category == "absurd_emotional"] 
            absurd_physical = [issue for issue in critical_issues if issue.category == "absurd_physical"]
            absurd_natural = [issue for issue in critical_issues if issue.category == "absurd_natural"]
            absurd_impossible = [issue for issue in critical_issues if issue.category == "absurd_impossible"]
            
            if absurd_biological or absurd_emotional or absurd_natural or absurd_impossible:
                return False  # Абсолютно не развиваем
        
        # Если оценка слишком низкая - не развиваем
        if score < 0.4:
            return False
        
        # Если много высокоприоритетных проблем - не развиваем
        high_severity_count = sum(1 for issue in issues if issue.severity == ValidationSeverity.HIGH)
        if high_severity_count > 2:
            return False
        
        # В остальных случаях - можно развивать
        return True
    
    def _determine_development_priority(self, score: float, issues: List[ValidationIssue]) -> str:
        """Определяет приоритет развития"""
        if score >= 0.8:
            return "high"
        elif score >= 0.6:
            return "medium"
        elif score >= 0.4:
            return "low"
        else:
            return "none"
    
    def _generate_recommendations(self, issues: List[ValidationIssue], 
                                strengths: List[str], requirement_type: RequirementType) -> List[str]:
        """Генерирует рекомендации"""
        recommendations = []
        
        # Рекомендации на основе проблем
        critical_issues = [issue for issue in issues if issue.severity == ValidationSeverity.CRITICAL]
        if critical_issues:
            recommendations.append("🚨 КРИТИЧНО: Требование содержит серьезные проблемы - требует полного пересмотра")
        
        high_issues = [issue for issue in issues if issue.severity == ValidationSeverity.HIGH]
        if high_issues:
            recommendations.append("⚠️ ВЫСОКИЙ ПРИОРИТЕТ: Исправьте высокоприоритетные проблемы перед развитием")
        
        # Рекомендации на основе сильных сторон
        if strengths:
            recommendations.append(f"✅ Сильные стороны: {', '.join(strengths[:3])}")
        
        # Специфичные рекомендации по типу
        if requirement_type == RequirementType.FUNCTIONAL:
            recommendations.append("💡 Добавьте критерии приемки и примеры использования")
        elif requirement_type == RequirementType.PERFORMANCE:
            recommendations.append("💡 Укажите конкретные метрики производительности")
        elif requirement_type == RequirementType.SECURITY:
            recommendations.append("💡 Добавьте требования по шифрованию и аутентификации")
        
        return recommendations
    
    def get_validation_report(self, validation_result: ValidationResult) -> str:
        """Генерирует отчет о валидации"""
        report = []
        
        # Заголовок
        status = "✅ ПОДХОДИТ ДЛЯ РАЗВИТИЯ" if validation_result.should_develop else "❌ НЕ РЕКОМЕНДУЕТСЯ К РАЗВИТИЮ"
        report.append(f"📊 ОТЧЕТ О ВАЛИДАЦИИ ТРЕБОВАНИЯ")
        report.append(f"Статус: {status}")
        report.append(f"Общая оценка: {validation_result.overall_score:.2f}/1.0")
        report.append(f"Тип требования: {validation_result.requirement_type.value}")
        report.append(f"Приоритет развития: {validation_result.development_priority}")
        report.append("")
        
        # Проблемы
        if validation_result.issues:
            report.append("🚨 ВЫЯВЛЕННЫЕ ПРОБЛЕМЫ:")
            for issue in validation_result.issues:
                severity_emoji = {
                    ValidationSeverity.CRITICAL: "🔴",
                    ValidationSeverity.HIGH: "🟠", 
                    ValidationSeverity.MEDIUM: "🟡",
                    ValidationSeverity.LOW: "🟢",
                    ValidationSeverity.INFO: "ℹ️"
                }
                report.append(f"{severity_emoji.get(issue.severity, '•')} {issue.title}")
                report.append(f"   Описание: {issue.description}")
                report.append(f"   Предложение: {issue.suggestion}")
                if issue.example:
                    report.append(f"   Пример: {issue.example}")
                report.append("")
        
        # Сильные стороны
        if validation_result.strengths:
            report.append("✅ СИЛЬНЫЕ СТОРОНЫ:")
            for strength in validation_result.strengths:
                report.append(f"• {strength}")
            report.append("")
        
        # Рекомендации
        if validation_result.recommendations:
            report.append("💡 РЕКОМЕНДАЦИИ:")
            for recommendation in validation_result.recommendations:
                report.append(f"• {recommendation}")
        
        return "\n".join(report)

# Глобальный экземпляр валидатора
requirement_validator = RequirementValidator()
