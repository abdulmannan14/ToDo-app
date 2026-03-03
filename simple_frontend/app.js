document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('task-form');
    const input = document.getElementById('task-input');
    const list = document.getElementById('task-list');

    form.addEventListener('submit', function(e) {
        e.preventDefault();
        if (input.value.trim() === '') return;
        addTask(input.value.trim());
        input.value = '';
    });

    function addTask(text) {
        const li = document.createElement('li');
        li.textContent = text;
        li.addEventListener('click', function() {
            li.classList.toggle('completed');
        });
        const delBtn = document.createElement('button');
        delBtn.textContent = 'Delete';
        delBtn.className = 'delete-btn';
        delBtn.addEventListener('click', function(e) {
            e.stopPropagation();
            li.remove();
        });
        li.appendChild(delBtn);
        list.appendChild(li);
    }
});
