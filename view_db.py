from app import app, db
from models import User, Project, Task, Comment

with app.app_context():
    print("=== ПОЛЬЗОВАТЕЛИ ===")
    for u in User.query.all():
        print(f"ID: {u.id} | Имя: {u.username} | Роль: {u.role}")

    print("\n=== ПРОЕКТЫ ===")
    for p in Project.query.all():
        print(f"ID: {p.id} | Название: {p.title} | Менеджер ID: {p.manager_id}")

    print("\n=== ЗАДАЧИ ===")
    for t in Task.query.all():
        print(f"ID: {t.id} | Название: {t.title} | Статус: {t.status} | Проект ID: {t.project_id} | Исполнитель ID: {t.worker_id}")

    print("\n=== КОММЕНТАРИИ ===")
    for c in Comment.query.all():
        print(f"ID: {c.id} | Текст: {c.text} | Задача ID: {c.task_id}")