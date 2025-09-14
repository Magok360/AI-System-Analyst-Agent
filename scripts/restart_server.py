#!/usr/bin/env python3
"""
Скрипт для перезапуска сервера с очисткой базы данных
"""

import os
import sys
import time
import subprocess
import signal

def kill_server_processes():
    """Останавливает все процессы сервера"""
    print("🛑 Останавливаем сервер...")
    
    try:
        # Ищем процессы Python с main.py
        result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV'], 
                              capture_output=True, text=True, shell=True)
        
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')
            for line in lines[1:]:  # Пропускаем заголовок
                if 'python.exe' in line:
                    # Извлекаем PID
                    parts = line.split(',')
                    if len(parts) >= 2:
                        pid = parts[1].strip('"')
                        try:
                            print(f"🔪 Завершаем процесс PID: {pid}")
                            os.kill(int(pid), signal.SIGTERM)
                        except:
                            try:
                                os.kill(int(pid), signal.SIGKILL)
                            except:
                                pass
        print("✅ Сервер остановлен")
        time.sleep(2)
        
    except Exception as e:
        print(f"⚠️  Ошибка при остановке сервера: {e}")

def clear_database():
    """Очищает базу данных"""
    print("🧹 Очищаем базу данных...")
    
    import shutil
    
    # Путь к базе данных
    db_path = "./chroma_db"
    
    try:
        if os.path.exists(db_path):
            print(f"📁 Удаляем директорию базы данных: {db_path}")
            shutil.rmtree(db_path)
            print("✅ Директория базы данных удалена")
        else:
            print("ℹ️  Директория базы данных не найдена")
    except Exception as e:
        print(f"❌ Ошибка при удалении директории: {e}")
        return False
    
    # Очищаем файл контекста
    context_file = "context_state.json"
    try:
        if os.path.exists(context_file):
            print(f"📄 Удаляем файл контекста: {context_file}")
            os.remove(context_file)
            print("✅ Файл контекста удален")
    except Exception as e:
        print(f"❌ Ошибка при удалении файла контекста: {e}")
    
    print("🎉 База данных очищена!")
    return True

def start_server():
    """Запускает сервер"""
    print("🚀 Запускаем сервер...")
    
    try:
        # Запускаем сервер в фоновом режиме
        subprocess.Popen([sys.executable, 'main.py'], 
                        stdout=subprocess.DEVNULL, 
                        stderr=subprocess.DEVNULL)
        
        print("✅ Сервер запущен в фоновом режиме")
        time.sleep(3)  # Даем время серверу запуститься
        
    except Exception as e:
        print(f"❌ Ошибка при запуске сервера: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("🔄 Перезапуск сервера с очисткой базы данных...")
    
    # 1. Останавливаем сервер
    kill_server_processes()
    
    # 2. Очищаем базу данных
    if clear_database():
        # 3. Запускаем сервер
        if start_server():
            print("\n🎉 Перезапуск завершен успешно!")
            print("📋 Теперь вы можете заново загрузить JSON файлы через веб-интерфейс")
            print("🌐 Откройте http://localhost:8000")
        else:
            print("\n❌ Не удалось запустить сервер!")
    else:
        print("\n❌ Не удалось очистить базу данных!")
