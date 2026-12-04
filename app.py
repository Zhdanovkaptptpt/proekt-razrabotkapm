from flask import Flask, render_template, jsonify
from flask_login import LoginManager
from models import db, User
from auth import auth
from api import api

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
app.config['SECRET_KEY'] = 'super_secret_key_change_me'

db.init_app(app)

# Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Регистрируем Blueprint'ы
app.register_blueprint(auth)
app.register_blueprint(api)

# Обработка ошибок — возвращаем JSON вместо HTML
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

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)