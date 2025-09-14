"""
Менеджер контекста для иерархического развития тем в чате
"""

from typing import List, Dict, Optional
from datetime import datetime
import json
import os

class ContextManager:
    """Класс для управления контекстом разговора и предложения развития тем"""
    
    def __init__(self):
        self.conversation_history: List[Dict] = []
        self.current_topic: Optional[str] = None
        self.topic_depth: int = 0
        self.max_history_length = 10  # Максимальное количество сообщений в истории
        self.is_first_interaction: bool = True  # Отслеживание первого обращения
        self.current_project: Optional[str] = None  # Текущий проект
        
        # Определяем путь к файлу контекста (универсальный подход)
        # Пробуем несколько возможных путей
        possible_paths = [
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "context_state.json"),
            os.path.join(os.getcwd(), "context_state.json"),
            os.path.join(os.path.expanduser("~"), "context_state.json"),
            "context_state.json"
        ]
        
        self.context_file = None
        for path in possible_paths:
            if os.path.exists(path):
                self.context_file = path
                break
        
        # Если файл не найден, используем путь в текущей директории
        if self.context_file is None:
            self.context_file = os.path.join(os.getcwd(), "context_state.json")
        
        # Загружаем сохраненное состояние
        self._load_context()
        
    def add_interaction(self, user_message: str, agent_response: Dict, response_type: str):
        """
        Добавляет взаимодействие в историю контекста
        
        Args:
            user_message: Сообщение пользователя
            agent_response: Ответ агента
            response_type: Тип ответа (analysis, question_answer, etc.)
        """
        interaction = {
            "timestamp": datetime.now().isoformat(),
            "user_message": user_message,
            "agent_response": agent_response,
            "response_type": response_type,
            "topic_depth": self.topic_depth
        }
        
        self.conversation_history.append(interaction)
        
        # Ограничиваем длину истории
        if len(self.conversation_history) > self.max_history_length:
            self.conversation_history.pop(0)
            
        # Обновляем текущую тему
        self._update_current_topic(user_message, response_type)
        
        # Сохраняем контекст
        self._save_context()
    
    def _update_current_topic(self, user_message: str, response_type: str):
        """Обновляет текущую тему на основе сообщения пользователя"""
        message_lower = user_message.lower()
        
        # Определяем тему на основе ключевых слов
        if any(word in message_lower for word in ["требование", "requirement", "br-"]):
            self.current_topic = "requirements"
        elif any(word in message_lower for word in ["анализ", "проанализируй", "оцени"]):
            self.current_topic = "analysis"
        elif any(word in message_lower for word in ["сравни", "разница", "отличие"]):
            self.current_topic = "comparison"
        elif any(word in message_lower for word in ["кратко", "резюме", "итог"]):
            self.current_topic = "summary"
        else:
            self.current_topic = "general"
            
        # Увеличиваем глубину темы при развитии
        if response_type in ["analysis", "question_answer", "specific_requirement"]:
            self.topic_depth += 1
        else:
            self.topic_depth = 0
    
    def get_topic_suggestions(self, response_type: str, content: Dict) -> List[str]:
        """
        Генерирует предложения для развития текущей темы
        
        Args:
            response_type: Тип ответа агента
            content: Содержимое ответа
            
        Returns:
            Список предложений для развития темы
        """
        suggestions = []
        
        if response_type == "analysis":
            suggestions.extend(self._get_analysis_suggestions(content))
        elif response_type == "question_answer":
            suggestions.extend(self._get_question_suggestions(content))
        elif response_type == "specific_requirement":
            suggestions.extend(self._get_requirement_suggestions(content))
        elif response_type == "summary":
            suggestions.extend(self._get_summary_suggestions(content))
        elif response_type == "non_question":
            suggestions.extend(self._get_general_suggestions())
            
        return suggestions[:3]  # Возвращаем максимум 3 предложения
    
    def _get_analysis_suggestions(self, content: Dict) -> List[str]:
        """Предложения для развития темы анализа"""
        suggestions = []
        
        if content.get("analysis_results"):
            suggestions.extend([
                "Расскажи подробнее о проблемах в требованиях",
                "Какие критерии приемки можно добавить?",
                "Какие вопросы нужно задать стейкхолдерам?"
            ])
        
        suggestions.extend([
            "Проанализируй конкретное требование BR-001",
            "Какие подводные камни могут быть?",
            "Какие критерии приемки можно добавить?"
        ])
        
        return suggestions
    
    def _get_question_suggestions(self, content: Dict) -> List[str]:
        """Предложения для развития темы вопросов"""
        suggestions = []
        
        if "requirement" in content.get("answer", "").lower():
            suggestions.extend([
                "Расскажи подробнее об этом требовании",
                "Какие проблемы могут возникнуть при реализации?",
                "Какие неочевидные вопросы могут появиться?"
            ])
        
        suggestions.extend([
            "Проанализируй все требования",
            "Какие рекомендации можешь дать?",
            "Какие критерии приемки можно предложить?"
        ])
        
        return suggestions
    
    def _get_requirement_suggestions(self, content: Dict) -> List[str]:
        """Предложения для развития темы конкретного требования"""
        suggestions = []
        
        if content.get("requirement_id"):
            req_id = content["requirement_id"]
            suggestions.extend([
                f"Какие проблемы могут возникнуть при реализации {req_id}?",
                f"Какие неочевидные вопросы могут появиться по {req_id}?",
                f"Какие критерии приемки можно предложить для {req_id}?"
            ])
        
        suggestions.extend([
            "Проанализируй все требования проекта",
            "Какие общие проблемы есть в требованиях?",
            "Дай рекомендации по улучшению требований"
        ])
        
        return suggestions
    
    
    def _get_summary_suggestions(self, content: Dict) -> List[str]:
        """Предложения для развития темы резюме"""
        suggestions = []
        
        if content.get("main_issues"):
            suggestions.extend([
                "Расскажи подробнее о каждой проблеме",
                "Как решить эти проблемы?",
                "Какие требования нужно пересмотреть?"
            ])
        
        suggestions.extend([
            "Проанализируй каждое требование отдельно",
            "Какие рекомендации по улучшению?",
            "Какие критерии приемки можно предложить?"
        ])
        
        return suggestions
    
    def _get_general_suggestions(self) -> List[str]:
        """Общие предложения для начала работы"""
        return [
            "Проанализируй все требования проекта",
            "Расскажи о типах требований в документе",
            "Какие проблемы есть в требованиях?"
        ]
    
    def get_context_summary(self) -> Dict:
        """Возвращает краткую сводку текущего контекста"""
        return {
            "current_topic": self.current_topic,
            "topic_depth": self.topic_depth,
            "conversation_length": len(self.conversation_history),
            "last_interaction": self.conversation_history[-1] if self.conversation_history else None
        }
    
    def is_first_message(self) -> bool:
        """Проверяет, является ли это первым сообщением в сессии"""
        return self.is_first_interaction
    
    def mark_first_interaction_complete(self):
        """Отмечает, что первое взаимодействие завершено"""
        self.is_first_interaction = False
        self._save_context()
    
    def get_last_question_context(self) -> Optional[str]:
        """
        Возвращает контекст последнего вопроса для улучшения понимания контекстных запросов
        
        Returns:
            Контекст последнего вопроса или None
        """
        if not self.conversation_history:
            return None
            
        # Ищем последний вопрос (не приветствие)
        for interaction in reversed(self.conversation_history):
            user_message = interaction.get("user_message", "").lower().strip()
            response_type = interaction.get("response_type", "")
            
            # Пропускаем приветствия и не-вопросы
            if response_type == "non_question":
                continue
                
            # Если это был реальный вопрос, возвращаем его
            if len(user_message) > 3 and not user_message in ["привет", "hi", "hello"]:
                return interaction.get("user_message", "")
        
        return None
    
    def clear_context(self):
        """Очищает контекст разговора"""
        self.conversation_history = []
        self.current_topic = None
        self.topic_depth = 0
        self.is_first_interaction = True  # Сбрасываем флаг первого обращения
        self.current_project = None  # Сбрасываем текущий проект
        self._save_context()
    
    def set_project(self, project_name: str):
        """
        Устанавливает текущий проект и очищает контекст если проект изменился
        
        Args:
            project_name: Название проекта
        """
        if self.current_project != project_name:
            print(f"[CONTEXT_MANAGER] Смена проекта: {self.current_project} -> {project_name}")
            self.clear_context()  # Очищаем контекст при смене проекта
            self.current_project = project_name
            self._save_context()
        else:
            self.current_project = project_name
    
    def get_current_project(self) -> Optional[str]:
        """Возвращает текущий проект"""
        return self.current_project
    
    def is_project_isolated(self, project_name: str) -> bool:
        """Проверяет, изолирован ли проект"""
        return self.current_project == project_name
    
    def _save_context(self):
        """Сохраняет текущее состояние контекста в файл"""
        try:
            context_data = {
                "conversation_history": self.conversation_history,
                "current_topic": self.current_topic,
                "topic_depth": self.topic_depth,
                "is_first_interaction": self.is_first_interaction,
                "current_project": self.current_project,
                "last_updated": datetime.now().isoformat()
            }
            
            # Сохраняем в основной файл
            with open(self.context_file, 'w', encoding='utf-8') as f:
                json.dump(context_data, f, ensure_ascii=False, indent=2)
            
            # Создаем резервную копию в домашней директории
            backup_file = os.path.join(os.path.expanduser("~"), "context_state_backup.json")
            with open(backup_file, 'w', encoding='utf-8') as f:
                json.dump(context_data, f, ensure_ascii=False, indent=2)
                
            print(f"[CONTEXT_MANAGER] Контекст сохранен: {self.context_file}")
            print(f"[CONTEXT_MANAGER] Резервная копия: {backup_file}")
                
        except Exception as e:
            print(f"[CONTEXT_MANAGER] Ошибка сохранения контекста: {e}")
    
    def _load_context(self):
        """Загружает сохраненное состояние контекста из файла"""
        try:
            print(f"[CONTEXT_MANAGER] Ищем файл контекста: {self.context_file}")
            print(f"[CONTEXT_MANAGER] Текущая директория: {os.getcwd()}")
            print(f"[CONTEXT_MANAGER] Директория модуля: {os.path.dirname(os.path.abspath(__file__))}")
            
            # Пробуем загрузить из основного файла
            if os.path.exists(self.context_file):
                with open(self.context_file, 'r', encoding='utf-8') as f:
                    context_data = json.load(f)
                
                self.conversation_history = context_data.get("conversation_history", [])
                self.current_topic = context_data.get("current_topic", None)
                self.topic_depth = context_data.get("topic_depth", 0)
                self.is_first_interaction = context_data.get("is_first_interaction", True)
                self.current_project = context_data.get("current_project", None)
                
                print(f"[CONTEXT_MANAGER] Контекст загружен: {len(self.conversation_history)} сообщений")
                print(f"[CONTEXT_MANAGER] is_first_interaction: {self.is_first_interaction}")
                print(f"[CONTEXT_MANAGER] Последнее обновление: {context_data.get('last_updated', 'неизвестно')}")
            else:
                # Пробуем загрузить из резервной копии
                backup_file = os.path.join(os.path.expanduser("~"), "context_state_backup.json")
                if os.path.exists(backup_file):
                    print(f"[CONTEXT_MANAGER] Основной файл не найден, пробуем резервную копию: {backup_file}")
                    with open(backup_file, 'r', encoding='utf-8') as f:
                        context_data = json.load(f)
                    
                    self.conversation_history = context_data.get("conversation_history", [])
                    self.current_topic = context_data.get("current_topic", None)
                    self.topic_depth = context_data.get("topic_depth", 0)
                    self.is_first_interaction = context_data.get("is_first_interaction", True)
                    self.current_project = context_data.get("current_project", None)
                    
                    print(f"[CONTEXT_MANAGER] Контекст загружен из резервной копии: {len(self.conversation_history)} сообщений")
                    print(f"[CONTEXT_MANAGER] is_first_interaction: {self.is_first_interaction}")
                else:
                    print(f"[CONTEXT_MANAGER] Файл контекста не найден: {self.context_file}")
                    print(f"[CONTEXT_MANAGER] Резервная копия не найдена: {backup_file}")
                    print("[CONTEXT_MANAGER] Создаем новый контекст")
                
        except Exception as e:
            print(f"[CONTEXT_MANAGER] Ошибка загрузки контекста: {e}")
            # Используем значения по умолчанию
            self.conversation_history = []
            self.current_topic = None
            self.topic_depth = 0
            self.is_first_interaction = True
            self.current_project = None

# Функция для получения экземпляра менеджера контекста
def get_context_manager():
    """Возвращает экземпляр менеджера контекста"""
    if not hasattr(get_context_manager, '_instance'):
        get_context_manager._instance = ContextManager()
    return get_context_manager._instance

# Глобальный экземпляр менеджера контекста (для обратной совместимости)
context_manager = get_context_manager()
