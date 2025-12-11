let currentFilter = 'all';

async function loadTodos(filter = currentFilter) {
    try {
        const response = await fetch(`${API_BASE}/todos?filter=${filter}`);
        const todos = await response.json();
        const list = document.getElementById('todos-list');
        list.innerHTML = '';
        todos.forEach(todo => {
            const div = document.createElement('div');
            div.className = `card todo ${todo.completed ? 'completed' : ''}`;
            div.innerHTML = `
                <span>${todo.content}</span>
                <button onclick="toggleComplete('${todo.id}')">${todo.completed ? 'Undo' : 'Complete'}</button>
                <button class="delete-btn" onclick="deleteTodo('${todo.id}')">×</button>
            `;
            list.appendChild(div);
        });
        currentFilter = filter;
    } catch (error) {
        console.error('Error loading todos:', error);
    }
}

async function addTodo(event) {
    event.preventDefault();
    const content = document.getElementById('todo-content').value.trim();
    if (!content) return;
    try {
        await fetch(`${API_BASE}/todos/add`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ content })
        });
        document.getElementById('todo-form').reset();
        loadTodos();
    } catch (error) {
        console.error('Error adding todo:', error);
    }
}

async function toggleComplete(id) {
    try {
        await fetch(`${API_BASE}/todos/complete/${id}`, { method: 'PATCH' });
        loadTodos();
    } catch (error) {
        console.error('Error toggling todo:', error);
    }
}

async function deleteTodo(id) {
    try {
        await fetch(`${API_BASE}/todos/delete/${id}`, { method: 'DELETE' });
        loadTodos();
    } catch (error) {
        console.error('Error deleting todo:', error);
    }
}

document.getElementById('todo-form').addEventListener('submit', addTodo);
document.getElementById('filter-buttons').addEventListener('click', (e) => {
    if (e.target.tagName === 'BUTTON') {
        loadTodos(e.target.dataset.filter);
    }
});
loadTodos();