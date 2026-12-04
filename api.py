from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from models import Task, Project
from decorators import role_required

api = Blueprint('api', __name__, url_prefix='/api')


@api.route('/tasks', methods=['GET'])
@login_required
def get_tasks():
    """Получить список задач с фильтрацией и пагинацией"""

    # Базовый запрос
    query = Task.query

    # Если Worker — видит только свои задачи
    if current_user.role == 'Worker':
        query = query.filter_by(worker_id=current_user.id)

    # Фильтр по статусу
    status = request.args.get('status')
    if status:
        query = query.filter_by(status=status)

    # Фильтр по проекту
    project_id = request.args.get('project_id')
    if project_id:
        try:
            query = query.filter_by(project_id=int(project_id))
        except ValueError:
            return jsonify({'error': 'Неверный project_id'}), 400

    # Пагинация
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    # Ограничиваем per_page (максимум 50)
    if per_page > 50:
        per_page = 50

    # Получаем задачи
    tasks = query.paginate(page=page, per_page=per_page, error_out=False)

    # Формируем ответ
    result = {
        'tasks': [
            {
                'id': t.id,
                'title': t.title,
                'status': t.status,
                'project_id': t.project_id,
                'worker_id': t.worker_id
            }
            for t in tasks.items
        ],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': tasks.total,
            'pages': tasks.pages,
            'has_next': tasks.has_next,
            'has_prev': tasks.has_prev
        }
    }

    return jsonify(result), 200


@api.route('/projects', methods=['GET'])
@login_required
def get_projects():
    """Получить список проектов с пагинацией"""

    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    if per_page > 50:
        per_page = 50

    projects = Project.query.paginate(page=page, per_page=per_page, error_out=False)

    result = {
        'projects': [
            {
                'id': p.id,
                'title': p.title,
                'manager_id': p.manager_id
            }
            for p in projects.items
        ],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': projects.total,
            'pages': projects.pages
        }
    }

    return jsonify(result), 200


@api.route('/tasks/<int:task_id>', methods=['GET'])
@login_required
def get_task(task_id):
    """Получить одну задачу по ID"""
    task = Task.query.get(task_id)

    if not task:
        return jsonify({'error': 'Задача не найдена'}), 404

    # Worker видит только свои задачи
    if current_user.role == 'Worker' and task.worker_id != current_user.id:
        return jsonify({'error': 'Нет доступа'}), 403

    return jsonify({
        'id': task.id,
        'title': task.title,
        'status': task.status,
        'project_id': task.project_id,
        'worker_id': task.worker_id
    }), 200