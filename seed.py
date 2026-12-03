from app import app, db
from models import User, Project, Task, Comment

with app.app_context():
    db.drop_all()
    db.create_all()

    manager = User(username='ivan_manager', role='Manager')
    manager.set_password('manager123')  # хэшируем!

    worker1 = User(username='petr_worker', role='Worker')
    worker1.set_password('worker123')

    worker2 = User(username='anna_worker', role='Worker')
    worker2.set_password('worker123')

    db.session.add_all([manager, worker1, worker2])
    db.session.commit()

    project = Project(title='Разработка CRM', manager_id=manager.id)
    db.session.add(project)
    db.session.commit()

    task1 = Task(title='Нарисовать дизайн', status='Todo', project_id=project.id, worker_id=worker1.id)
    task2 = Task(title='Написать API', status='In Progress', project_id=project.id, worker_id=worker2.id)
    db.session.add_all([task1, task2])
    db.session.commit()

    comment = Comment(text='Нужно уточнить требования', task_id=task1.id, user_id=manager.id)
    db.session.add(comment)
    db.session.commit()

    print("✅ База данных заполнена!")
    print(f"Логин менеджера: ivan_manager / пароль: manager123")
    print(f"Логин работника: petr_worker / пароль: worker123")