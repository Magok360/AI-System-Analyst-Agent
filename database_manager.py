"""
Менеджер базы данных для проверки загруженных проектов
"""

import chromadb
from chromadb.config import Settings
import os
import json
from typing import List, Dict, Set

class DatabaseManager:
    """Класс для управления базой данных и проверки загруженных проектов"""
    
    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=os.path.join(os.getcwd(), "chroma_db"),
            settings=Settings(allow_reset=True),
        )
        self.collection = self.client.get_or_create_collection("business_requirements")
    
    def get_loaded_projects(self) -> Set[str]:
        """Возвращает множество загруженных проектов"""
        try:
            # Получаем все документы с метаданными
            results = self.collection.get()
            
            projects = set()
            if 'metadatas' in results and results['metadatas']:
                for metadata in results['metadatas']:
                    if metadata and 'project_name' in metadata:
                        projects.add(metadata['project_name'])
            
            return projects
        except Exception as e:
            print(f"[DATABASE_MANAGER] Ошибка получения проектов: {e}")
            return set()
    
    def get_project_count(self, project_name: str) -> int:
        """Возвращает количество документов для конкретного проекта"""
        try:
            results = self.collection.get(
                where={"project_name": project_name}
            )
            return len(results['documents']) if results['documents'] else 0
        except Exception as e:
            print(f"[DATABASE_MANAGER] Ошибка подсчета документов: {e}")
            return 0
    
    def is_project_loaded(self, project_name: str) -> bool:
        """Проверяет, загружен ли проект в базу данных"""
        return self.get_project_count(project_name) > 0
    
    def get_database_status(self) -> Dict:
        """Возвращает статус базы данных"""
        try:
            total_docs = self.collection.count()
            projects = self.get_loaded_projects()
            
            return {
                "total_documents": total_docs,
                "loaded_projects": list(projects),
                "projects_count": len(projects),
                "database_exists": True
            }
        except Exception as e:
            return {
                "total_documents": 0,
                "loaded_projects": [],
                "projects_count": 0,
                "database_exists": False,
                "error": str(e)
            }
    
    def clear_project(self, project_name: str) -> bool:
        """Удаляет все документы проекта из базы данных"""
        try:
            # Получаем ID документов проекта
            results = self.collection.get(
                where={"project_name": project_name}
            )
            
            if results['ids']:
                self.collection.delete(ids=results['ids'])
                print(f"[DATABASE_MANAGER] Удалено {len(results['ids'])} документов проекта '{project_name}'")
                return True
            else:
                print(f"[DATABASE_MANAGER] Проект '{project_name}' не найден в базе данных")
                return False
                
        except Exception as e:
            print(f"[DATABASE_MANAGER] Ошибка удаления проекта: {e}")
            return False

# Глобальный экземпляр менеджера базы данных
db_manager = DatabaseManager()

def check_if_reload_needed(project_name: str) -> Dict:
    """
    Проверяет, нужно ли перезагружать документы для проекта
    
    Returns:
        Dict с информацией о необходимости перезагрузки
    """
    is_loaded = db_manager.is_project_loaded(project_name)
    doc_count = db_manager.get_project_count(project_name)
    
    return {
        "project_name": project_name,
        "is_loaded": is_loaded,
        "document_count": doc_count,
        "reload_needed": not is_loaded,
        "message": f"Проект {'уже загружен' if is_loaded else 'не загружен'} в базу данных"
    }

def get_all_loaded_projects() -> List[str]:
    """Возвращает список всех загруженных проектов"""
    return list(db_manager.get_loaded_projects())

def get_database_info() -> Dict:
    """Возвращает информацию о базе данных"""
    return db_manager.get_database_status()
