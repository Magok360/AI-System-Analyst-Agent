#!/usr/bin/env python3
"""
Демонстрация расширенных возможностей системы
Показывает улучшения в понимании вопросов, глубоком мышлении и советах
"""

import json
from enhanced_question_understanding import enhanced_question_understanding
from deep_thinking_engine import deep_thinking_engine, ThinkingLevel
from adaptive_prompt_system import adaptive_prompt_system, UserLevel, ResponseStyle
from requirements_advisor import requirements_advisor

def demo_question_understanding():
    """Демонстрация расширенного понимания вопросов"""
    print("🔍 ДЕМОНСТРАЦИЯ РАСШИРЕННОГО ПОНИМАНИЯ ВОПРОСОВ")
    print("=" * 60)
    
    test_questions = [
        "Проанализируй требования BR-001 и BR-002, найди проблемы, а потом предложи решения",
        "Что такое GYM-003 и как это связано с управлением абонементами?",
        "Сравни все требования по функциональности и найди противоречия",
        "Детально объясни требование AP-005 с точки зрения разработчика",
        "Какие риски могут возникнуть при реализации этих требований?"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n📝 Вопрос {i}: {question}")
        print("-" * 50)
        
        try:
            context = enhanced_question_understanding.understand_question(question)
            
            print(f"🎯 Сложность: {context.complexity.value}")
            print(f"🎯 Намерение: {context.intent.value}")
            print(f"🎯 Домен: {context.domain}")
            print(f"🎯 Сущности: {context.entities}")
            print(f"🎯 Срочность: {context.urgency}")
            print(f"🎯 Перспектива: {context.stakeholder_perspective}")
            
            # Генерируем последующие вопросы
            follow_ups = enhanced_question_understanding.generate_follow_up_questions(context)
            print(f"💡 Предложения для развития:")
            for j, follow_up in enumerate(follow_ups, 1):
                print(f"   {j}. {follow_up}")
            
            # Предлагаем области для улучшения
            improvements = enhanced_question_understanding.suggest_improvement_areas(context)
            print(f"🔧 Области для улучшения:")
            for j, improvement in enumerate(improvements, 1):
                print(f"   {j}. {improvement}")
                
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_deep_thinking():
    """Демонстрация глубокого мышления и анализа"""
    print("\n\n🧠 ДЕМОНСТРАЦИЯ ГЛУБОКОГО МЫШЛЕНИЯ И АНАЛИЗА")
    print("=" * 60)
    
    test_requirements = [
        "Система должна обрабатывать заказы быстро",
        "Пользователь может просматривать товары в каталоге и добавлять их в корзину. Система должна сохранять корзину между сессиями.",
        "Система должна интегрироваться с внешним платежным сервисом для обработки платежей. В случае недоступности сервиса система должна использовать резервный способ оплаты."
    ]
    
    for i, requirement in enumerate(test_requirements, 1):
        print(f"\n📋 Требование {i}: {requirement}")
        print("-" * 50)
        
        try:
            # Анализируем с разными уровнями мышления
            for thinking_level in [ThinkingLevel.SURFACE, ThinkingLevel.DEEP]:
                print(f"\n🔍 Уровень мышления: {thinking_level.value}")
                analysis = deep_thinking_engine.analyze_requirement(requirement, thinking_level)
                
                print(f"📊 Общая оценка качества: {analysis['overall_quality_score']:.2f}")
                print(f"⚠️  Критические проблемы: {len(analysis['critical_issues'])}")
                print(f"🎯 Рекомендации по улучшению: {len(analysis['improvement_recommendations'])}")
                
                # Показываем анализ по измерениям
                print("📈 Анализ по измерениям:")
                for dimension, dim_analysis in analysis['dimensions'].items():
                    print(f"   • {dimension}: {dim_analysis['average_score']:.2f}")
                    if dim_analysis['red_flags']:
                        print(f"     🚩 Красные флаги: {', '.join(dim_analysis['red_flags'][:2])}")
                
                # Показываем оценку рисков
                risk_assessment = analysis['risk_assessment']
                print(f"⚠️  Общий уровень риска: {risk_assessment['overall_risk_level']}")
                
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_adaptive_prompts():
    """Демонстрация адаптивных промптов"""
    print("\n\n🎨 ДЕМОНСТРАЦИЯ АДАПТИВНЫХ ПРОМПТОВ")
    print("=" * 60)
    
    test_question = "Проанализируй требование BR-001 с точки зрения технической реализации"
    context = "Контекст: BR-001 - Система должна обрабатывать заказы в реальном времени"
    
    # Тестируем разные комбинации пользователей и стилей
    test_configs = [
        (UserLevel.BEGINNER, ResponseStyle.EDUCATIONAL),
        (UserLevel.EXPERT, ResponseStyle.TECHNICAL),
        (UserLevel.MANAGER, ResponseStyle.BUSINESS),
        (UserLevel.INTERMEDIATE, ResponseStyle.CONSULTATIVE)
    ]
    
    for user_level, response_style in test_configs:
        print(f"\n👤 Пользователь: {user_level.value} | 🎨 Стиль: {response_style.value}")
        print("-" * 50)
        
        try:
            # Создаем адаптивный контекст
            question_context = enhanced_question_understanding.understand_question(test_question)
            adaptive_context = adaptive_prompt_system.create_adaptive_context(
                question_context, user_level, response_style
            )
            
            # Генерируем адаптивный промпт
            prompt = adaptive_prompt_system.generate_adaptive_prompt(
                "analysis", context, test_question, adaptive_context
            )
            
            print("📝 Сгенерированный промпт:")
            print(prompt[:300] + "..." if len(prompt) > 300 else prompt)
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_requirements_advisor():
    """Демонстрация системы советов по требованиям"""
    print("\n\n💡 ДЕМОНСТРАЦИЯ СИСТЕМЫ СОВЕТОВ ПО ТРЕБОВАНИЯМ")
    print("=" * 60)
    
    test_requirements = [
        "Система должна как-то быстро обрабатывать заказы пользователей",
        "Приложение должно интегрироваться с внешним сервисом для обработки платежей",
        "Пользователь может просматривать товары в каталоге и добавлять их в корзину. Система должна сохранять корзину между сессиями.",
        "Система должна быть безопасной и защищать данные клиентов"
    ]
    
    for i, requirement in enumerate(test_requirements, 1):
        print(f"\n📋 Требование {i}: {requirement}")
        print("-" * 50)
        
        try:
            # Анализируем требование
            advice_list = requirements_advisor.analyze_requirement(requirement)
            
            print(f"💡 Найдено советов: {len(advice_list)}")
            
            # Показываем советы по приоритету
            for advice in advice_list[:3]:  # Показываем первые 3
                print(f"\n🎯 {advice.title} ({advice.priority.value} приоритет)")
                print(f"   📝 {advice.description}")
                print(f"   💡 Предложение: {advice.specific_suggestion}")
                if advice.example:
                    print(f"   📚 Пример: {advice.example}")
                print(f"   ⚡ Усилия: {advice.implementation_effort} | 📈 Влияние: {advice.business_impact}")
            
            # Генерируем план улучшения
            improvement_plan = requirements_advisor.generate_improvement_plan(advice_list)
            print(f"\n📊 План улучшения:")
            print(f"   • Всего советов: {improvement_plan['total_advice_count']}")
            print(f"   • Критических проблем: {len(improvement_plan['critical_issues'])}")
            print(f"   • Высокоприоритетных: {len(improvement_plan['high_priority_issues'])}")
            
            # Показываем распределение усилий
            effort_dist = improvement_plan['estimated_effort']
            print(f"   • Простые улучшения: {effort_dist['low']}")
            print(f"   • Средние улучшения: {effort_dist['medium']}")
            print(f"   • Сложные улучшения: {effort_dist['high']}")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")

def demo_best_practices():
    """Демонстрация лучших практик"""
    print("\n\n📚 ДЕМОНСТРАЦИЯ ЛУЧШИХ ПРАКТИК")
    print("=" * 60)
    
    try:
        best_practices = requirements_advisor.get_best_practices_guide()
        
        print("🏗️ Структура требования:")
        for i, item in enumerate(best_practices['requirement_structure'], 1):
            print(f"   {i}. {item}")
        
        print("\n✍️ Руководство по написанию:")
        for i, guideline in enumerate(best_practices['writing_guidelines'], 1):
            print(f"   {i}. {guideline}")
        
        print("\n✅ Чек-лист качества:")
        for i, item in enumerate(best_practices['quality_checklist'], 1):
            print(f"   {i}. {item}")
        
        print("\n🎯 Шаблон функционального требования:")
        template = requirements_advisor.generate_requirement_template("functional")
        print(template)
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def main():
    """Основная функция демонстрации"""
    print("🚀 ДЕМОНСТРАЦИЯ РАСШИРЕННЫХ ВОЗМОЖНОСТЕЙ СИСТЕМЫ")
    print("=" * 80)
    print("Эта демонстрация показывает улучшения в:")
    print("• Понимании вопросов и синонимов")
    print("• Глубоком мышлении и анализе")
    print("• Адаптивных промптах")
    print("• Системе советов по требованиям")
    print("• Лучших практиках")
    print("=" * 80)
    
    try:
        demo_question_understanding()
        demo_deep_thinking()
        demo_adaptive_prompts()
        demo_requirements_advisor()
        demo_best_practices()
        
        print("\n\n🎉 ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
        print("=" * 80)
        print("Все новые возможности успешно продемонстрированы!")
        print("Система теперь обладает значительно расширенными возможностями:")
        print("✅ Глубокое понимание вопросов")
        print("✅ Многоуровневый анализ")
        print("✅ Адаптивные промпты")
        print("✅ Экспертные советы")
        print("✅ Лучшие практики")
        
    except Exception as e:
        print(f"\n❌ Ошибка в демонстрации: {e}")

if __name__ == "__main__":
    main()
