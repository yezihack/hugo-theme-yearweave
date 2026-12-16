/* 文章列表：点击年份标题栏折叠/展开该年度文章；
   右栏年份跳转：同页存在目标年份时原地展开并滚动，跨页（如首页点击年份）交由浏览器跳转到 /posts/#posts-YYYY 后自动展开定位。 */
(function () {
  'use strict';

  var timeline = document.querySelector('.posts-timeline');
  if (!timeline) return;

  function normalizePath(path) {
    var trimmed = (path || '/').replace(/\/+$/, '');
    return trimmed === '' ? '/' : trimmed;
  }

  function openYear(section) {
    if (!section.classList.contains('is-collapsed')) return;
    section.classList.remove('is-collapsed');
    var header = section.querySelector('.year-header');
    if (header) header.setAttribute('aria-expanded', 'true');
  }

  function goToYear(year, instant) {
    var section = timeline.querySelector('.year-section[data-year="' + year + '"]');
    if (!section) return false;
    openYear(section);
    var target = section;
    window.requestAnimationFrame(function () {
      try {
        target.scrollIntoView({ behavior: instant ? 'auto' : 'smooth', block: 'start' });
      } catch (e) {
        target.scrollIntoView();
      }
    });
    return true;
  }

  timeline.addEventListener('click', function (event) {
    var header = event.target.closest('.year-header');
    if (!header || !timeline.contains(header)) return;

    var section = header.closest('.year-section');
    if (!section) return;

    var collapsed = section.classList.toggle('is-collapsed');
    header.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
  });

  document.addEventListener('click', function (event) {
    var link = event.target.closest('.page-rail a[href*="#posts-"]');
    if (!link) return;
    var href = link.getAttribute('href') || '';
    var match = href.match(/#posts-(\d{4})$/);
    if (!match) return;

    var targetUrl;
    try {
      targetUrl = new URL(link.href, window.location.href);
    } catch (e) {
      return;
    }

    var samePage = targetUrl.origin === window.location.origin &&
      normalizePath(targetUrl.pathname) === normalizePath(window.location.pathname);
    var targetSection = timeline.querySelector('.year-section[data-year="' + match[1] + '"]');

    /* 跨页（例如首页点击年份跳往 /posts/#posts-2024）或当前页没有该年份时，放行原生导航 */
    if (!samePage || !targetSection) return;

    event.preventDefault();
    if (history.replaceState) history.replaceState(null, '', '#posts-' + match[1]);
    goToYear(match[1], false);
  });

  function applyHash() {
    var match = (window.location.hash || '').match(/^#posts-(\d{4})$/);
    if (match) goToYear(match[1], false);
  }

  window.addEventListener('hashchange', applyHash);
  window.addEventListener('load', applyHash);
  if (document.readyState !== 'loading') applyHash();
})();
