"""
Hops Server Rhino
Простой Flask сервер с GET эндпоинтом
"""

from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    """Главный эндпоинт - возвращает приветственное сообщение"""
    return jsonify({
        "message": "Welcome to Hops Server Rhino",
        "status": "running",
        "version": "1.0.0"
    })


@app.route('/health', methods=['GET'])
def health():
    """Эндпоинт для проверки здоровья сервера"""
    return jsonify({
        "status": "healthy",
        "service": "hops-server-rhino"
    })


if __name__ == '__main__':
    # Запуск сервера на порту 5000 (можно изменить через переменную окружения)
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

