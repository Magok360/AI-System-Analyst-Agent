"""
Тестирование интеллектуальной системы обработки запросов
"""

import json
from intelligent_query_processor import intelligent_query_processor, ProcessingStrategy, QueryComplexity
from word_level_analyzer import word_level_analyzer, WordType, WordImportance
from enhanced_context_understanding import enhanced_context_understanding, ContextType, ContextStrength

def test_word_level_analysis():
    """Тестирует анализ на уровне слов"""
    print("=" * 60)
    print("ТЕСТИРОВАНИЕ АНАЛИЗА НА УРОВНЕ СЛОВ")
    print("=" * 60)
    
    test_queries = [
        "требования",
        "AP-002 в чем суть?",
        "детальнее расскажи про это требование и развей тему",
        "больше предложений по вопросам",
        "ха-ха",
        "ку-ку"
    ]
    
    for query in test_queries:
        print(f"\nЗапрос: '{query}'")
        print("-" * 40)
        
        # Анализируем запрос
        analysis = word_level_analyzer.analyze_query(query)
        
        print(f"Общее намерение: {analysis.overall_intent}")
        print(f"Уверенность: {analysis.confidence:.2f}")
        print(f"Сложность: {analysis.complexity_score:.2f}")
        print(f"Домен: {analysis.domain}")
        print(f"Срочность: {analysis.urgency}")
        
        print("\nАнализ слов:")
        for word_analysis in analysis.words:
            if word_analysis.importance != WordImportance.IGNORE:
                print(f"  '{word_analysis.word}' - {word_analysis.word_type.value} ({word_analysis.importance.value}) - {word_analysis.confidence:.2f}")
        
        print(f"\nПредложения по действиям: {analysis.suggested_actions}")
        print(f"Недостающий контекст: {analysis.missing_context}")
        print(f"Неоднозначные слова: {analysis.ambiguous_words}")

def test_context_understanding():
    """Тестирует понимание контекста"""
    print("\n" + "=" * 60)
    print("ТЕСТИРОВАНИЕ ПОНИМАНИЯ КОНТЕКСТА")
    print("=" * 60)
    
    test_queries = [
        "требования",
        "AP-002 в чем суть?",
        "детальнее расскажи про это требование и развей тему",
        "больше предложений по вопросам"
    ]
    
    for query in test_queries:
        print(f"\nЗапрос: '{query}'")
        print("-" * 40)
        
        # Анализируем контекст
        context_analysis = enhanced_context_understanding.understand_context(query)
        
        print(f"Сила контекста: {context_analysis.overall_context_strength.value}")
        print(f"Доменный контекст: {context_analysis.domain_context}")
        print(f"Временной контекст: {context_analysis.temporal_context}")
        print(f"Намерение пользователя: {context_analysis.user_intent}")
        print(f"Уверенность: {context_analysis.confidence_score:.2f}")
        
        print(f"\nКонтекстные элементы ({len(context_analysis.context_elements)}):")
        for element in context_analysis.context_elements:
            print(f"  {element.type.value} - {element.strength.value} - {element.content[:50]}...")
        
        print(f"\nПредложения по интерпретации: {context_analysis.suggested_interpretations}")
        print(f"Недостающий контекст: {context_analysis.missing_context}")
        print(f"Неоднозначные элементы: {context_analysis.ambiguous_elements}")

def test_intelligent_processing():
    """Тестирует интеллектуальную обработку"""
    print("\n" + "=" * 60)
    print("ТЕСТИРОВАНИЕ ИНТЕЛЛЕКТУАЛЬНОЙ ОБРАБОТКИ")
    print("=" * 60)
    
    test_queries = [
        "требования",
        "AP-002 в чем суть?",
        "детальнее расскажи про это требование и развей тему",
        "больше предложений по вопросам",
        "ха-ха",
        "ку-ку"
    ]
    
    for query in test_queries:
        print(f"\nЗапрос: '{query}'")
        print("-" * 40)
        
        # Обрабатываем запрос
        result = intelligent_query_processor.process_query(query)
        
        print(f"Обработанный запрос: '{result.processed_query}'")
        print(f"Стратегия: {result.strategy.value}")
        print(f"Сложность: {result.complexity.value}")
        print(f"Уверенность: {result.confidence:.2f}")
        print(f"Интерпретация: {result.interpretation}")
        print(f"Время обработки: {result.processing_time:.3f}с")
        
        print(f"\nПредложения по действиям: {result.suggested_actions}")
        print(f"Инсайты: {result.insights}")
        print(f"Рекомендации: {result.recommendations}")
        
        print(f"\nУлучшенный ответ: {result.enhanced_response}")

def test_performance_metrics():
    """Тестирует метрики производительности"""
    print("\n" + "=" * 60)
    print("МЕТРИКИ ПРОИЗВОДИТЕЛЬНОСТИ")
    print("=" * 60)
    
    # Получаем отчет о производительности
    report = intelligent_query_processor.get_performance_report()
    
    print(f"Всего обработано: {report['total_processed']}")
    print(f"Успешность: {report['success_rate']:.2%}")
    print(f"Средняя уверенность: {report['average_confidence']:.2f}")
    
    print(f"\nИспользование стратегий:")
    for strategy, count in report['strategy_usage'].items():
        print(f"  {strategy}: {count}")
    
    print(f"\nРаспределение сложности:")
    for complexity, count in report['complexity_distribution'].items():
        print(f"  {complexity}: {count}")
    
    print(f"\nПоследние 5 запросов:")
    for entry in report['recent_history'][-5:]:
        print(f"  {entry['timestamp']}: '{entry['original_query']}' -> '{entry['processed_query']}' ({entry['strategy']})")

def main():
    """Основная функция тестирования"""
    print("ЗАПУСК ТЕСТИРОВАНИЯ ИНТЕЛЛЕКТУАЛЬНОЙ СИСТЕМЫ")
    print("=" * 60)
    
    try:
        # Тестируем анализ на уровне слов
        test_word_level_analysis()
        
        # Тестируем понимание контекста
        test_context_understanding()
        
        # Тестируем интеллектуальную обработку
        test_intelligent_processing()
        
        # Тестируем метрики производительности
        test_performance_metrics()
        
        print("\n" + "=" * 60)
        print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО УСПЕШНО")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nОШИБКА ПРИ ТЕСТИРОВАНИИ: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
