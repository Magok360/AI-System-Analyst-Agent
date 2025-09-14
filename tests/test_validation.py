#!/usr/bin/env python3
"""
Простой тест валидации требований
"""

from requirement_validator import requirement_validator, ValidationSeverity

def test_absurd_requirement():
    """Тест абсурдного требования"""
    print("🧪 ТЕСТ АБСУРДНОГО ТРЕБОВАНИЯ")
    print("=" * 40)
    
    requirement = "Система должна заставлять пользователя делать отрыжку 1 раз в час"
    print(f"Требование: {requirement}")
    
    result = requirement_validator.validate_requirement(requirement)
    
    print(f"📊 Оценка: {result.overall_score:.2f}")
    print(f"🎯 Развивать: {'✅ ДА' if result.should_develop else '❌ НЕТ'}")
    print(f"⚡ Приоритет: {result.development_priority}")
    
    print(f"\n🚨 Проблемы ({len(result.issues)}):")
    for issue in result.issues:
        print(f"  • {issue.title} ({issue.severity.value}) - {issue.category}")
        print(f"    {issue.description}")
    
    print(f"\n💡 Рекомендации:")
    for rec in result.recommendations:
        print(f"  • {rec}")
    
    # Проверяем, что абсурдное требование отклонено
    assert not result.should_develop, "Абсурдное требование должно быть отклонено"
    assert result.overall_score < 0.5, "Оценка абсурдного требования должна быть низкой"
    
    print(f"\n✅ ТЕСТ ПРОЙДЕН: Абсурдное требование правильно отклонено")

def test_good_requirement():
    """Тест хорошего требования"""
    print("\n🧪 ТЕСТ ХОРОШЕГО ТРЕБОВАНИЯ")
    print("=" * 40)
    
    requirement = "Система должна обрабатывать заказы в течение 3 секунд в 95% случаев. Критерий приемки: время ответа измеряется автоматически."
    print(f"Требование: {requirement}")
    
    result = requirement_validator.validate_requirement(requirement)
    
    print(f"📊 Оценка: {result.overall_score:.2f}")
    print(f"🎯 Развивать: {'✅ ДА' if result.should_develop else '❌ НЕТ'}")
    print(f"⚡ Приоритет: {result.development_priority}")
    
    print(f"\n✅ Сильные стороны:")
    for strength in result.strengths:
        print(f"  • {strength}")
    
    # Проверяем, что хорошее требование принято
    assert result.should_develop, "Хорошее требование должно быть принято"
    assert result.overall_score > 0.7, "Оценка хорошего требования должна быть высокой"
    
    print(f"\n✅ ТЕСТ ПРОЙДЕН: Хорошее требование правильно принято")

if __name__ == "__main__":
    try:
        test_absurd_requirement()
        test_good_requirement()
        print(f"\n🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
    except Exception as e:
        print(f"\n❌ ОШИБКА В ТЕСТАХ: {e}")
