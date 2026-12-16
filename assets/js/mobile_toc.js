/* 窄屏目录抽屉：第三栏目录在窄屏收成正文里的「目录」按钮 */
(function () {
  'use strict';

  var toggle = document.querySelector('.mobile-toc-toggle');
  var backdrop = document.querySelector('.toc-backdrop');
  if (!toggle) return;

  function setOpen(open) {
    document.body.classList.toggle('toc-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  toggle.addEventListener('click', function () {
    setOpen(!document.body.classList.contains('toc-open'));
  });

  if (backdrop) {
    backdrop.addEventListener('click', function () { setOpen(false); });
  }

  var tocLinks = document.querySelectorAll('.article-toc a[href^="#"]');
  for (var i = 0; i < tocLinks.length; i++) {
    tocLinks[i].addEventListener('click', function () { setOpen(false); });
  }

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') setOpen(false);
  });

  var backToTop = document.querySelector('.toc-back-to-top');
  if (backToTop) {
    backToTop.addEventListener('click', function () {
      var scroller = document.querySelector('.wrapper');
      var options = { top: 0, behavior: 'smooth' };
      if (scroller && scroller.scrollHeight > scroller.clientHeight) {
        if (scroller.scrollTo) scroller.scrollTo(options);
        else scroller.scrollTop = 0;
      } else {
        window.scrollTo(options);
      }
      setOpen(false);
    });
  }
})();
