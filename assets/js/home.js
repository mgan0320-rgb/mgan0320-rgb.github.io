/* 미지안 건축사사무소 — 홈 기록 아카이브 · 검색 (v3)
   - 서버가 그려 둔 기록 카드(.rec)를 분류 탭 · 세부 분야 칩 · 더 보기로 걸러 보여 준다.
   - 카드를 누르면 그 분류로 아카이브가 걸러지고 부드럽게 이동한다.
   - 검색 오버레이: 440편 전체를 제목·장소·분류·요약·번호에서 즉시 찾는다.
     (개수·지우기·추천어·Esc·초점 가둠·배경 스크롤 잠금)
*/
(function () {
  'use strict';

  var $ = function (s, root) { return (root || document).querySelector(s); };
  var $$ = function (s, root) { return Array.prototype.slice.call((root || document).querySelectorAll(s)); };
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  var PAGE = window.matchMedia('(max-width: 640px)').matches ? 8 : 12;
  var SPAGE = 30;
  var SUB_TABS = window.MIJIAN_SUB_TABS || {};

  var ALIASES = {
    '양성화': '위반건축물 양성화', '정기점검': '건축물 정기점검', '해체': '해체·석면', '석면': '해체·석면',
    '석면감리': '해체·석면', '감리': '해체·석면', '해체감리': '해체·석면', '공사감리': '해체·석면',
    'VE': '설계·실무', '설계 VE': '설계·실무', 'AI': 'AI·자동화', '피클': 'AI·자동화', '클로드': 'AI·자동화', '연구': '학술·연구 아카이브'
  };

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function escRe(s) { return String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function norm(s) { return String(s == null ? '' : s).toLowerCase().replace(/\s+/g, ' ').trim(); }

  /* ================= 기록 카드 색인 ================= */
  var tabs = $('#tabs');
  var tabsBar = $('.tabs-bar');
  var ink = $('#tab-ink');
  var subtabs = $('#subtabs');
  var list = $('#records-list');
  var countEl = $('#records-count');
  var moreBtn = $('#more-btn');

  if (tabs && list && countEl && moreBtn) {
    var cards = $$('.rec', list);
    var items = cards.map(function (card) {
      var d = card.dataset;
      return {
        card: card, t: d.topic || '', s: d.sub || '',
        noAll: d.noAll || '', noCat: d.noCat || '', noSub: d.noSub || '',
        title: d.title || '', place: d.place || '', sum: d.sum || '',
        img: d.img || '', href: d.href || ''
      };
    });

    var state = { topic: '', sub: '', shown: PAGE, view: items };

    function filtered() {
      return items.filter(function (it) {
        if (state.topic && it.t !== state.topic) return false;
        if (state.topic && state.sub && it.s !== state.sub) return false;
        return true;
      });
    }

    function paint() {
      var n = state.view.length;
      var shownCount = 0;
      for (var i = 0; i < items.length; i++) items[i].card.hidden = true;
      for (var j = 0; j < n && j < state.shown; j++) {
        var it = state.view[j];
        it.card.hidden = false;
        var noEl = it.card.querySelector('.rec-no');
        if (noEl) {
          var num = state.sub ? it.noSub : (state.topic ? it.noCat : it.noAll);
          noEl.textContent = '#' + num;
        }
        shownCount++;
      }
      var label = state.topic ? (state.sub ? state.topic + ' · ' + state.sub : state.topic) : '전체';
      countEl.textContent = label + ' ' + n + '편 가운데 ' + shownCount + '편';
      var done = state.shown >= n;
      moreBtn.disabled = done;
      moreBtn.textContent = done ? '모두 보았습니다' : '더 보기';
      if (!done) moreBtn.setAttribute('aria-label', '더 보기 — 남은 ' + (n - shownCount) + '편');
      else moreBtn.removeAttribute('aria-label');
    }

    function moveInk() {
      if (!ink) return;
      var active = tabs.querySelector('.tab[aria-pressed="true"]');
      if (!active) return;
      ink.style.width = active.offsetWidth + 'px';
      ink.style.transform = 'translateX(' + active.offsetLeft + 'px)';
      if (tabs.scrollWidth > tabs.clientWidth + 4) {
        var target = active.offsetLeft - (tabs.clientWidth - active.offsetWidth) / 2;
        tabs.scrollTo({ left: Math.max(0, target), behavior: reduceMotion.matches ? 'auto' : 'smooth' });
      }
    }

    function buildSubtabs() {
      if (!subtabs) return;
      var names = SUB_TABS[state.topic] || [];
      if (!names.length) {
        subtabs.hidden = true;
        subtabs.innerHTML = '';
        return;
      }
      subtabs.hidden = false;
      var inTopic = items.filter(function (it) { return it.t === state.topic; });
      var html = '<button type="button" class="subtab" value="" aria-pressed="' + (state.sub === '' ? 'true' : 'false') + '">전체 <span class="sub-n">' + inTopic.length + '</span></button>';
      names.forEach(function (name) {
        var c = inTopic.filter(function (it) { return it.s === name; }).length;
        html += '<button type="button" class="subtab" value="' + esc(name) + '" aria-pressed="' + (state.sub === name ? 'true' : 'false') + '">' + esc(name) + ' <span class="sub-n">' + c + '</span></button>';
      });
      subtabs.innerHTML = html;
    }

    function syncServices() {
      $$('.svc-card').forEach(function (a) {
        if (state.topic && a.getAttribute('data-axis') === state.topic) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    }

    function selectTopic(value, opts) {
      state.topic = value || '';
      state.sub = '';
      state.shown = PAGE;
      state.view = filtered();
      $$('.tab', tabs).forEach(function (b) {
        b.setAttribute('aria-pressed', String((b.getAttribute('data-topic') || '') === state.topic));
      });
      buildSubtabs();
      syncServices();
      moveInk();
      paint();
      if (opts && opts.scroll) {
        var target = document.getElementById('records');
        if (target) target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
      }
    }

    tabs.addEventListener('click', function (e) {
      var b = e.target.closest('.tab');
      if (!b) return;
      selectTopic(b.getAttribute('data-topic') || '');
    });

    if (subtabs) {
      subtabs.addEventListener('click', function (e) {
        var b = e.target.closest('.subtab');
        if (!b) return;
        state.sub = b.value || '';
        state.shown = PAGE;
        state.view = filtered();
        $$('.subtab', subtabs).forEach(function (x) {
          x.setAttribute('aria-pressed', String(x.value === state.sub));
        });
        paint();
      });
    }

    moreBtn.addEventListener('click', function () {
      if (moreBtn.disabled) return;
      state.shown = Math.min(state.shown + PAGE, state.view.length);
      paint();
      if (moreBtn.disabled) countEl.focus();
    });

    $$('.svc-card').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        selectTopic(a.getAttribute('data-axis') || '', { scroll: true });
      });
    });

    window.addEventListener('resize', function () { moveInk(); });

    /* ================= 검색 오버레이 ================= */
    var searchPanel = $('#search-panel');
    var searchOpenBtn = $('#search-open');
    var searchCloseBtn = $('#search-close');
    var searchInput = $('#search-input');
    var searchReset = $('#search-reset');
    var searchCount = $('#search-count');
    var searchChips = $('#search-chips');
    var searchResults = $('#search-results');
    var searchMore = $('#search-more');
    var sel = { q: '', shown: SPAGE, items: [], terms: [], lastFocus: null };
    var SEARCH_DEFAULT = '전체 ' + items.length + '편 · 제목·장소·분류·요약에서 찾습니다';

    function searchHay(it) {
      return norm([it.t, it.s, it.noAll, it.title, it.place, it.sum].join(' '));
    }
    function recordSearch(q) {
      var terms = norm(q).split(' ').filter(Boolean);
      if (!terms.length) return { terms: [], items: [] };
      var found = items.filter(function (it) {
        var h = searchHay(it);
        for (var i = 0; i < terms.length; i++) if (h.indexOf(terms[i]) < 0) return false;
        return true;
      });
      return { terms: terms, items: found };
    }
    function highlight(text, terms) {
      var safe = esc(text);
      if (!terms.length) return safe;
      var re = new RegExp('(' + terms.slice().sort(function (a, b) { return b.length - a.length; }).map(escRe).join('|') + ')', 'gi');
      return safe.replace(re, '<mark>$1</mark>');
    }
    function searchRowHTML(it) {
      var place = (it.place && it.place !== it.t) ? it.place : '';
      var meta = highlight(it.t, sel.terms) + (it.s ? ' · ' + highlight(it.s, sel.terms) : '') + ' · #' + esc(it.noAll) + (place ? ' · ' + highlight(place, sel.terms) : '');
      var thumb = it.img
        ? '<span class="srow-thumb"><img src="' + esc(it.img) + '" alt="" width="1600" height="1000" loading="lazy" decoding="async"></span>'
        : '<span class="srow-thumb srow-thumb--none" aria-hidden="true"></span>';
      return '<a class="srow" href="' + esc(it.href) + '">' + thumb +
        '<span class="srow-body">' +
          '<span class="srow-meta">' + meta + '</span>' +
          '<span class="srow-title">' + highlight(it.title, sel.terms) + '</span>' +
          '<span class="srow-sum">' + esc(it.sum) + '</span>' +
        '</span></a>';
    }
    function paintSearch() {
      var total = sel.items.length;
      if (!sel.terms.length) {
        searchCount.textContent = SEARCH_DEFAULT;
        searchResults.innerHTML = '';
        searchReset.hidden = true;
        searchMore.hidden = true;
        return;
      }
      searchReset.hidden = false;
      var shown = sel.items.slice(0, sel.shown);
      searchCount.textContent = '검색 결과 ' + total + '편 (전체 ' + items.length + '편)';
      if (!total) {
        searchResults.innerHTML = '<p class="search-empty">‘' + esc(sel.q.trim()) + '’에 맞는 기록이 없습니다. 다른 말로 찾아보세요.</p>';
        searchMore.hidden = true;
        return;
      }
      searchResults.innerHTML = shown.map(searchRowHTML).join('');
      searchMore.hidden = sel.shown >= total;
      if (!searchMore.hidden) searchMore.setAttribute('aria-label', '검색 결과 더 보기 — 남은 ' + (total - shown.length) + '편');
      else searchMore.removeAttribute('aria-label');
    }
    function runSearch(resetShown) {
      sel.q = searchInput.value || '';
      if (resetShown) sel.shown = SPAGE;
      var res = recordSearch(sel.q);
      sel.terms = res.terms;
      sel.items = res.items;
      paintSearch();
    }

    function focusables() {
      return $$('button:not([disabled]):not([hidden]), input:not([type="hidden"]), a[href]', searchPanel).filter(function (el) {
        return el.getClientRects().length > 0;
      });
    }

    function openSearch(initialQuery) {
      if (!searchPanel.classList.contains('is-open')) {
        sel.lastFocus = document.activeElement;
        searchPanel.classList.add('is-open');
        searchPanel.setAttribute('aria-hidden', 'false');
        document.documentElement.style.overflow = 'hidden';
      }
      if (typeof initialQuery === 'string') searchInput.value = initialQuery;
      runSearch(true);
      window.setTimeout(function () { searchInput.focus(); }, 40);
    }
    function closeSearch() {
      if (!searchPanel.classList.contains('is-open')) return;
      searchPanel.classList.remove('is-open');
      searchPanel.setAttribute('aria-hidden', 'true');
      document.documentElement.style.overflow = '';
      if (sel.lastFocus && sel.lastFocus.focus) sel.lastFocus.focus();
    }

    if (searchPanel && searchOpenBtn) {
      searchOpenBtn.addEventListener('click', function () { openSearch(); });
      searchCloseBtn.addEventListener('click', closeSearch);
      searchInput.addEventListener('input', function () { runSearch(true); });
      searchReset.addEventListener('click', function () {
        searchInput.value = '';
        runSearch(true);
        searchInput.focus();
      });
      searchChips.addEventListener('click', function (e) {
        var c = e.target.closest('.chip');
        if (!c) return;
        searchInput.value = c.getAttribute('data-q') || '';
        runSearch(true);
        searchInput.focus();
      });
      searchMore.addEventListener('click', function () {
        sel.shown += SPAGE;
        paintSearch();
        if (searchMore.hidden) searchInput.focus();
      });
      searchResults.addEventListener('click', function (e) {
        if (e.target.closest('a')) closeSearch();
      });
      document.addEventListener('keydown', function (e) {
        var searchOpen = searchPanel.classList.contains('is-open');
        if (e.key === 'Escape') {
          if (searchOpen) { closeSearch(); return; }
          return;
        }
        if (e.key === 'Tab' && searchOpen) {
          var f = focusables();
          if (!f.length) return;
          var first = f[0], last = f[f.length - 1];
          if (e.shiftKey && (document.activeElement === first || document.activeElement === searchPanel)) {
            e.preventDefault(); last.focus();
          } else if (!e.shiftKey && document.activeElement === last) {
            e.preventDefault(); first.focus();
          }
        }
      });
    }

    /* ================= 시작 ================= */
    var params = new URLSearchParams(location.search);
    var qTopic = params.get('topic') || params.get('cat') || '';
    qTopic = ALIASES[qTopic] || qTopic;
    var valid = $$('.tab', tabs).some(function (b) { return (b.getAttribute('data-topic') || '') === qTopic; });
    if (qTopic && valid) {
      state.topic = qTopic;
      $$('.tab', tabs).forEach(function (b) {
        b.setAttribute('aria-pressed', String((b.getAttribute('data-topic') || '') === state.topic));
      });
      var qSub = params.get('sub') || '';
      if (qSub && (SUB_TABS[state.topic] || []).indexOf(qSub) >= 0) state.sub = qSub;
    }
    state.view = filtered();
    buildSubtabs();
    syncServices();
    paint();
    moveInk();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(moveInk);
    window.addEventListener('load', moveInk);

    var q = params.get('q');
    if (q && searchPanel && searchOpenBtn) openSearch(q);
  }
})();
