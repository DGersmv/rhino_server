# Hops Server Rhino

Простой Flask сервер с GET эндпоинтами.

## Описание

Этот проект представляет собой базовый Flask сервер (hops-server rhino) с несколькими GET эндпоинтами для тестирования.

## Установка и запуск

### Вариант 1: Использование venv (рекомендуется)

1. **Создайте виртуальное окружение:**
   ```bash
   python -m venv venv
   ```

2. **Активируйте виртуальное окружение:**
   
   На Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   На Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Запустите сервер:**
   ```bash
   python app.py
   ```

5. **Проверьте работу сервера:**
   - Откройте браузер и перейдите по адресу: `http://localhost:5000`
   - Или используйте curl: `curl http://localhost:5000`

### Вариант 2: Использование conda

1. **Создайте conda окружение:**
   ```bash
   conda create -n hops-server python=3.11
   conda activate hops-server
   ```

2. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Запустите сервер:**
   ```bash
   python app.py
   ```

4. **Проверьте работу сервера:**
   - Откройте браузер и перейдите по адресу: `http://localhost:5000`
   - Или используйте curl: `curl http://localhost:5000`

## API Эндпоинты

### GET /
Возвращает приветственное сообщение и информацию о сервере.

**Пример ответа:**
```json
{
  "message": "Welcome to Hops Server Rhino",
  "status": "running",
  "version": "1.0.0"
}
```

### GET /health
Проверка здоровья сервера.

**Пример ответа:**
```json
{
  "status": "healthy",
  "service": "hops-server-rhino"
}
```

## Настройка порта

По умолчанию сервер запускается на порту 5000. Для изменения порта установите переменную окружения `PORT`:

```bash
# Windows
set PORT=8080
python app.py

# Linux/Mac
export PORT=8080
python app.py
```

## Остановка сервера

Для остановки сервера нажмите `Ctrl+C` в терминале.

## Деактивация виртуального окружения

После завершения работы деактивируйте виртуальное окружение:

- Для venv: `deactivate`
- Для conda: `conda deactivate`

