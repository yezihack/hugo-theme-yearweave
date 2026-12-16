// Global search shortcut - Ctrl+K or /
(function() {
    'use strict';

    function getSearchUrl() {
        const link = document.querySelector('.sidebar-search-box, .gallery-search');
        return (link && link.getAttribute('href')) || '/search/';
    }

    document.addEventListener('keydown', function(e) {
        // 搜索页由 search.js 处理聚焦，避免快捷键触发整页跳转
        if (document.getElementById('search-input')) return;

        // Ctrl+K (Windows/Linux) or Cmd+K (Mac)
        if ((e.ctrlKey || e.metaKey) && e.key && e.key.toLowerCase() === 'k') {
            e.preventDefault();
            window.location.href = getSearchUrl();
            return;
        }

        // Forward slash / - but not when typing in input fields
        if (e.key === '/' && !isTyping()) {
            e.preventDefault();
            window.location.href = getSearchUrl();
            return;
        }
    });

    function isTyping() {
        const activeElement = document.activeElement;
        if (!activeElement || !activeElement.tagName) return false;
        const tagName = activeElement.tagName.toLowerCase();

        return (
            tagName === 'input' ||
            tagName === 'textarea' ||
            tagName === 'select' ||
            activeElement.isContentEditable
        );
    }

})();

