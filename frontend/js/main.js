const API_BASE = 'http://127.0.0.1:8000';

document.addEventListener('DOMContentLoaded', () => {
    // Tab switching
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));
            button.classList.add('active');
            const tab = button.dataset.tab;
            document.getElementById(tab).classList.add('active');
            localStorage.setItem('lastOpenedTab', tab);
        });
    });

    // Load last opened tab
    const lastTab = localStorage.getItem('lastOpenedTab') || 'notes';
    document.querySelector(`[data-tab="${lastTab}"]`)?.click();
});