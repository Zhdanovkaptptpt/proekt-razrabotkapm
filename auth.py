## D03 - Аутентификация и RBAC
## D07 - Выдача JWT токена при входе
## D09 - Логирование входа
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
from decorators import create_token
import logging

auth = Blueprint('auth', __name__)
logger = logging.getLogger(__name__)


@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form.get('role', 'Worker')
        if User.query.filter_by(username=username).first():
            flash('Пользователь уже существует', 'danger')
            return redirect(url_for('auth.register'))
        user = User(username=username, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        logger.info(f"Регистрация: {username} ({role})")
        flash('Регистрация успешна! Войдите в систему', 'success')
        return redirect(url_for('auth.login'))
    return render_template('register.html')


@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            token = create_token(user)
            session['jwt_token'] = token
            logger.info(f"Успешный вход: {username}")
            flash(f'Добро пожаловать, {user.username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            logger.warning(f"Неудачный вход: {username}")
            flash('Неверный логин или пароль', 'danger')
    return render_template('login.html')


@auth.route('/api/login', methods=['POST'])
def api_login():
    """D07: API вход, возвращает JWT токен"""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        token = create_token(user)
        return jsonify({'token': token, 'username': user.username, 'role': user.role}), 200
    return jsonify({'error': 'Неверные данные'}), 401


@auth.route('/logout')
@login_required
def logout():
    logger.info(f"Выход: {current_user.username}")
    logout_user()
    session.pop('jwt_token', None)
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('index'))