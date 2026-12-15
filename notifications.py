## D08 - Фоновые уведомления через threading
import threading
import time
from datetime import datetime


def send_notification(task_id, task_title, old_status, new_status, username):
    """Отправка уведомления в фоне"""
    time.sleep(2)  # имитируем долгую работу
    message = f"[{datetime.now().strftime('%H:%M:%S')}] Уведомление: задача #{task_id} '{task_title}' {old_status} → {new_status} ({username})"
    print(message)
    with open('notifications.log', 'a', encoding='utf-8') as f:
        f.write(message + '\n')


def notify_async(task_id, task_title, old_status, new_status, username):
    """Запускаем уведомление в отдельном потоке"""
    thread = threading.Thread(
        target=send_notification,
        args=(task_id, task_title, old_status, new_status, username)
    )
    thread.daemon = True
    thread.start()