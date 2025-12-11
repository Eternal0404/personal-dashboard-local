const themes = ['light', 'dark', 'neon-purple'];
let currentTheme = localStorage.getItem('theme') || 'light';

function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
}

applyTheme(currentTheme);

document.getElementById('theme-toggle').addEventListener('click', () => {
    const currentIndex = themes.indexOf(currentTheme);
    currentTheme = themes[(currentIndex + 1) % themes.length];
    applyTheme(currentTheme);
    localStorage.setItem('theme', currentTheme);
});