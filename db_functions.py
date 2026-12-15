## D07 - Простые функции для работы с БД (вместо сложного Repository)
from models import db, User, Task, Project


def get_user_by_id(user_id):
    return User.query.get(user_id)


def get_all_users():
    return User.query.all()


def get_all_tasks():
    return Task.query.all()


def get_all_projects():
    return Project.query.all()


def get_tasks_filtered(worker_id=None, status=None, page=1, per_page=10):
    """Получить задачи с фильтрацией"""
    query = Task.query
    if worker_id:
        query = query.filter_by(worker_id=worker_id)
    if status:
        query = query.filter_by(status=status)
    return query.paginate(page=page, per_page=per_page, error_out=False)


def get_task_by_id(task_id):
    return Task.query.get(task_id)


def update_task_status(task_id, new_status):
    """Обновить статус задачи"""
    task = Task.query.get(task_id)
    if task:
        task.status = new_status
        db.session.commit()
    return task