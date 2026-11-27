
document.addEventListener('DOMContentLoaded', () => {

    // =====================================
    // 1. EXISTING CONFIRMATION FEATURE
    // =====================================

    document.querySelectorAll('[data-confirm]').forEach(el => {
        el.addEventListener('click', event => {
            if (!confirm(el.dataset.confirm || 'Are you sure?')) {
                event.preventDefault();
            }
        });
    });


    // =====================================
    // 2. DAY AND NIGHT MODE
    // =====================================

    const toggle = document.querySelector('[data-theme-toggle]');
    const root = document.documentElement;

    if (!toggle) return;

    const icon = toggle.querySelector('[data-theme-icon]');

    // Load saved theme
    let savedTheme = 'light';

    try {
        savedTheme = localStorage.getItem('farmerconnect-theme') || 'light';
    } catch (error) {
        savedTheme = 'light';
    }


    // Apply theme
    function applyTheme(theme) {

        const isDark = theme === 'dark';

        root.setAttribute(
            'data-theme',
            isDark ? 'dark' : 'light'
        );

        // Change only the icon
        if (icon) {
            icon.textContent = isDark ? '☀️' : '🌙';
        }

        // Update accessibility label
        toggle.setAttribute(
            'aria-label',
            isDark ? 'Switch to light mode' : 'Switch to dark mode'
        );

        toggle.setAttribute(
            'title',
            isDark ? 'Switch to light mode' : 'Switch to dark mode'
        );

        toggle.setAttribute(
            'aria-pressed',
            isDark ? 'true' : 'false'
        );
    }


    // Apply saved theme when page opens
    applyTheme(savedTheme);


    // Toggle theme on button click
    toggle.addEventListener('click', () => {

        const currentTheme = root.getAttribute('data-theme');

        const nextTheme =
            currentTheme === 'dark' ? 'light' : 'dark';

        applyTheme(nextTheme);

        // Save theme in browser
        try {
            localStorage.setItem(
                'farmerconnect-theme',
                nextTheme
            );
        } catch (error) {
            // Theme remains active on the current page.
        }

    });

});
