(function() {
    'use strict';

    const btn = document.querySelector(".btn-light-dark");
    const moon = document.querySelector(".btn-light-dark .moon");
    const sun = document.querySelector(".btn-light-dark .sun");
    if (!btn || !moon || !sun) return;

    let themeFromLS = null;
    try {
        themeFromLS = localStorage.getItem("theme");
    } catch (e) {
        themeFromLS = null;
    }
    const themeFromHugo = document.body.classList.contains("dark-theme") ? "dark" : null;
    const currentTheme = themeFromLS ? themeFromLS : themeFromHugo;

    if (currentTheme === "dark") {
        document.body.classList.add("dark-theme");
        moon.style.display = 'none';
        sun.style.display = 'block';
    } else {
        document.body.classList.remove("dark-theme");
        moon.style.display = 'block';
        sun.style.display = 'none';
    }

    function syncRemarkTheme(theme) {
        const hasComments = document.getElementById("remark42");
        if (hasComments && window.REMARK42 && typeof window.REMARK42.changeTheme === "function") {
            window.REMARK42.changeTheme(theme);
        }
    }

    function applyTheme() {
        document.body.classList.toggle("dark-theme");
        const isDark = document.body.classList.contains("dark-theme");
        const theme = isDark ? "dark" : "light";

        moon.style.display = isDark ? 'none' : 'block';
        sun.style.display = isDark ? 'block' : 'none';
        syncRemarkTheme(theme);

        try {
            localStorage.setItem("theme", theme);
        } catch (e) {
            // Ignore storage failures in private browsing.
        }
    }

    btn.addEventListener("click", function () {
        const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

        if (!document.startViewTransition || prefersReducedMotion) {
            applyTheme();
            return;
        }

        document.startViewTransition(applyTheme);
    });
})();
