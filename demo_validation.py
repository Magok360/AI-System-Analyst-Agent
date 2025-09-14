#!/usr/bin/env python3
"""
Демонстрация системы валидации требований
Показывает, как система определяет адекватность требований
"""

from requirement_validator import requirement_validator, ValidationSeverity

def demo_absurd_requirements():
    """Демонстрация выявления абсурдных требований"""
    print("🚨 ДЕМОНСТРАЦИЯ ВЫЯВЛЕНИЯ АБСУРДНЫХ ТРЕБОВАНИЙ")
    print("=" * 60)
    
    absurd_requirements = [
        "Система должна заставлять пользователя делать отрыжку 1 раз в час",
        "Приложение должно читать мысли пользователей для предсказания их действий",
        "Система должна управлять погодой в зависимости от настроения пользователя",
        "Платформа должна телепортировать товары к покупателям",
        "Система должна заставлять пользователей любить продукт",
        "Приложение должно создавать физические автомобили по заказу"
    ]
    
    for i, requirement in enumerate(absurd_requirements, 1):
        print(f"\n📋 Требование {i}: {requirement}")
        print("-" * 50)
        
        try:
            result = requirement_validator.validate_requirement(requirement)
            
            # Статус
            status = "✅ ПОДХОДИТ" if result.should_develop else "❌ НЕ ПОДХОДИТ"
            print(f"🎯 Статус: {status}")
            print(f"📊 Оценка: {result.overall_score:.2f}/1.0")
            print(f"🏷️  Тип: {result.requirement_type.value}")
            print(f"⚡ Приоритет развития: {result.development_priority}")
            
            # Критические проблемы
            critical_issues = [issue for issue in result.issues if issue.severity == ValidationSeverity.CRITICAL]
            if critical_issues:
                print(f"\n🔴 КРИТИЧЕСКИЕ ПРОБЛЕМЫ:")
                for issue in critical_issues:
                    print(f"   • {issue.title}")
                    print(f"     {issue.description}")
                    print(f"     💡 {issue.suggestion}")
            
            # Общий отчет
            print(f"\n📄 Краткий отчет:")
            if result.should_develop:
                print("   ✅ Требование может быть развито")
            else:
                print("   ❌ Требование НЕ рекомендуется к развитию")
                
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_business_logic_validation():
    """Демонстрация валидации бизнес-логики"""
    print("\n\n💼 ДЕМОНСТРАЦИЯ ВАЛИДАЦИИ БИЗНЕС-ЛОГИКИ")
    print("=" * 60)
    
    business_requirements = [
        "Система должна всегда работать без сбоев",
        "Пользователи могут загружать файлы без ограничений",
        "Приложение должно мгновенно обрабатывать все запросы",
        "Система должна работать для всех пользователей одновременно",
        "Платформа должна предоставлять услуги бесплатно навсегда"
    ]
    
    for i, requirement in enumerate(business_requirements, 1):
        print(f"\n📋 Требование {i}: {requirement}")
        print("-" * 50)
        
        try:
            result = requirement_validator.validate_requirement(requirement)
            
            print(f"📊 Оценка: {result.overall_score:.2f}/1.0")
            print(f"🎯 Подходит для развития: {'✅ ДА' if result.should_develop else '❌ НЕТ'}")
            
            # Проблемы бизнес-логики
            business_issues = [issue for issue in result.issues if issue.category == "business_logic"]
            if business_issues:
                print(f"\n⚠️  ПРОБЛЕМЫ БИЗНЕС-ЛОГИКИ:")
                for issue in business_issues:
                    print(f"   • {issue.title}")
                    print(f"     {issue.suggestion}")
            
            # Рекомендации
            if result.recommendations:
                print(f"\n💡 РЕКОМЕНДАЦИИ:")
                for rec in result.recommendations[:2]:  # Показываем первые 2
                    print(f"   • {rec}")
                    
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_good_requirements():
    """Демонстрация хороших требований"""
    print("\n\n✅ ДЕМОНСТРАЦИЯ ХОРОШИХ ТРЕБОВАНИЙ")
    print("=" * 60)
    
    good_requirements = [
        "Система должна обрабатывать заказы в течение 3 секунд в 95% случаев. При ошибке система должна показать понятное сообщение пользователю.",
        "Пользователь может просматривать товары в каталоге и добавлять их в корзину. Система должна сохранять корзину в базе данных между сессиями.",
        "Система должна интегрироваться с платежным сервисом через REST API с аутентификацией OAuth 2.0. В случае недоступности сервиса система должна использовать резервный способ оплаты.",
        "Приложение должно поддерживать до 1000 одновременных пользователей. При превышении лимита система должна возвращать ошибку 503 Service Unavailable.",
        "Система должна шифровать все персональные данные пользователей по стандарту AES-256. Критерий приемки: все данные в базе зашифрованы, ключи хранятся отдельно."
    ]
    
    for i, requirement in enumerate(good_requirements, 1):
        print(f"\n📋 Требование {i}: {requirement}")
        print("-" * 50)
        
        try:
            result = requirement_validator.validate_requirement(requirement)
            
            print(f"📊 Оценка: {result.overall_score:.2f}/1.0")
            print(f"🎯 Подходит для развития: {'✅ ДА' if result.should_develop else '❌ НЕТ'}")
            print(f"⚡ Приоритет развития: {result.development_priority}")
            
            # Сильные стороны
            if result.strengths:
                print(f"\n✅ СИЛЬНЫЕ СТОРОНЫ:")
                for strength in result.strengths:
                    print(f"   • {strength}")
            
            # Проблемы (если есть)
            if result.issues:
                print(f"\n⚠️  ПРОБЛЕМЫ ({len(result.issues)}):")
                for issue in result.issues[:2]:  # Показываем первые 2
                    print(f"   • {issue.title} ({issue.severity.value})")
            else:
                print(f"\n🎉 ПРОБЛЕМ НЕ НАЙДЕНО!")
                
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_detailed_validation_report():
    """Демонстрация детального отчета валидации"""
    print("\n\n📊 ДЕМОНСТРАЦИЯ ДЕТАЛЬНОГО ОТЧЕТА ВАЛИДАЦИИ")
    print("=" * 60)
    
    test_requirement = "Система должна как-то быстро обрабатывать заказы пользователей, но не всегда, а только когда это возможно"
    
    print(f"📋 Тестируемое требование:")
    print(f"   {test_requirement}")
    print()
    
    try:
        result = requirement_validator.validate_requirement(test_requirement)
        report = requirement_validator.get_validation_report(result)
        print(report)
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def demo_validation_comparison():
    """Сравнение разных требований"""
    print("\n\n🔄 СРАВНЕНИЕ РАЗНЫХ ТРЕБОВАНИЙ")
    print("=" * 60)
    
    requirements_comparison = [
        {
            "title": "Абсурдное требование",
            "requirement": "Система должна заставлять пользователей делать отрыжку каждый час"
        },
        {
            "title": "Нереалистичное требование", 
            "requirement": "Система должна мгновенно обрабатывать бесконечное количество запросов"
        },
        {
            "title": "Неопределенное требование",
            "requirement": "Система должна как-то быстро что-то делать с данными"
        },
        {
            "title": "Хорошее требование",
            "requirement": "Система должна обрабатывать заказы в течение 3 секунд в 95% случаев. Критерий приемки: время ответа измеряется автоматически."
        }
    ]
    
    results = []
    
    for item in requirements_comparison:
        print(f"\n📋 {item['title']}:")
        print(f"   {item['requirement']}")
        
        try:
            result = requirement_validator.validate_requirement(item['requirement'])
            results.append((item['title'], result))
            
            print(f"   📊 Оценка: {result.overall_score:.2f} | 🎯 Развивать: {'✅' if result.should_develop else '❌'}")
            
        except Exception as e:
            print(f"   ❌ Ошибка: {e}")
    
    # Итоговое сравнение
    print(f"\n📈 ИТОГОВОЕ СРАВНЕНИЕ:")
    print("-" * 40)
    for title, result in results:
        print(f"{title:25} | {result.overall_score:.2f} | {'✅' if result.should_develop else '❌'}")

def main():
    """Основная функция демонстрации"""
    print("🔍 ДЕМОНСТРАЦИЯ СИСТЕМЫ ВАЛИДАЦИИ ТРЕБОВАНИЙ")
    print("=" * 80)
    print("Эта демонстрация показывает, как система определяет:")
    print("• Абсурдные и неприемлемые требования")
    print("• Проблемы бизнес-логики")
    print("• Качество и адекватность требований")
    print("• Рекомендации по развитию")
    print("=" * 80)
    
    try:
        demo_absurd_requirements()
        demo_business_logic_validation()
        demo_good_requirements()
        demo_detailed_validation_report()
        demo_validation_comparison()
        
        print("\n\n🎉 ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
        print("=" * 80)
        print("Система валидации успешно:")
        print("✅ Выявляет абсурдные требования")
        print("✅ Определяет адекватность для разработки")
        print("✅ Предоставляет конкретные рекомендации")
        print("✅ Оценивает качество требований")
        print("✅ Помогает принимать решения о развитии")
        
    except Exception as e:
        print(f"\n❌ Ошибка в демонстрации: {e}")

if __name__ == "__main__":
    main()
