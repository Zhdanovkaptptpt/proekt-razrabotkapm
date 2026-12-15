## D03 - Декоратор для проверки роли
## D07 - JWT проверка для API
from functools import wraps
from flask import flash, redirect, url_for, jsonify, request
from flask_login import current_user
import jwt
import datetime


def role_required(role):
    """D03: проверка роли для HTML-страниц"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Сначала войдите в систему', 'warning')
                return redirect(url_for('auth.login'))
            if current_user.role != role:
                flash('У вас нет прав', 'danger')
                return redirect(url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def check_jwt(f):
    """D07: проверка JWT токена для API"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'error': 'Нужен токен'}), 401
        try:
            data = jwt.decode(token, 'secret_key_123', algorithms=['HS256'])
            request.user_id = data['user_id']
            request.user_role = data['role']
            request.user_username = data['username']
        except:
            return jsonify({'error': 'Неверный токен'}), 401
        return f(*args, **kwargs)
    return decorated


def create_token(user):
    """D07: создаём JWT токен"""
    payload = {
        'user_id': user.id,
        'username': user.username,
        'role': user.role,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    return jwt.encode(payload, 'secret_key_123', algorithm='HS256')