# Исправление списка проектов

## Проблема

**Загруженные документы не отображались в списке выбора проекта в веб-интерфейсе.**

### Симптомы:
- ✅ Документы успешно загружались в базу данных
- ✅ API возвращал `database.loaded_projects` с правильными данными
- ❌ API возвращал `loaded_projects` (верхний уровень) как пустой массив `[]`
- ❌ Веб-интерфейс не показывал проекты в выпадающем списке

## Диагностика

### Обнаруженная проблема:
В `main.py` глобальная переменная `loaded_projects` не синхронизировалась с данными из базы данных.

**До исправления:**
```python
@app.get("/api/status")
async def api_status():
    global current_project, loaded_projects
    
    db_info = get_database_info()
    
    return {
        "current_project": current_project,
        "loaded_projects": loaded_projects,  # ❌ Пустой массив
        "database": {
            "loaded_projects": db_info["loaded_projects"]  # ✅ Правильные данные
        }
    }
```

**Результат API:**
```json
{
  "loaded_projects": [],  // ❌ Пустой
  "database": {
    "loaded_projects": ["Проект 1", "Проект 2", ...]  // ✅ Правильный
  }
}
```

## Решение

### Исправление в `main.py`:
```python
@app.get("/api/status")
async def api_status():
    global current_project, loaded_projects
    
    db_info = get_database_info()
    
    # ✅ Синхронизируем глобальную переменную с данными из базы
    loaded_projects = db_info["loaded_projects"]
    
    return {
        "current_project": current_project,
        "loaded_projects": loaded_projects,  # ✅ Теперь правильные данные
        "database": {
            "loaded_projects": db_info["loaded_projects"]
        }
    }
```

## Результаты тестирования

### ✅ После исправления:
```json
{
  "loaded_projects": [
    "Система управления складом",
    "Система управления заказами", 
    "Система управления магазином автозапчастей",
    "Тестовый проект",
    "Система управления барбершопом",
    "Система управления фитнес-клубом"
  ],
  "database": {
    "total_documents": 10,
    "projects_count": 6,
    "loaded_projects": [...],  // Те же данные
    "database_exists": true
  }
}
```

### ✅ Веб-интерфейс:
- ✅ Функция `updateProjectsList()` найдена в HTML
- ✅ Код для обработки `loaded_projects` найден в HTML  
- ✅ Элемент `projectSelector` найден в HTML
- ✅ API возвращает правильные данные для веб-интерфейса

## Логика работы веб-интерфейса

### Обновление списка проектов:
1. **При загрузке страницы** - вызывается `updateProjectsList()`
2. **После загрузки документа** - вызывается `updateProjectsList()`
3. **Функция `updateProjectsList()`**:
   - Делает запрос к `/api/status`
   - Получает `data.loaded_projects`
   - Очищает селектор
   - Добавляет все проекты в выпадающий список

### Код в HTML:
```javascript
async function updateProjectsList() {
    const response = await fetch('/api/status');
    if (response.ok) {
        const data = await response.json();
        
        // Очищаем текущие опции
        projectSelector.innerHTML = '<option value="">Выберите проект...</option>';
        
        // Добавляем проекты из списка
        data.loaded_projects.forEach(project => {
            const option = document.createElement('option');
            option.value = project;
            option.textContent = project;
            projectSelector.appendChild(option);
        });
    }
}
```

## Заключение

**Проблема решена!** 

Теперь:
- ✅ API возвращает правильный список проектов
- ✅ Веб-интерфейс получает данные для отображения
- ✅ Список проектов обновляется при загрузке страницы
- ✅ Список проектов обновляется после загрузки нового документа

**Причина проблемы:** Глобальная переменная `loaded_projects` в `main.py` не синхронизировалась с данными из базы данных при запросе статуса API.

**Решение:** Добавлена синхронизация глобальной переменной с данными из базы данных в функции `api_status()`.
