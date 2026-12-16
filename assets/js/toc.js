/*
    Table of Contents scrollspy navigation.
    Supports both window scrolling and wide-screen .wrapper container scrolling.
*/
(function () {
    'use strict';

    window.addEventListener('DOMContentLoaded', function () {
        const post = document.querySelector('.post');
        const tocNav = document.querySelector("nav[id='TableOfContents']");
        if (!post || !tocNav) return;

        const contents = document.getElementById('contents');
        if (contents) {
            contents.textContent = 'Contents';
        }

        const headings = Array.prototype.slice.call(
            post.querySelectorAll('h1[id], h2[id], h3[id], h4[id], h5[id], h6[id]')
        );
        const tocItems = Array.prototype.slice.call(tocNav.querySelectorAll('li'));
        if (!headings.length || !tocItems.length) return;

        const linkById = new Map();
        tocNav.querySelectorAll('a[href^="#"]').forEach(function (link) {
            const rawHash = link.getAttribute('href').slice(1);
            if (!rawHash) return;
            linkById.set(rawHash, link);
            try {
                linkById.set(decodeURIComponent(rawHash), link);
            } catch (e) {
                // Keep raw hash mapping when URI decoding fails.
            }
        });

        let activeId = null;
        let ticking = false;

        function setActive(id) {
            if (!id || id === activeId) return;
            activeId = id;
            tocItems.forEach(function (node) {
                node.classList.remove('active');
                node.classList.add('inactive');
            });
            const activeLink = linkById.get(id);
            if (activeLink && activeLink.parentElement) {
                activeLink.parentElement.classList.remove('inactive');
                activeLink.parentElement.classList.add('active');
            }
        }

        function updateActive() {
            ticking = false;
            let chosen = headings[0];
            for (let i = 0; i < headings.length; i++) {
                const rect = headings[i].getBoundingClientRect();
                if (rect.top <= 120) {
                    chosen = headings[i];
                } else {
                    break;
                }
            }
            if (chosen) {
                setActive(chosen.getAttribute('id'));
            }
        }

        function onScroll() {
            if (ticking) return;
            ticking = true;
            window.requestAnimationFrame(updateActive);
        }

        const wrapper = document.querySelector('.wrapper');
        const content = document.querySelector('.content.container');
        if (wrapper) wrapper.addEventListener('scroll', onScroll, { passive: true });
        if (content) content.addEventListener('scroll', onScroll, { passive: true });
        window.addEventListener('scroll', onScroll, { passive: true });
        window.addEventListener('resize', onScroll, { passive: true });

        updateActive();
    });
})();


