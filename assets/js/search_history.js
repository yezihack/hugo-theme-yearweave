// Search history stored in the browser's localStorage.
(function (global) {
    'use strict';

    var STORAGE_KEY = 'kong-htop:search-history';
    var MAX_ITEMS = 10;
    var memoryItems = [];

    function getStorage() {
        try {
            return global.localStorage || null;
        } catch (e) {
            return null;
        }
    }

    function read() {
        var storage = getStorage();
        if (!storage) return memoryItems.slice();

        try {
            var value = JSON.parse(storage.getItem(STORAGE_KEY) || '[]');
            if (!Array.isArray(value)) return memoryItems.slice();
            memoryItems = value
                .filter(function (item) { return typeof item === 'string' && item.trim(); })
                .slice(0, MAX_ITEMS);
            return memoryItems.slice();
        } catch (e) {
            return memoryItems.slice();
        }
    }

    function add(query) {
        var normalized = String(query || '').trim();
        if (normalized.length < 2) return read();

        memoryItems = read().filter(function (item) {
            return item.toLowerCase() !== normalized.toLowerCase();
        });
        memoryItems.unshift(normalized);
        memoryItems = memoryItems.slice(0, MAX_ITEMS);

        var storage = getStorage();
        if (storage) {
            try {
                storage.setItem(STORAGE_KEY, JSON.stringify(memoryItems));
            } catch (e) {
                // Storage may be full or disabled; the in-memory copy still works.
            }
        }
        return memoryItems.slice();
    }

    function clear() {
        memoryItems = [];
        var storage = getStorage();
        if (storage) {
            try {
                storage.removeItem(STORAGE_KEY);
            } catch (e) {
                // Ignore storage failures.
            }
        }
        return [];
    }

    global.SearchHistory = {
        read: read,
        add: add,
        clear: clear
    };
})(typeof window !== 'undefined' ? window : globalThis);
