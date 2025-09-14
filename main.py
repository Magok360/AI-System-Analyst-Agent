from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import json
from vectorstore import process_and_store_document
from agent import ask_agent
from schemas import BusinessRequirementsDocument
from database_manager import check_if_reload_needed, get_all_loaded_projects, get_database_info
import uvicorn

# Создаем экземпляр FastAPI приложения
app = FastAPI(title="AI System Analyst Agent API", version="1.0.0")

# Подключаем статические файлы
app.mount("/static", StaticFiles(directory="static"), name="static")

# Глобальные переменные для отслеживания проектов
current_project = None
loaded_projects = []  # Список всех загруженных проектов

# Настраиваем CORS (механизм безопасности браузеров)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Для продакшена замените на конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
async def root():
    """Главная страница с веб-интерфейсом."""
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/status")
async def api_status():
    """Простой endpoint для проверки, что API работает."""
    global current_project, loaded_projects
    
    # Получаем информацию о базе данных
    db_info = get_database_info()
    
    # Синхронизируем глобальную переменную с данными из базы
    loaded_projects = db_info["loaded_projects"]
    
    return {
        "message": "System Analyst AI Agent API is running!",
        "current_project": current_project,
        "loaded_projects": loaded_projects,
        "database": {
            "total_documents": db_info["total_documents"],
            "projects_count": db_info["projects_count"],
            "loaded_projects": db_info["loaded_projects"],
            "database_exists": db_info["database_exists"]
        }
    }

@app.post("/api/upload-document")
async def upload_document(file: UploadFile = File(...)):
    """
    Загружает JSON-файл с бизнес-требованиями и добавляет его в базу знаний (RAG).
    """
    # 1. Проверяем тип файла
    if file.content_type not in ["application/json", "text/json"]:
        raise HTTPException(400, detail="Invalid file type. Please upload a JSON file.")

    try:
        # 2. Читаем и парсим содержимое файла
        contents = await file.read()
        json_data = json.loads(contents)

        # 3. ВАЛИДАЦИЯ ВХОДНЫХ ДАННЫХ
        validated_data = BusinessRequirementsDocument(**json_data)
        data_to_process = validated_data.model_dump()

        # 4. ПРОВЕРЯЕМ, НУЖНО ЛИ ПЕРЕЗАГРУЖАТЬ ДОКУМЕНТЫ
        reload_status = check_if_reload_needed(validated_data.project_name)
        
        if reload_status["is_loaded"]:
            # Проект уже загружен, пропускаем обработку
            return JSONResponse(
                status_code=200,
                content={
                    "message": f"Project '{validated_data.project_name}' is already loaded in database!",
                    "project_name": validated_data.project_name,
                    "requirements_count": len(validated_data.requirements),
                    "reload_status": reload_status,
                    "action": "skipped"
                }
            )
        
        # 5. Обрабатываем и сохраняем документ (только если не загружен)
        process_and_store_document(data_to_process)
        
        # 6. Обновляем текущий проект и список проектов
        global current_project, loaded_projects
        current_project = validated_data.project_name
        
        # Добавляем проект в список если его там еще нет
        if validated_data.project_name not in loaded_projects:
            loaded_projects.append(validated_data.project_name)

        return JSONResponse(
            status_code=200,
            content={
                "message": "Document processed and stored successfully!",
                "project_name": validated_data.project_name,
                "requirements_count": len(validated_data.requirements),
                "reload_status": reload_status,
                "action": "processed"
            }
        )

    except json.JSONDecodeError as e:
        raise HTTPException(400, detail=f"Uploaded file is not a valid JSON: {str(e)}")
    except Exception as e:
        raise HTTPException(422, detail=f"Data validation error: {str(e)}")

@app.get("/api/check-project/{project_name}")
async def check_project_status(project_name: str):
    """
    Проверяет статус проекта в базе данных.
    """
    reload_status = check_if_reload_needed(project_name)
    return JSONResponse(
        status_code=200,
        content={
            "project_name": project_name,
            "status": reload_status,
            "message": f"Project '{project_name}' {'is loaded' if reload_status['is_loaded'] else 'needs to be loaded'}"
        }
    )

@app.post("/api/switch-project")
async def switch_project(request: dict):
    """
    Переключает текущий активный проект.
    """
    project_name = request.get("project_name", "")
    global current_project, loaded_projects
    
    if project_name not in loaded_projects:
        raise HTTPException(400, detail="Project not found in loaded projects.")
    
    current_project = project_name
    return JSONResponse(content={
        "message": f"Switched to project: {project_name}",
        "current_project": current_project
    })

@app.post("/api/ask")
async def ask_question(request: dict):
    """
    Задает вопрос агенту на основе загруженных ранее бизнес-требований.
    """
    question = request.get("question", "")
    if not question or question.strip() == "":
        raise HTTPException(400, detail="Question parameter cannot be empty.")

    # Получаем проект из запроса или используем текущий проект
    project_name = request.get("project_name")
    global current_project
    
    # Если проект указан в запросе, используем его
    if project_name:
        # Обновляем текущий проект
        current_project = project_name
    else:
        # Используем текущий проект из глобальной переменной
        project_name = current_project

    # Передаем вопрос агенту с проектом и возвращаем ответ
    response = ask_agent(question.strip(), project_name=project_name)
    return JSONResponse(content=response)

# Точка входа для запуска сервера
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)