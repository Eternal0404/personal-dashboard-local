async function loadNotes() {
    try {
        const response = await fetch(`${API_BASE}/notes`);
        const notes = await response.json();
        const list = document.getElementById('notes-list');
        list.innerHTML = '';
        notes.forEach(note => {
            const div = document.createElement('div');
            div.className = 'card note';
            div.innerHTML = `
                <h3>${note.title}</h3>
                <p>${note.content}</p>
                <small>${new Date(note.timestamp).toLocaleString()}</small>
                <button class="edit-btn" onclick="editNote('${note.id}')">Edit</button>
                <button class="delete-btn" onclick="deleteNote('${note.id}')">×</button>
            `;
            list.appendChild(div);
        });
    } catch (error) {
        console.error('Error loading notes:', error);
    }
}

async function addNote(event) {
    event.preventDefault();
    const title = document.getElementById('note-title').value.trim();
    const content = document.getElementById('note-content').value.trim();
    if (!title || !content) return;
    try {
        await fetch(`${API_BASE}/notes/add`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title, content })
        });
        document.getElementById('note-form').reset();
        loadNotes();
    } catch (error) {
        console.error('Error adding note:', error);
    }
}

async function deleteNote(id) {
    try {
        await fetch(`${API_BASE}/notes/delete/${id}`, { method: 'DELETE' });
        loadNotes();
    } catch (error) {
        console.error('Error deleting note:', error);
    }
}

async function editNote(id) {
    const newTitle = prompt('New title:');
    const newContent = prompt('New content:');
    if (newTitle && newContent) {
        try {
            await fetch(`${API_BASE}/notes/edit`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id, title: newTitle.trim(), content: newContent.trim(), timestamp: new Date().toISOString() })
            });
            loadNotes();
        } catch (error) {
            console.error('Error editing note:', error);
        }
    }
}

document.getElementById('note-form').addEventListener('submit', addNote);
loadNotes();