async function loadTasks() {
    const response = await fetch("/tasks");
    const tasks = await response.json();

    const table = document.getElementById("taskTable");
    table.innerHTML = "";

    tasks.forEach(task => {
        table.innerHTML += `
            <tr>
                <td>${task.id}</td>
                <td>${task.title}</td>
                <td>${task.description}</td>
                <td>${task.priority}</td>
                <td>${task.status}</td>
                <td>
                    <button onclick="deleteTask(${task.id})">Delete</button>
                </td>
            </tr>
        `;
    });
}

async function addTask() {
    const title = document.getElementById("title").value;
    const description = document.getElementById("description").value;
    const priority = document.getElementById("priority").value;
    const status = document.getElementById("status").value;

    await fetch("/tasks", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title,
            description,
            priority,
            status
        })
    });

    loadTasks();
}

async function deleteTask(id) {
    await fetch(`/tasks/${id}`, {
        method: "DELETE"
    });

    loadTasks();
}

window.onload = loadTasks;
