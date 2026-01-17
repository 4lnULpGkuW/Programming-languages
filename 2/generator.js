const PasswordGenerator = {
    UPPERCASE: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    LOWERCASE: 'abcdefghijklmnopqrstuvwxyz',
    NUMBERS: '0123456789',
    SYMBOLS: '!@#$%^&*()_+-=[]{}|;:,.<>?',

    generate: function(options) {
        const length = options.length || 12;
        const useUppercase = options.uppercase !== false;
        const useLowercase = options.lowercase !== false;
        const useNumbers = options.numbers !== false;
        const useSymbols = options.symbols !== false;

        let chars = '';
        if (useUppercase) chars += this.UPPERCASE;
        if (useLowercase) chars += this.LOWERCASE;
        if (useNumbers) chars += this.NUMBERS;
        if (useSymbols) chars += this.SYMBOLS;

        if (chars === '') {
            chars = this.LOWERCASE;
        }

        let password = '';
        for (let i = 0; i < length; i++) {
            const randomIndex = Math.floor(Math.random() * chars.length);
            password += chars.charAt(randomIndex);
        }

        return password;
    },
};