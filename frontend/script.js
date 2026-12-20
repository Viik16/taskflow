const API_URL = 'http://127.0.0.1:8000';
const PROJECT_ID = 1; 

const taskListEl = document.getElementById('task-list');
const taskForm = document.getElementById('task-form');
const titleInput = document.getElementById('task-title');
const priorityInput = document.getElementById('task-priority');
const titleError = document.getElementById('title-error');
const quickAddForm = document.getElementById('quick-add-form');
const quickDescInput = document.getElementById('quick-desc');

function loadCache() {
    const cached = localStorage.getItem('taskflow_tasks');
    if (cached) renderTasks(JSON.parse(cached));
}

async function fetchTasks() {
    try {
        const res = await fetch(`${API_URL}/tasks`);
        const tasks = await res.json();
        localStorage.setItem('taskflow_tasks', JSON.stringify(tasks));
        renderTasks(tasks);
    } catch (err) { 
        console.error("Backend Error:", err); 
    }
}

async function ensureSeedData() {
    try {
        await fetch(`${API_URL}/users`, {
            method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({email: "test@example.com"})
        });
        await fetch(`${API_URL}/projects`, {
            method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({title: "Default Project", owner_id: 1})
        });
    } catch (e) {}
}

function renderTasks(tasks) {
    taskListEl.innerHTML = '';
    tasks.forEach(task => {
        const div = document.createElement('div');
        div.className = 'task-item';
        
        const infoDiv = document.createElement('div');
        const h4 = document.createElement('h4');
        h4.textContent = task.title; 
        const p = document.createElement('p');
        p.textContent = `Priority: ${task.priority} | Due: ${task.due_date || 'N/A'}`;
        infoDiv.appendChild(h4); infoDiv.appendChild(p);
        
        const actionsDiv = document.createElement('div');
        actionsDiv.className = 'task-actions';
        
        const editBtn = document.createElement('button');
        editBtn.className = 'edit-btn'; 
        editBtn.textContent = 'Edit';
        editBtn.addEventListener('click', () => showInlineEditForm(div, task));
        
        const delBtn = document.createElement('button');
        delBtn.textContent = 'Delete';
        delBtn.addEventListener('click', () => deleteTask(task.id));
        
        actionsDiv.appendChild(editBtn); 
        actionsDiv.appendChild(delBtn);
        div.appendChild(infoDiv); 
        div.appendChild(actionsDiv);
        taskListEl.appendChild(div);
    });
}

// Inline Edit Form (replaces window.prompt)
function showInlineEditForm(taskDiv, task) {
    taskDiv.innerHTML = '';

    const form = document.createElement('form');
    form.className = 'inline-edit-form';
    form.style.display = 'flex';
    form.style.gap = '8px';
    form.style.width = '100%';
    form.style.alignItems = 'center';

    const input = document.createElement('input');
    input.type = 'text';
    input.value = task.title;
    input.required = true;
    input.style.flex = '1';
    input.style.padding = '6px';

    const saveBtn = document.createElement('button');
    saveBtn.type = 'submit';
    saveBtn.textContent = 'Save';

    const cancelBtn = document.createElement('button');
    cancelBtn.type = 'button';
    cancelBtn.textContent = 'Cancel';
    cancelBtn.addEventListener('click', () => fetchTasks());

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const newTitle = input.value.trim();
        if (!newTitle) return;

        await fetch(`${API_URL}/tasks/${task.id}`, {
            method: 'PUT',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                title: newTitle,
                priority: task.priority,
                due_date: task.due_date,
                project_id: task.project_id
            })
        });
        fetchTasks();
    });

    form.appendChild(input);
    form.appendChild(saveBtn);
    form.appendChild(cancelBtn);
    taskDiv.appendChild(form);
    input.focus();
}

titleInput.addEventListener('input', () => {
    if (titleInput.value.trim()) {
        titleError.style.display = 'none';
    }
});

taskForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const title = titleInput.value.trim();
    const priority = priorityInput.value.trim() || 'medium';
    
    if (!title) { 
        titleError.style.display = 'block'; 
        return; 
    }
    titleError.style.display = 'none';
    
    await fetch(`${API_URL}/tasks`, {
        method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({title, priority, project_id: PROJECT_ID})
    });
    titleInput.value = ''; 
    priorityInput.value = '';
    titleError.style.display = 'none';
    fetchTasks();
});

quickAddForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const description = quickDescInput.value.trim();
    if (!description) return;

    await fetch(`${API_URL}/tasks/quick-add`, {
        method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({description, project_id: PROJECT_ID})
    });
    quickDescInput.value = '';
    fetchTasks();
});

async function deleteTask(id) {
    await fetch(`${API_URL}/tasks/${id}`, { method: 'DELETE' });
    fetchTasks();
}

loadCache();
ensureSeedData().then(fetchTasks);