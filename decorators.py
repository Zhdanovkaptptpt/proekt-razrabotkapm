from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

def role_required(role):
    """Декоратор: доступ только для указанной роли"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Сначала войдите в систему', 'warning')
                return redirect(url_for('login'))
            if current_user.role != role:
                flash('У вас нет прав для этого действия', 'danger')
                return redirect(url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator