import requests
import json

# Тестируем загрузку документа
def test_upload():
    url = "http://localhost:8000/api/upload-document"
    
    with open("test_requirements.json", "rb") as f:
        files = {"file": ("test_requirements.json", f, "application/json")}
        response = requests.post(url, files=files)
    
    print(f"Статус загрузки: {response.status_code}")
    print(f"Ответ: {response.json()}")
    return response.status_code == 200

# Тестируем вопрос к агенту
def test_ask():
    url = "http://localhost:8000/api/ask"
    question = "Проанализируй требования к регистрации пользователя"
    
    response = requests.post(url, params={"question": question})
    
    print(f"Статус вопроса: {response.status_code}")
    print(f"Ответ агента: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    return response.status_code == 200

if __name__ == "__main__":
    print("=== Тестирование агента ===")
    
    print("\n1. Тестируем загрузку документа...")
    upload_success = test_upload()
    
    if upload_success:
        print("\n2. Тестируем вопрос к агенту...")
        ask_success = test_ask()
        
        if ask_success:
            print("\n✅ Все тесты прошли успешно!")
        else:
            print("\n❌ Ошибка при задании вопроса")
    else:
        print("\n❌ Ошибка при загрузке документа")
