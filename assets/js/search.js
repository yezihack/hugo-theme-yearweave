// Search functionality using Fuse.js
(function() {
    'use strict';

    const searchInput = document.getElementById('search-input');
    const searchResults = document.getElementById('search-results');
    const searchStats = document.getElementById('search-stats');
    const searchEmpty = document.getElementById('search-empty');
    const searchPlaceholder = document.getElementById('search-placeholder');
    const clearButton = document.getElementById('clear-search');
    const historyBox = document.getElementById('search-history');
    const historyList = document.getElementById('search-history-list');
    const clearHistoryButton = document.getElementById('clear-history');

    // 如果不是搜索页面，直接返回
    if (!searchInput || !searchResults) return;

    const container = searchInput.closest('.search-container');
    const indexUrl = (container && container.dataset.searchIndex) || '/index.json';
    const rawTagBase = (container && container.dataset.tagBase) || '/tags/';
    const tagBase = rawTagBase.endsWith('/') ? rawTagBase : rawTagBase + '/';
    const history = window.SearchHistory || null;

    let fuse = null;
    let indexFailed = false;

    function escapeHtml(value) {
        return String(value == null ? '' : value)
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#39;');
    }

    // Load search index
    fetch(indexUrl)
        .then(response => {
            if (!response.ok) {
                throw new Error('Failed to load search index');
            }
            return response.json();
        })
        .then(data => {
            if (!Array.isArray(data)) {
                throw new Error('Invalid search index format');
            }
            if (typeof Fuse === 'undefined') {
                throw new Error('Fuse.js is not available');
            }

            // Initialize Fuse.js with fuzzy search options
            fuse = new Fuse(data, {
                keys: [
                    { name: 'title', weight: 0.4 },
                    { name: 'summary', weight: 0.3 },
                    { name: 'content', weight: 0.2 },
                    { name: 'tags', weight: 0.05 },
                    { name: 'categories', weight: 0.05 }
                ],
                threshold: 0.4,
                includeScore: true,
                includeMatches: true,
                minMatchCharLength: 2,
                ignoreLocation: true
            });
        })
        .catch(error => {
            console.error('Error loading search index:', error);
            indexFailed = true;
            if (searchPlaceholder) {
                searchPlaceholder.innerHTML = `
                    <svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round">
                        <circle cx="12" cy="12" r="10"></circle>
                        <line x1="12" y1="8" x2="12" y2="12"></line>
                        <line x1="12" y1="16" x2="12.01" y2="16"></line>
                    </svg>
                    <p>搜索索引加载失败</p>
                    <small>请刷新页面重试</small>
                `;
            }
            showHistory();
        });

    // Debounce function
    function debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    // Perform search
    function performSearch(query) {
        if (!fuse || !query.trim()) {
            showPlaceholder();
            return;
        }

        const results = fuse.search(query);
        displayResults(results);
    }

    // Display search results
    function displayResults(results) {
        searchPlaceholder.style.display = 'none';
        searchEmpty.style.display = 'none';
        hideHistory();

        if (results.length === 0) {
            searchStats.style.display = 'none';
            searchResults.innerHTML = '';
            searchEmpty.style.display = 'flex';
            return;
        }

        // Show stats
        searchStats.style.display = 'block';
        searchStats.innerHTML = `找到 <strong>${results.length}</strong> 篇相关文章`;

        // Render results
        const html = results.map(result => {
            const item = result.item;
            const score = (1 - result.score) * 100;

            // Highlight matched text in title
            let highlightedTitle = escapeHtml(item.title);
            if (result.matches) {
                const titleMatch = result.matches.find(m => m.key === 'title');
                if (titleMatch) {
                    highlightedTitle = highlightMatches(item.title, titleMatch.indices);
                }
            }

            // Get excerpt with highlighting
            let excerpt = escapeHtml(item.summary || String(item.content || '').substring(0, 200));
            if (result.matches) {
                const contentMatch = result.matches.find(m => m.key === 'content' || m.key === 'summary');
                if (contentMatch && contentMatch.indices && contentMatch.indices.length) {
                    excerpt = escapeHtml(getExcerpt(item.content || '', contentMatch.indices[0]));
                }
            }

            const tagLinks = item.tagLinks && typeof item.tagLinks === 'object' ? item.tagLinks : null;
            const tags = Array.isArray(item.tags)
                ? item.tags.map(tag => {
                    const href = (tagLinks && tagLinks[tag]) || (tagBase + encodeURIComponent(String(tag).toLowerCase()) + '/');
                    return `<a href="${escapeHtml(href)}" class="search-result-tag">${escapeHtml(tag)}</a>`;
                }).join('')
                : '';

            return `
                <article class="search-result-item" data-score="${score.toFixed(0)}">
                    <div class="search-result-header">
                        <a href="${escapeHtml(item.permalink)}" class="search-result-title">
                            ${highlightedTitle}
                        </a>
                        <span class="search-result-date">${escapeHtml(item.date)}</span>
                    </div>
                    <p class="search-result-excerpt">${excerpt}...</p>
                    <div class="search-result-meta">
                        ${tags}
                    </div>
                </article>
            `;
        }).join('');

        searchResults.innerHTML = html;
    }

    // Highlight matched text
    function highlightMatches(text, indices) {
        let result = '';
        let lastIndex = 0;

        indices.forEach(([start, end]) => {
            result += escapeHtml(text.substring(lastIndex, start));
            result += `<mark class="search-highlight">${escapeHtml(text.substring(start, end + 1))}</mark>`;
            lastIndex = end + 1;
        });

        result += escapeHtml(text.substring(lastIndex));
        return result;
    }

    // Get excerpt around match
    function getExcerpt(text, match) {
        const [start] = match;
        const excerptStart = Math.max(0, start - 80);
        const excerptEnd = Math.min(text.length, start + 120);

        let excerpt = text.substring(excerptStart, excerptEnd);
        if (excerptStart > 0) excerpt = '...' + excerpt;
        if (excerptEnd < text.length) excerpt = excerpt + '...';

        return excerpt;
    }

    // Search history
    function renderHistory() {
        if (!history || !historyBox || !historyList) return;

        const items = history.read();
        historyList.innerHTML = items.map(item => `
            <button type="button" class="search-history-chip" data-query="${escapeHtml(item)}">${escapeHtml(item)}</button>
        `).join('');
        historyBox.hidden = items.length === 0;
    }

    function showHistory() {
        renderHistory();
    }

    function hideHistory() {
        if (historyBox) historyBox.hidden = true;
    }

    function updateClearButton() {
        clearButton.style.display = searchInput.value ? 'flex' : 'none';
    }

    function recordHistory(query) {
        if (!history || !query || !query.trim()) return;
        history.add(query);
    }

    // Show placeholder
    function showPlaceholder() {
        if (indexFailed) {
            showHistory();
            return;
        }
        searchPlaceholder.style.display = 'flex';
        searchEmpty.style.display = 'none';
        searchStats.style.display = 'none';
        searchResults.innerHTML = '';
        showHistory();
    }

    // Event listeners
    searchInput.addEventListener('input', debounce(function(e) {
        updateClearButton();
        performSearch(e.target.value);
    }, 300));

    // Enter key to search and remember the query
    searchInput.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && !e.isComposing) {
            e.preventDefault();
            const query = e.target.value.trim();
            if (!query) return;
            recordHistory(query);
            performSearch(query);
        }
    });

    // Remember the query when leaving the input as well
    searchInput.addEventListener('change', function(e) {
        recordHistory(e.target.value);
    });

    // Clicking a result is also a completed search
    searchResults.addEventListener('click', function(e) {
        if (e.target.closest('.search-result-item')) {
            recordHistory(searchInput.value);
        }
    });

    // Click a history chip to search again
    if (historyList) {
        historyList.addEventListener('click', function(e) {
            const chip = e.target.closest('.search-history-chip');
            if (!chip) return;
            const query = chip.dataset.query;
            searchInput.value = query;
            updateClearButton();
            recordHistory(query);
            performSearch(query);
            searchInput.focus();
        });
    }

    // Clear all history
    if (clearHistoryButton) {
        clearHistoryButton.addEventListener('click', function() {
            if (history) history.clear();
            hideHistory();
            searchInput.focus();
        });
    }

    // Clear search
    clearButton.addEventListener('click', function() {
        searchInput.value = '';
        updateClearButton();
        showPlaceholder();
        searchInput.focus();
    });

    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // ESC to clear
        if (e.key === 'Escape' && document.activeElement === searchInput) {
            searchInput.value = '';
            updateClearButton();
            showPlaceholder();
        }

        // Ctrl+K or Cmd+K to focus search
        if ((e.ctrlKey || e.metaKey) && e.key && e.key.toLowerCase() === 'k') {
            e.preventDefault();
            searchInput.focus();
        }

        // / to focus search
        if (e.key === '/' && document.activeElement !== searchInput) {
            e.preventDefault();
            searchInput.focus();
        }
    });

    renderHistory();

})();
