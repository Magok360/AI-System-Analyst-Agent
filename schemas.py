from pydantic import BaseModel, Field
from typing import List, Optional

# Модель для одного бизнес-требования
class BusinessRequirement(BaseModel):
    id: str = Field(..., description="Уникальный идентификатор требования (например, BR-001)")
    title: str = Field(..., description="Краткое название требования")
    description: str = Field(..., description="Подробное описание требования")
    stakeholders: List[str] = Field(..., description="Список стейкхолдеров, заинтересованных в этом требовании")
    priority: Optional[str] = Field("Medium", description="Приоритет: High, Medium, Low")

# Модель для всего документа, который приходит на вход
class BusinessRequirementsDocument(BaseModel):
    project_name: str = Field(..., description="Название проекта")
    requirements: List[BusinessRequirement] = Field(..., description="Список бизнес-требований")

# Модель для анализа одного требования
class AnalysisResult(BaseModel):
    requirement_id: str = Field(..., description="ID анализируемого требования")
    analysis: str = Field(..., description="Анализ требования на предмет полноты, ясности, возможных противоречий")
    questions: List[str] = Field(..., description="Список уточняющих вопросов к стейкхолдерам")
    suggested_acceptance_criteria: List[str] = Field(..., description="Предложенные критерии приемки")

# Модель для ответа на конкретный вопрос
class QuestionAnswer(BaseModel):
    project_name: str = Field(..., description="Название проекта")
    question: str = Field(..., description="Вопрос пользователя")
    answer: str = Field(..., description="Ответ на вопрос")
    confidence: str = Field(..., description="Уровень уверенности: High/Medium/Low")


# Общая модель ответа агента (для анализа всех требований)
class AgentResponse(BaseModel):
    project_name: str = Field(..., description="Название проекта")
    summary: str = Field(..., description="Краткое резюме по всему анализу")
    analysis_results: List[AnalysisResult] = Field(..., description="Результаты анализа по каждому требованию")

# Модель для ответа на не-вопросы (приветствия, общение)
class NonQuestionResponse(BaseModel):
    response_type: str = Field("non_question", description="Тип ответа: non_question")
    project_name: str = Field(..., description="Название проекта")
    content: dict = Field(..., description="Содержимое ответа для не-вопросов")

# Универсальная модель ответа
class UniversalAgentResponse(BaseModel):
    response_type: str = Field(..., description="Тип ответа: all_requirements_analysis, specific_requirement, question_answer, summary, non_question")
    project_name: str = Field(..., description="Название проекта")
    content: dict = Field(..., description="Содержимое ответа в зависимости от типа")