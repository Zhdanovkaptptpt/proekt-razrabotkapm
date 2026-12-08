from flask import Flask, render_template, jsonify, redirect, url_for
from flask_login import LoginManager, login_required, current_user
from models import db, User, Task, Project
from auth import auth
from api import api
from decorators import role_required

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
app.config['SECRET_KEY'] = 'super_secret_key_change_me'

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(auth)
app.register_blueprint(api)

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
    tasks = Task.query.all()
    return render_template('dashboard.html', tasks=tasks)

@app.route('/admin')
@login_required
@role_required('Admin')
def admin():
    users = User.query.all()
    projects = Project.query.all()
    tasks = Task.query.all()
    return render_template('admin.html', users=users, projects=projects, tasks=tasks)

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)