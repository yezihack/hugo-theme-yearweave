/**
 * 返回顶部按钮功能
 * - 滚动300px后显示按钮
 * - 点击平滑滚动到顶部
 * - 节流优化性能
 */

(function() {
    'use strict';

    // 获取返回顶部按钮
    const backToTopButton = document.getElementById('back-to-top');

    if (!backToTopButton) {
        return;
    }

    // 显示/隐藏按钮的阈值（像素）
    const SHOW_THRESHOLD = 300;

    // 节流函数
    function throttle(func, wait) {
        let timeout;
        let lastRan;

        return function executedFunction() {
            const context = this;
            const args = arguments;

            if (!lastRan) {
                func.apply(context, args);
                lastRan = Date.now();
            } else {
                clearTimeout(timeout);
                timeout = setTimeout(function() {
                    if ((Date.now() - lastRan) >= wait) {
                        func.apply(context, args);
                        lastRan = Date.now();
                    }
                }, wait - (Date.now() - lastRan));
            }
        };
    }

    // 获取当前活跃的滚动位置（宽屏滚动 .wrapper，中屏滚动 .content.container，窄屏滚动 window）
    function getScrollTop() {
        const wrapper = document.querySelector('.wrapper');
        const contentContainer = document.querySelector('.content.container');
        return Math.max(
            wrapper ? wrapper.scrollTop : 0,
            contentContainer ? contentContainer.scrollTop : 0,
            window.pageYOffset || document.documentElement.scrollTop || 0
        );
    }

    // 检查滚动位置并显示/隐藏按钮
    function checkScrollPosition() {
        const scrollTop = getScrollTop();

        // 根据滚动位置显示或隐藏按钮
        if (scrollTop > SHOW_THRESHOLD) {
            backToTopButton.classList.add('show');
        } else {
            backToTopButton.classList.remove('show');
        }
    }

    // 平滑滚动到顶部
    function scrollToTop() {
        const options = { top: 0, behavior: 'smooth' };
        const wrapper = document.querySelector('.wrapper');
        const contentContainer = document.querySelector('.content.container');

        if (wrapper && wrapper.scrollTop > 0) {
            if (wrapper.scrollTo) wrapper.scrollTo(options);
            else wrapper.scrollTop = 0;
        }
        if (contentContainer && contentContainer.scrollTop > 0) {
            if (contentContainer.scrollTo) contentContainer.scrollTo(options);
            else contentContainer.scrollTop = 0;
        }
        window.scrollTo(options);
    }

    // 使用节流优化滚动事件
    const throttledCheckScroll = throttle(checkScrollPosition, 100);

    // 同时监听所有可能的滚动容器
    const wrapper = document.querySelector('.wrapper');
    const contentContainer = document.querySelector('.content.container');
    if (wrapper) wrapper.addEventListener('scroll', throttledCheckScroll, { passive: true });
    if (contentContainer) contentContainer.addEventListener('scroll', throttledCheckScroll, { passive: true });
    window.addEventListener('scroll', throttledCheckScroll, { passive: true });

    // 监听按钮点击事件
    backToTopButton.addEventListener('click', function(e) {
        e.preventDefault();
        scrollToTop();

        // 触发点击反馈
        this.style.transform = 'translateY(-2px) scale(0.95)';
        setTimeout(() => {
            this.style.transform = '';
        }, 200);
    });

    // 页面加载时检查一次滚动位置
    checkScrollPosition();

})();

