from app import app, db
from models import User, Project, Task, Comment

with app.app_context():
    # Очищаем старые данные (если нужно)
    db.drop_all()
    db.create_all()

    # Создаем пользователей
    manager = User(username='ivan_manager', role='Manager')
    worker1 = User(username='petr_worker', role='Worker')
    worker2 = User(username='anna_worker', role='Worker')

    db.session.add_all([manager, worker1, worker2])
    db.session.commit()

    # Создаем проект
    project = Project(title='Разработка CRM', manager_id=manager.id)
    db.session.add(project)
    db.session.commit()

    # Создаем задачи
    task1 = Task(title='Нарисовать дизайн', status='Todo', project_id=project.id, worker_id=worker1.id)
    task2 = Task(title='Написать API', status='In Progress', project_id=project.id, worker_id=worker2.id)
    db.session.add_all([task1, task2])
    db.session.commit()

    # Создаем комментарий
    comment = Comment(text='Нужно уточнить требования', task_id=task1.id, user_id=manager.id)
    db.session.add(comment)
    db.session.commit()

    print("✅ База данных успешно заполнена тестовыми данными!")