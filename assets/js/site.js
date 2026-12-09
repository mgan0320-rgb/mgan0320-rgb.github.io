/* 미지안 건축사사무소 — 목록 필터 & 이미지 크게 보기 */

(function () {
  'use strict';

  /* ------------------------------------------------ 분류 필터 */
  var filterButtons = Array.prototype.slice.call(document.querySelectorAll('.filter'));
  var guideButtons = Array.prototype.slice.call(document.querySelectorAll('.cat-guide-item'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.post-card'));
  var featured = document.querySelector('.featured');
  var emptyNote = document.getElementById('filter-empty');

  function applyFilter(value) {
    var shown = 0;

    cards.forEach(function (card) {
      var match = value === '전체' || card.getAttribute('data-cat') === value;
      card.hidden = !match;
      if (match) shown += 1;
    });

    if (featured) {
      var fMatch = value === '전체' || featured.getAttribute('data-cat') === value;
      featured.hidden = !fMatch;
      if (fMatch) shown += 1;
    }

    if (emptyNote) emptyNote.hidden = shown > 0;

    filterButtons.forEach(function (btn) {
      btn.classList.toggle('is-active', btn.getAttribute('data-filter') === value);
    });

    guideButtons.forEach(function (btn) {
      var on = btn.getAttribute('data-filter') === value;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  filterButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      applyFilter(btn.getAttribute('data-filter'));
    });
  });

  // 분류 안내에서 고르면 칩과 같은 필터를 걸고, 목록 첫머리가 보이도록 살짝 내린다.
  guideButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      applyFilter(btn.getAttribute('data-filter'));
      var target = document.querySelector('.filters') || document.getElementById('post-grid');
      if (!target) return;
      var top = target.getBoundingClientRect().top + window.pageYOffset - 96;
      window.scrollTo({ top: top, behavior: 'smooth' });
    });
  });

  /* ------------------------------------------------ 이미지 크게 보기 */
  var figures = Array.prototype.slice.call(document.querySelectorAll('.post-body .post-figure'));
  if (!figures.length) return;

  var items = figures.map(function (fig) {
    var img = fig.querySelector('img');
    var cap = fig.querySelector('figcaption');
    return { src: img ? img.getAttribute('src') : '', alt: img ? img.getAttribute('alt') : '',
             caption: cap ? cap.textContent : '' };
  });

  var box = document.createElement('div');
  box.className = 'lightbox';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-modal', 'true');
  box.setAttribute('aria-label', '이미지 크게 보기');
  box.innerHTML =
    '<button class="lightbox-close" type="button" aria-label="닫기">&times;</button>' +
    '<button class="lightbox-btn prev" type="button" aria-label="이전 이미지">&#8249;</button>' +
    '<button class="lightbox-btn next" type="button" aria-label="다음 이미지">&#8250;</button>' +
    '<div class="lightbox-inner">' +
    '<img alt="" />' +
    '<p class="lightbox-caption"></p>' +
    '<p class="lightbox-count"></p>' +
    '</div>';
  document.body.appendChild(box);

  var bigImg = box.querySelector('.lightbox-inner img');
  var bigCap = box.querySelector('.lightbox-caption');
  var counter = box.querySelector('.lightbox-count');
  var current = 0;

  function show(index) {
    current = (index + items.length) % items.length;
    var item = items[current];
    bigImg.src = item.src;
    bigImg.alt = item.alt;
    bigCap.textContent = item.caption;
    counter.textContent = (current + 1) + ' / ' + items.length;
  }

  function open(index) {
    show(index);
    box.classList.add('is-open');
    document.body.classList.add('lightbox-open');
    box.querySelector('.lightbox-close').focus();
  }

  function close() {
    box.classList.remove('is-open');
    document.body.classList.remove('lightbox-open');
  }

  figures.forEach(function (fig, index) {
    var btn = fig.querySelector('.figure-zoom');
    if (btn) btn.addEventListener('click', function () { open(index); });
  });

  box.querySelector('.lightbox-close').addEventListener('click', close);
  box.querySelector('.lightbox-btn.prev').addEventListener('click', function () { show(current - 1); });
  box.querySelector('.lightbox-btn.next').addEventListener('click', function () { show(current + 1); });

  box.addEventListener('click', function (event) {
    if (event.target === box) close();
  });

  document.addEventListener('keydown', function (event) {
    if (!box.classList.contains('is-open')) return;
    if (event.key === 'Escape') close();
    else if (event.key === 'ArrowLeft') show(current - 1);
    else if (event.key === 'ArrowRight') show(current + 1);
  });
})();
