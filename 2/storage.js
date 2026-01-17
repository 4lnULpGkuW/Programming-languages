const Storage = {
    STORAGE_KEY: 'passwords',

    getAll: function() {
        const stored = localStorage.getItem(this.STORAGE_KEY);
        return stored ? JSON.parse(stored) : [];
    },

    saveAll: function(passwords) {
        localStorage.setItem(this.STORAGE_KEY, JSON.stringify(passwords));
    },

    add: function(login, password, url) {
        const passwords = this.getAll();
        const newPassword = {
            id: Date.now().toString(),
            login: login,
            password: password,
            url: url || '',
            createdAt: new Date().toISOString()
        };
        passwords.push(newPassword);
        this.saveAll(passwords);
        return newPassword;
    },

    getById: function(id) {
        const passwords = this.getAll();
        return passwords.find(p => p.id === id);
    },

    delete: function(id) {
        const passwords = this.getAll();
        const filtered = passwords.filter(p => p.id !== id);
        this.saveAll(filtered);
        return filtered;
    },

    update: function(id, login, password, url) {
        const passwords = this.getAll();
        const index = passwords.findIndex(p => p.id === id);
        if (index !== -1) {
            passwords[index] = {
                ...passwords[index],
                login: login,
                password: password,
                url: url || '',
                updatedAt: new Date().toISOString()
            };
            this.saveAll(passwords);
            return passwords[index];
        }
        return null;
    },

    clear: function() {
        localStorage.removeItem(this.STORAGE_KEY);
    }
};