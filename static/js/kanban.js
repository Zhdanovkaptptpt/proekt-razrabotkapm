/*
D06 - Fetch API + Drag-and-Drop + PUT + откат
D07 - JWT токен в заголовке
D08 - Кнопка ИИ + модалка
*/

document.addEventListener('DOMContentLoaded', async () => {
    let token = localStorage.getItem('jwt_token');
    if (!token) {
        try {
            const res = await fetch('/get_token');
            if (res.ok) {
                const data = await res.json();
                token = data.token;
                localStorage.setItem('jwt_token', token);
            }
        } catch (e) {
            console.error('Нет токена');
        }
    }
    await loadTasks(token);
    initAI(token);
});

async function loadTasks(token) {
    try {
        const response = await fetch('/api/tasks?per_page=50', {
            headers: {'Authorization': 'Bearer ' + token}
        });
        if (response.status === 401) {
            alert('Сессия истекла');
            window.location.href = '/auth/login';
            return;
        }
        if (!response.ok) throw new Error('Ошибка загрузки');
        const data = await response.json();
        renderTasks(data.tasks, token);
    } catch (error) {
        console.error('Ошибка:', error);
    }
}

function renderTasks(tasks, token) {
    document.querySelectorAll('.column-body').forEach(col => col.innerHTML = '');
    tasks.forEach(task => {
        const card = createCard(task);
        const column = document.querySelector(`.column-body[data-status="${task.status}"]`);
        if (column) column.appendChild(card);
    });
    updateCounts();
    initDragAndDrop(token);
}

function createCard(task) {
    const card = document.createElement('div');
    card.className = 'task-card';
    card.draggable = true;
    card.dataset.id = task.id;
    card.dataset.oldStatus = task.status;
    card.innerHTML = `
        <h3>${task.title}</h3>
        <p class="task-meta">Проект #${task.project_id} • Исполнитель #${task.worker_id}</p>
    `;
    return card;
}

function initDragAndDrop(token) {
    const cards = document.querySelectorAll('.task-card');
    const columns = document.querySelectorAll('.column-body');

    cards.forEach(card => {
        card.addEventListener('dragstart', () => card.classList.add('dragging'));
        card.addEventListener('dragend', () => card.classList.remove('dragging'));
    });

    columns.forEach(col => {
        col.addEventListener('dragover', e => {
            e.preventDefault();
            col.classList.add('drag-over');
            const dragging = document.querySelector('.dragging');
            if (dragging) col.appendChild(dragging);
        });
        col.addEventListener('dragleave', () => col.classList.remove('drag-over'));
        col.addEventListener('drop', async e => {
            e.preventDefault();
            col.classList.remove('drag-over');
            const card = document.querySelector('.dragging');
            if (!card) return;
            const newStatus = col.dataset.status;
            const oldStatus = card.dataset.oldStatus;
            const taskId = card.dataset.id;
            if (newStatus === oldStatus) return;

            try {
                const response = await fetch(`/api/tasks/${taskId}`, {
                    method: 'PUT',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': 'Bearer ' + token
                    },
                    body: JSON.stringify({status: newStatus})
                });
                if (!response.ok) {
                    const err = await response.json();
                    throw new Error(err.error || 'Ошибка');
                }
                card.dataset.oldStatus = newStatus;
                console.log(`✅ Задача #${taskId}: ${oldStatus} → ${newStatus}`);
            } catch (error) {
                console.error('❌ Ошибка:', error);
                alert('Не удалось обновить: ' + error.message);
                const oldColumn = document.querySelector(`.column-body[data-status="${oldStatus}"]`);
                if (oldColumn) oldColumn.appendChild(card);
            }
            updateCounts();
        });
    });
}

function updateCounts() {
    document.querySelectorAll('.kanban-column').forEach(col => {
        const count = col.querySelectorAll('.task-card').length;
        const badge = col.querySelector('.count');
        if (badge) badge.textContent = count;
    });
}

function initAI(token) {
    const btn = document.getElementById('ai-btn');
    const modal = document.getElementById('ai-modal');
    const closeBtn = document.getElementById('modal-close');
    const responseDiv = document.getElementById('ai-response');
    if (!btn || !modal) return;

    btn.addEventListener('click', async () => {
        modal.style.display = 'block';
        responseDiv.textContent = 'Думаю...';
        try {
            const res = await fetch('/api/ai/advice', {
                headers: {'Authorization': 'Bearer ' + token}
            });
            const data = await res.json();
            responseDiv.innerHTML = data.advice.replace(/\n/g, '<br>');
        } catch (e) {
            responseDiv.textContent = 'Ошибка: ' + e.message;
        }
    });
    closeBtn.addEventListener('click', () => modal.style.display = 'none');
    window.addEventListener('click', e => {
        if (e.target === modal) modal.style.display = 'none';
    });
}