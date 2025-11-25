<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Aesthetic Task App</title>

<style>
    body {
        background: #0f0f0f;
        font-family: "Poppins", sans-serif;
        color: white;
        display: flex;
        justify-content: center;
        padding: 40px;
    }

    .container {
        width: 100%;
        max-width: 420px;
        background: #1a1a1a;
        padding: 25px;
        border-radius: 18px;
        box-shadow: 0 0 25px rgba(0,0,0,0.4);
        animation: fadeIn .4s ease;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    h1 {
        text-align: center;
        margin-bottom: 20px;
        font-size: 28px;
    }

    .input-area {
        display: flex;
        gap: 10px;
        margin-bottom: 20px;
    }

    .input-area input {
        flex: 1;
        padding: 12px;
        background: #2a2a2a;
        border: 1px solid #444;
        border-radius: 10px;
        outline: none;
        color: white;
    }

    .input-area button {
        background: #22c55e;
        border: none;
        padding: 12px 15px;
        border-radius: 10px;
        cursor: pointer;
        transition: .2s;
    }

    .input-area button:hover {
        background: #16a34a;
    }

    .task {
        background: #2a2a2a;
        padding: 12px 14px;
        border-radius: 10px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
        animation: fadeIn .3s ease;
    }

    .task-left {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .task-left input {
        width: 20px;
        height: 20px;
        cursor: pointer;
    }

    .task span {
        cursor: pointer;
    }

    .task.completed span {
        text-decoration: line-through;
        color: #888;
    }

    .icons button {
        background: none;
        border: none;
        cursor: pointer;
        margin-left: 8px;
        font-size: 18px;
        color: #ff4d4d;
    }

    .icons button:hover {
        opacity: 0.6;
    }
</style>

</head>
<body>

<div class="container">
    <h1>Task List</h1>

    <div class="input-area">
        <input type="text" id="taskInput" placeholder="Add a new task..." />
        <button onclick="addTask()">+</button>
    </div>

    <div id="taskList"></div>
</div>

<script>
    function addTask() {
        let input = document.getElementById("taskInput");
        let text = input.value.trim();
        if (!text) return;

        let taskList = document.getElementById("taskList");

        let task = document.createElement("div");
        task.className = "task";

        task.innerHTML = `
            <div class="task-left">
                <input type="checkbox" onclick="toggleTask(this)" />
                <span onclick="editTask(this)">${text}</span>
            </div>
            <div class="icons">
                <button onclick="deleteTask(this)">🗑</button>
            </div>
        `;

        taskList.appendChild(task);
        input.value = "";
    }

    function toggleTask(checkbox) {
        let task = checkbox.parentElement.parentElement;
        task.classList.toggle("completed");
    }

    function deleteTask(btn) {
        btn.parentElement.parentElement.remove();
    }

    function editTask(span) {
        let newText = prompt("Edit task:", span.textContent);
        if (newText !== null && newText.trim() !== "") {
            span.textContent = newText;
        }
    }
</script>

</body>
</html>
