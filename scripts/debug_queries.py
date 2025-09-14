# -*- coding: utf-8 -*-
from intelligent_query_processor import intelligent_query_processor

def test_problematic_queries():
    """Тестирует проблемные запросы"""
    queries = ['детальнее', 'ты тупой?', 'детальнее расскажи']
    
    for query in queries:
        print(f'Запрос: "{query}"')
        result = intelligent_query_processor.process_query(query)
        print(f'Обработанный: "{result.processed_query}"')
        print(f'Стратегия: {result.strategy.value}')
        print(f'Уверенность: {result.confidence:.2f}')
        print('---')

if __name__ == "__main__":
    test_problematic_queries()
