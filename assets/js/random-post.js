/**
 * Random Post Navigation
 * 随机访问文章功能
 */

(function() {
    'use strict';

    // 获取所有文章列表
    async function fetchPosts(indexUrl) {
        try {
            const response = await fetch(indexUrl);
            if (!response.ok) {
                throw new Error('Failed to fetch posts');
            }
            const data = await response.json();
            return Array.isArray(data) ? data : [];
        } catch (error) {
            console.error('Error fetching posts:', error);
            return [];
        }
    }

    // 获取随机文章
    function getRandomPost(posts) {
        if (posts.length === 0) return null;
        const randomIndex = Math.floor(Math.random() * posts.length);
        return posts[randomIndex];
    }

    // 初始化随机文章按钮
    function initRandomPost() {
        const randomBtn = document.getElementById('random-post-btn');

        if (!randomBtn) {
            return;
        }

        const indexUrl = randomBtn.dataset.indexUrl || '/index.json';

        randomBtn.addEventListener('click', async (e) => {
            e.preventDefault();

            // 显示加载状态
            randomBtn.classList.add('loading');
            const textEl = randomBtn.querySelector('.random-text');
            const originalText = textEl ? textEl.textContent : '';
            if (textEl) textEl.textContent = '加载中...';
            randomBtn.disabled = true;

            try {
                const posts = await fetchPosts(indexUrl);

                if (posts.length === 0) {
                    if (textEl) textEl.textContent = '无文章';
                    setTimeout(() => {
                        if (textEl) textEl.textContent = originalText;
                        randomBtn.classList.remove('loading');
                        randomBtn.disabled = false;
                    }, 2000);
                    return;
                }

                const randomPost = getRandomPost(posts);

                if (randomPost && randomPost.permalink) {
                    window.location.href = randomPost.permalink;
                } else {
                    if (textEl) textEl.textContent = '出错了';
                    setTimeout(() => {
                        if (textEl) textEl.textContent = originalText;
                        randomBtn.classList.remove('loading');
                        randomBtn.disabled = false;
                    }, 2000);
                }
            } catch (error) {
                console.error('Error getting random post:', error);
                if (textEl) textEl.textContent = '出错了';
                randomBtn.classList.remove('loading');
                randomBtn.disabled = false;
                setTimeout(() => {
                    if (textEl) textEl.textContent = originalText;
                }, 2000);
            }
        });
    }

    // DOM 加载完成后初始化
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initRandomPost);
    } else {
        initRandomPost();
    }

})();

