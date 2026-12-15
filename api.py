## D04 - REST API с пагинацией и фильтрацией
## D06 - PUT для обновления статуса
## D07 - JWT защита
## D08 - Уведомления и ИИ
from flask import Blueprint, jsonify, request
from models import Task, Project
from decorators import check_jwt
from db_functions import get_tasks_filtered, get_task_by_id, update_task_status, get_all_tasks
from notifications import notify_async
from ai_helper import get_ai_advice
import logging

api = Blueprint('api', __name__, url_prefix='/api')
logger = logging.getLogger(__name__)


@api.route('/tasks', methods=['GET'])
@check_jwt
def get_tasks():
    """D04: список задач с фильтрацией и пагинацией"""
    worker_id = None
    if request.user_role == 'Worker':
        worker_id = request.user_id
    status = request.args.get('status')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    if per_page > 50:
        per_page = 50
    tasks = get_tasks_filtered(worker_id, status, page, per_page)
    result = {
        'tasks': [
            {'id': t.id, 'title': t.title, 'status': t.status,
             'project_id': t.project_id, 'worker_id': t.worker_id}
            for t in tasks.items
        ],
        'pagination': {
            'page': page, 'per_page': per_page,
            'total': tasks.total, 'pages': tasks.pages
        }
    }
    return jsonify(result), 200


@api.route('/projects', methods=['GET'])
@check_jwt
def get_projects():
    """D04: список проектов с пагинацией"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    if per_page > 50:
        per_page = 50
    projects = Project.query.paginate(page=page, per_page=per_page, error_out=False)
    result = {
        'projects': [
            {'id': p.id, 'title': p.title, 'manager_id': p.manager_id}
            for p in projects.items
        ],
        'pagination': {
            'page': page, 'per_page': per_page,
            'total': projects.total, 'pages': projects.pages
        }
    }
    return jsonify(result), 200


@api.route('/tasks/<int:task_id>', methods=['GET'])
@check_jwt
def get_task(task_id):
    """D04: одна задача"""
    task = get_task_by_id(task_id)
    if not task:
        return jsonify({'error': 'Задача не найдена'}), 404
    if request.user_role == 'Worker' and task.worker_id != request.user_id:
        return jsonify({'error': 'Нет доступа'}), 403
    return jsonify({
        'id': task.id, 'title': task.title, 'status': task.status,
        'project_id': task.project_id, 'worker_id': task.worker_id
    }), 200


@api.route('/tasks/<int:task_id>', methods=['PUT'])
@check_jwt
def update_task(task_id):
    """D06: обновление статуса + D08: уведомление"""
    task = get_task_by_id(task_id)
    if not task:
        return jsonify({'error': 'Задача не найдена'}), 404
    if request.user_role == 'Worker' and task.worker_id != request.user_id:
        return jsonify({'error': 'Нет доступа'}), 403
    data = request.get_json()
    if not data or 'status' not in data:
        return jsonify({'error': 'Нужен статус'}), 400
    new_status = data['status']
    if new_status not in ['Todo', 'In Progress', 'Done']:
        return jsonify({'error': 'Неверный статус'}), 400
    old_status = task.status
    update_task_status(task_id, new_status)
    logger.info(f"Задача #{task_id}: {old_status} → {new_status}")
    notify_async(task_id, task.title, old_status, new_status, request.user_username)
    return jsonify({'id': task.id, 'title': task.title, 'status': new_status, 'message': 'Обновлено'}), 200


@api.route('/ai/advice', methods=['GET'])
@check_jwt
def ai_advice():
    """D08: ИИ-ассистент"""
    tasks = get_all_tasks()
    if request.user_role == 'Worker':
        tasks = [t for t in tasks if t.worker_id == request.user_id]
    in_progress = [t for t in tasks if t.status == 'In Progress']
    advice = get_ai_advice(in_progress)
    return jsonify({'advice': advice, 'tasks_count': len(in_progress)}), 200