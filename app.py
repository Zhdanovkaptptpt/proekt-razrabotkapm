## D01 - Настройка окружения
## D03 - Аутентификация
## D04 - Обработка ошибок через JSON
## D05 - Верстка
## D07 - JWT + функции для БД
## D09 - Логирование
## D10 - Автозапуск браузера
from flask import Flask, render_template, jsonify, redirect, url_for, session, request
from flask_login import LoginManager, login_required, current_user
from models import db, User, Task, Project
from auth import auth
from api import api
from decorators import role_required, create_token
from db_functions import get_user_by_id, get_all_users, get_all_tasks, get_all_projects
import logging
import threading
import webbrowser

# D09 - Логирование в файл app.log
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
app.config['SECRET_KEY'] = 'secret_key_123'

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'


@login_manager.user_loader
def load_user(user_id):
    return get_user_by_id(int(user_id))


app.register_blueprint(auth)
app.register_blueprint(api)


# D04 - Обработка ошибок через JSON
@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Ресурс не найден'}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Внутренняя ошибка сервера'}), 500


@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({'error': 'Метод не разрешен'}), 405


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')


@app.route('/admin')
@login_required
@role_required('Admin')
def admin():
    users = get_all_users()
    projects = get_all_projects()
    tasks = get_all_tasks()
    return render_template('admin.html', users=users, projects=projects, tasks=tasks)


# D07 - Фронт получает JWT токен
@app.route('/get_token')
@login_required
def get_token():
    token = create_token(current_user)
    return jsonify({'token': token, 'role': current_user.role})


with app.app_context():
    db.create_all()
    logger.info("Приложение запущено, таблицы созданы")


# D10 - Автозапуск браузера
def open_browser():
    webbrowser.open_new('http://127.0.0.1:5000/')


if __name__ == '__main__':
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True, port=5000)