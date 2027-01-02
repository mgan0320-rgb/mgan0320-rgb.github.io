/* 미지안 건축사사무소 — 공통 머리글 동작 (v3)
   - 홈: 표지 위 투명 머리글 → 60px 넘게 내리면 흰 바 (data-bg 는 대비 점검용 표시)
   - 상단 공지 띠 닫기
   - 모바일 메뉴 열기/닫기 · Esc 닫기
*/
(function () {
  'use strict';

  var head = document.getElementById('site-head');
  var menuBtn = document.getElementById('menu-btn');
  var menuPanel = document.getElementById('menu-panel');
  var mqDesktop = window.matchMedia('(min-width: 881px)');

  /* ================= 모바일 메뉴 ================= */
  function setMenu(open) {
    if (!menuBtn || !menuPanel) return;
    menuBtn.setAttribute('aria-expanded', String(open));
    menuPanel.classList.toggle('is-open', open);
  }

  if (menuBtn && menuPanel) {
    menuBtn.addEventListener('click', function () {
      setMenu(menuBtn.getAttribute('aria-expanded') !== 'true');
    });
    menuPanel.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false);
    });
    function onMqChange(e) { if (e.matches) setMenu(false); }
    if (mqDesktop.addEventListener) mqDesktop.addEventListener('change', onMqChange);
    else if (mqDesktop.addListener) mqDesktop.addListener(onMqChange);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menuPanel.classList.contains('is-open')) {
        setMenu(false);
        menuBtn.focus();
      }
    });
  }

  /* ================= 홈: 투명 → 흰 바 ================= */
  if (head && head.hasAttribute('data-transparent')) {
    var ticking = false;

    function syncHeader() {
      ticking = false;
      var scrolled = window.scrollY > 60;
      head.classList.toggle('is-scrolled', scrolled);
      if (scrolled) head.removeAttribute('data-bg');
      else head.setAttribute('data-bg', '#071d3a');
    }

    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(syncHeader); }
    }, { passive: true });
    syncHeader();

    var notice = document.getElementById('notice');
    var noticeClose = document.getElementById('notice-close');
    if (noticeClose && notice) {
      noticeClose.addEventListener('click', function () {
        document.body.classList.add('notice-off');
        notice.setAttribute('hidden', '');
        syncHeader();
        var brand = $('.brand', head);
        if (brand) brand.focus();
      });
    }
  }

  function $(sel, root) { return (root || document).querySelector(sel); }
})();
