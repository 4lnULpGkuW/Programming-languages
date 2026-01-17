const App = {
    init: function() {
        this.registerServiceWorker();
        this.bindEvents();
        this.loadPasswords();
    },

    registerServiceWorker: function() {
        if ('serviceWorker' in navigator) {
            navigator.serviceWorker.register('service-worker.js')
                .then(reg => console.log('Service Worker зарегистрирован'))
                .catch(err => console.log('Ошибка регистрации SW:', err));
        }
    },

    bindEvents: function() {
        document.getElementById('generateBtn').addEventListener('click', () => {
            this.handleGenerate();
        });

        document.getElementById('addForm').addEventListener('submit', (e) => {
            this.handleAdd(e);
        });
    },

    handleGenerate: function() {
        const length = parseInt(document.getElementById('genLength').value);
        const uppercase = document.getElementById('genUppercase').checked;
        const lowercase = document.getElementById('genLowercase').checked;
        const numbers = document.getElementById('genNumbers').checked;
        const symbols = document.getElementById('genSymbols').checked;

        if (!uppercase && !lowercase && !numbers && !symbols) {
            alert('Выберите хотя бы один тип символов');
            return;
        }

        const password = PasswordGenerator.generate({
            length: length,
            uppercase: uppercase,
            lowercase: lowercase,
            numbers: numbers,
            symbols: symbols
        });

        document.getElementById('password').value = password;
    },

    handleAdd: function(e) {
        e.preventDefault();

        const login = document.getElementById('login').value.trim();
        const password = document.getElementById('password').value;
        const url = document.getElementById('url').value.trim();

        if (!login || !password) {
            alert('Логин и пароль обязательны');
            return;
        }

        Storage.add(login, password, url);

        document.getElementById('login').value = '';
        document.getElementById('password').value = '';
        document.getElementById('url').value = '';

        this.loadPasswords();
    },

    loadPasswords: function() {
        const passwords = Storage.getAll();
        const listDiv = document.getElementById('passwordList');

        if (passwords.length === 0) {
            listDiv.innerHTML = '<p class="no-passwords">Нет сохраненных паролей</p>';
            return;
        }

        listDiv.innerHTML = '';
        passwords.forEach(item => {
            const div = document.createElement('div');
            div.className = 'password-item';
            div.innerHTML = `
                <strong>Логин:</strong> ${this.escapeHtml(item.login)}<br>
                <strong>Пароль:</strong> ${'*'.repeat(item.password.length)}<br>
                ${item.url ? `<strong>URL:</strong> ${this.escapeHtml(item.url)}<br>` : ''}
                <small>Создан: ${new Date(item.createdAt).toLocaleString()}</small><br><br>
                <button onclick="App.copyPassword('${item.id}')">Копировать пароль</button>
                <button onclick="App.showPassword('${item.id}')">Показать</button>
                <button onclick="App.deletePassword('${item.id}')">Удалить</button>
            `;
            listDiv.appendChild(div);
        });
    },

    copyPassword: function(id) {
        const item = Storage.getById(id);
        if (item) {
            navigator.clipboard.writeText(item.password)
                .then(() => alert('Пароль скопирован'))
                .catch(() => alert('Ошибка копирования'));
        }
    },

    showPassword: function(id) {
        const item = Storage.getById(id);
        if (item) {
            alert('Пароль: ' + item.password);
        }
    },

    deletePassword: function(id) {
        if (!confirm('Удалить этот пароль?')) return;

        Storage.delete(id);
        this.loadPasswords();
    },

    escapeHtml: function(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
};

document.addEventListener('DOMContentLoaded', () => {
    App.init();
});