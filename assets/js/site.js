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
      // 움직임 줄이기를 켠 기기에서는 부드러운 스크롤 대신 바로 이동한다.
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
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

/* ------------------------------------------------ 조회수 · 좋아요 (Google Apps Script) */
/*
  글 하단의 <section class="post-react" data-api data-slug data-title> 위젯을 채운다.
  - 조회수: 브라우저 세션마다 그 글을 한 번만 기록한다(sessionStorage). 서버도 session_id 로 한 번 더 막는다.
  - 좋아요: 기기(localStorage)마다 한 번. 이미 누른 글은 눌린 상태로 보이고 다시 세지 않는다.
  - data-api 가 비어 있거나 배포 주소가 아니면 아무 것도 하지 않는다(배포 전 사이트가 조용해야 한다).
  - Apps Script 는 교차 출처라 POST 응답을 읽지 않는다(mode:'no-cors'). 숫자는 JSONP GET 으로 다시 읽어 맞춘다.
*/
(function () {
  'use strict';

  var box = document.querySelector('.post-react');
  if (!box) return;

  var api = (box.getAttribute('data-api') || '').trim();
  if (!api || api.indexOf('script.google.com') === -1) return;

  var slug = box.getAttribute('data-slug') || '';
  if (!slug) return;

  var title = box.getAttribute('data-title') || document.title;
  var viewsEl = box.querySelector('[data-role="views"]');
  var heartsEl = box.querySelector('[data-role="hearts"]');
  var heartBtn = box.querySelector('[data-role="heart"]');

  var VIEW_KEY = 'mijian:view:' + slug;
  var HEART_KEY = 'mijian:heart:' + slug;
  var SID_KEY = 'mijian:sid';

  function store(kind) {
    try { return kind === 'local' ? window.localStorage : window.sessionStorage; } catch (e) { return null; }
  }

  function read(kind, key) {
    var s = store(kind);
    try { return s ? s.getItem(key) : null; } catch (e) { return null; }
  }

  function write(kind, key, value) {
    var s = store(kind);
    try { if (s) s.setItem(key, value); } catch (e) {}
  }

  function sessionId() {
    var id = read('session', SID_KEY);
    if (!id) {
      id = 's' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
      write('session', SID_KEY, id);
    }
    return id;
  }

  function deviceKind() {
    var ua = navigator.userAgent || '';
    if (/Mobi|Android|iPhone|iPod|iPad/i.test(ua)) return 'mobile';
    if (window.matchMedia && window.matchMedia('(max-width: 760px)').matches) return 'mobile';
    return 'desktop';
  }

  function referrer() {
    var ref = document.referrer || '';
    return ref.length > 300 ? ref.slice(0, 300) : ref;
  }

  function number(value) {
    var n = Number(value);
    if (!isFinite(n) || n < 0) n = 0;
    return n.toLocaleString('ko-KR');
  }

  function paint(views, hearts) {
    if (viewsEl && typeof views !== 'undefined') viewsEl.textContent = number(views);
    if (heartsEl && typeof hearts !== 'undefined') heartsEl.textContent = number(hearts);
  }

  function jsonp(url, done) {
    var name = 'mijianCb' + Math.floor(Math.random() * 1e9);
    var script = document.createElement('script');
    var finished = false;

    function finish(data) {
      if (finished) return;
      finished = true;
      try { delete window[name]; } catch (e) { window[name] = undefined; }
      if (script.parentNode) script.parentNode.removeChild(script);
      done(data || null);
    }

    window[name] = finish;
    script.onerror = function () { finish(null); };
    window.setTimeout(function () { finish(null); }, 8000);
    script.src = url + (url.indexOf('?') === -1 ? '?' : '&') + 'callback=' + name;
    document.head.appendChild(script);
  }

  function send(payload) {
    try {
      if (window.fetch && window.URLSearchParams) {
        var body = new URLSearchParams();
        Object.keys(payload).forEach(function (k) { body.set(k, payload[k] == null ? '' : String(payload[k])); });
        window.fetch(api, { method: 'POST', mode: 'no-cors', body: body, keepalive: true })
          .catch(function () { beacon(payload); });
        return;
      }
    } catch (e) {}
    beacon(payload);
  }

  // fetch 가 막힌 브라우저를 위한 대비책: 1×1 이미지 요청(GET)으로도 같은 기록을 남긴다.
  function beacon(payload) {
    var qs = Object.keys(payload).map(function (k) {
      return encodeURIComponent(k) + '=' + encodeURIComponent(payload[k] == null ? '' : String(payload[k]));
    }).join('&');
    var img = new Image();
    img.src = api + '?action=hit&' + qs;
  }

  function refresh() {
    jsonp(api + '?action=stats&slug=' + encodeURIComponent(slug), function (data) {
      if (!data || !data.ok) return;
      paint(data.views, data.hearts);
    });
  }

  function payload(eventType) {
    return {
      slug: slug,
      title: title,
      event_type: eventType,
      referrer: referrer(),
      device: deviceKind(),
      session_id: sessionId()
    };
  }

  function label(node, value) {
    var el = node ? node.querySelector('.post-react-lbl') : null;
    if (el) el.textContent = value;
  }

  // 이미 좋아요를 눌러 둔 기기면 눌린 상태로 보여 준다.
  if (read('local', HEART_KEY)) {
    if (heartBtn) {
      heartBtn.setAttribute('aria-pressed', 'true');
      heartBtn.classList.add('is-on');
      label(heartBtn, '좋아요 했어요');
    }
  }

  // 조회수는 세션마다 한 번. 방금 보낸 기록이 반영된 뒤 숫자를 읽도록 잠깐 기다렸다가 갱신한다.
  var sentView = false;
  if (!read('session', VIEW_KEY)) {
    write('session', VIEW_KEY, String(Date.now()));
    send(payload('view'));
    sentView = true;
  }

  if (heartBtn) {
    heartBtn.addEventListener('click', function () {
      if (read('local', HEART_KEY)) return;
      write('local', HEART_KEY, String(Date.now()));
      heartBtn.setAttribute('aria-pressed', 'true');
      heartBtn.classList.add('is-on');
      label(heartBtn, '좋아요 했어요');
      heartBtn.classList.add('is-bump');
      window.setTimeout(function () { heartBtn.classList.remove('is-bump'); }, 420);

      var shown = heartsEl ? Number(heartsEl.textContent.replace(/[^0-9]/g, '')) : 0;
      if (heartsEl && shown >= 0) heartsEl.textContent = number(shown + 1);

      send(payload('heart'));
      window.setTimeout(refresh, 1500);
    });
  }
  if (sentView) {
    window.setTimeout(refresh, 1800);
  } else {
    refresh();
  }
})();

/* ------------------------------------------------ 댓글 (Google Apps Script) */
/*
  글 하단 <section class="post-comments" data-api data-slug data-title> 영역을 채운다.
  - 목록: JSONP GET ?action=comments
  - 등록: 짧은 댓글은 JSONP GET ?action=comment_add 로 응답까지 받아 바로 그리고,
    URL 이 길어지는 긴 댓글은 POST(no-cors)로 보낸 뒤 목록을 다시 읽는다.
  - 화면에는 textContent 로만 넣으므로 댓글에 섞인 태그·스크립트가 실행되지 않는다.
*/
(function () {
  'use strict';

  var box = document.querySelector('.post-comments');
  if (!box) return;

  var api = (box.getAttribute('data-api') || '').trim();
  if (!api || api.indexOf('script.google.com') === -1) { box.hidden = true; return; }

  var slug = box.getAttribute('data-slug') || '';
  if (!slug) { box.hidden = true; return; }

  var title = box.getAttribute('data-title') || document.title;
  var form = box.querySelector('[data-role="form"]');
  var authorInput = box.querySelector('[data-role="author"]');
  var contentInput = box.querySelector('[data-role="content"]');
  var submitBtn = box.querySelector('[data-role="submit"]');
  var msg = box.querySelector('[data-role="message"]');
  var list = box.querySelector('[data-role="list"]');
  var empty = box.querySelector('[data-role="empty"]');
  var countEl = box.querySelector('[data-role="count"]');
  var SID_KEY = 'mijian:sid';

  function sessionId() {
    try {
      var id = window.sessionStorage.getItem(SID_KEY);
      if (!id) {
        id = 's' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
        window.sessionStorage.setItem(SID_KEY, id);
      }
      return id;
    } catch (e) { return ''; }
  }

  function deviceKind() {
    var ua = navigator.userAgent || '';
    if (/Mobi|Android|iPhone|iPod|iPad/i.test(ua)) return 'mobile';
    if (window.matchMedia && window.matchMedia('(max-width: 760px)').matches) return 'mobile';
    return 'desktop';
  }

  function jsonp(url, done) {
    var name = 'mijianCmt' + Math.floor(Math.random() * 1e9);
    var script = document.createElement('script');
    var finished = false;

    function finish(data) {
      if (finished) return;
      finished = true;
      try { delete window[name]; } catch (e) { window[name] = undefined; }
      if (script.parentNode) script.parentNode.removeChild(script);
      done(data || null);
    }

    window[name] = finish;
    script.onerror = function () { finish(null); };
    window.setTimeout(function () { finish(null); }, 9000);
    script.src = url + (url.indexOf('?') === -1 ? '?' : '&') + 'callback=' + name;
    document.head.appendChild(script);
  }

  function message(value, kind) {
    if (!msg) return;
    msg.textContent = value || '';
    msg.className = 'comment-msg' + (kind ? ' is-' + kind : '');
  }

  function timeText(stamp) {
    var m = String(stamp || '').match(/^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})/);
    if (!m) return String(stamp || '');
    return m[2] + '.' + m[3] + ' ' + m[4] + ':' + m[5];
  }

  function node(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (typeof text === 'string') n.textContent = text;
    return n;
  }

  function render(items) {
    if (!list) return;
    while (list.firstChild) list.removeChild(list.firstChild);
    items.forEach(function (c) {
      var li = node('li', 'comment-item');
      var head = node('div', 'comment-meta');
      head.appendChild(node('span', 'comment-author', c.author || '익명'));
      var time = node('time', 'comment-time', timeText(c.timestamp));
      if (c.timestamp) time.setAttribute('datetime', String(c.timestamp).replace(' ', 'T') + '+09:00');
      head.appendChild(time);
      li.appendChild(head);
      li.appendChild(node('p', 'comment-text', c.content || ''));
      list.appendChild(li);
    });
    if (empty) empty.hidden = items.length > 0;
    if (countEl) countEl.textContent = items.length.toLocaleString('ko-KR');
  }

  function refresh() {
    jsonp(api + '?action=comments&slug=' + encodeURIComponent(slug) + '&_=' + Date.now(), function (data) {
      if (!data || !data.ok) {
        message('댓글을 불러오지 못했습니다. 잠시 뒤 새로고침해 주세요.', 'error');
        return;
      }
      render(data.comments || []);
      if (msg && msg.textContent.indexOf('등록 중') === 0) message('');
    });
  }

  function sendLong(payload) {
    try {
      var body = new URLSearchParams();
      Object.keys(payload).forEach(function (k) {
        body.set(k, payload[k] == null ? '' : String(payload[k]));
      });
      window.fetch(api, { method: 'POST', mode: 'no-cors', body: body }).catch(function () {});
    } catch (e) {}
    window.setTimeout(refresh, 900);
    window.setTimeout(refresh, 2600);
  }

  if (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (submitBtn && submitBtn.disabled) return;

      var content = contentInput ? contentInput.value.trim() : '';
      if (!content) {
        message('댓글 내용을 적어 주세요.', 'error');
        if (contentInput) contentInput.focus();
        return;
      }
      if (content.length > 1000) {
        message('댓글은 1,000자까지 쓸 수 있습니다.', 'error');
        return;
      }

      var payload = {
        action: 'comment_add',
        slug: slug,
        title: title,
        author: authorInput ? authorInput.value : '',
        content: content,
        device: deviceKind(),
        session_id: sessionId()
      };

      var query = Object.keys(payload).map(function (k) {
        return encodeURIComponent(k) + '=' + encodeURIComponent(payload[k] == null ? '' : String(payload[k]));
      }).join('&');
      var url = api + '?' + query;

      if (submitBtn) submitBtn.disabled = true;
      message('등록 중…');

      if (url.length <= 6000) {
        jsonp(url, function (data) {
          if (submitBtn) submitBtn.disabled = false;
          if (!data) { sendLong(payload); return; }
          if (!data.ok) { message(data.error || '등록하지 못했습니다.', 'error'); return; }
          if (contentInput) contentInput.value = '';
          render(data.comments || []);
          message(data.duplicate ? '이미 남긴 댓글입니다.' : '댓글을 남겼습니다. 감사합니다.', 'ok');
        });
      } else {
        sendLong(payload);
        if (contentInput) contentInput.value = '';
        message('등록 중… 잠시 뒤 목록에 나타납니다.');
        window.setTimeout(function () { if (submitBtn) submitBtn.disabled = false; }, 1200);
      }
    });
  }

  refresh();
})();
