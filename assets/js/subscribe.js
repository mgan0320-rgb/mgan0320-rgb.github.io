/*
  새 글 알림 구독란 (모든 페이지 하단 #subscribe)
  - 이메일을 Google Apps Script 웹앱(data-api)으로 POST 한다. (tools/newsletter/Code.gs)
  - 브라우저에서는 응답을 읽을 수 없으므로(no-cors) 결과는 확인 메일로 알린다.
  - 확인 메일의 링크를 눌러야 구독이 완료된다(이중 확인).
*/
(function () {
  'use strict';

  // ---- 전자책 배너 CTA 클릭 계측 ----
  // 기존 조회수·반응 백엔드(ANALYTICS, build.py)의 이벤트 스키마(event_type: 'view')를 그대로 쓴다.
  //  - 가상 슬러그 ebook-cta-newsletter / ebook-cta-contact 로 기록되어 /admin/ 글별 표에 '조회'로 집계된다.
  //  - 비차단: 클릭 동작(스크롤·포커스·링크 이동)을 막지 않고 fetch(no-cors, keepalive)로 보낸 뒤
  //    실패하면 1×1 이미지 비콘(action=hit)으로 대신한다. 같은 세션의 같은 슬러그는 서버가 중복으로 막는다.
  var banner = document.querySelector('.ebook-cta');
  var ctaApi = banner ? (banner.getAttribute('data-analytics-api') || '').trim() : '';
  if (ctaApi.indexOf('script.google.com') === -1) ctaApi = '';

  function ctaSessionId() {
    try {
      var id = window.sessionStorage.getItem('mijian:sid');
      if (!id) {
        id = 's' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
        window.sessionStorage.setItem('mijian:sid', id);
      }
      return id;
    } catch (e) { return ''; }
  }

  function ctaDevice() {
    var ua = navigator.userAgent || '';
    if (/Mobi|Android|iPhone|iPod|iPad/i.test(ua)) return 'mobile';
    if (window.matchMedia && window.matchMedia('(max-width: 760px)').matches) return 'mobile';
    return 'desktop';
  }

  function trackCta(slug, title) {
    if (!ctaApi || !slug) return;
    var payload = {
      slug: slug,
      title: title,
      event_type: 'view',
      referrer: (document.referrer || '').slice(0, 300),
      device: ctaDevice(),
      session_id: ctaSessionId()
    };
    function beacon() {
      var qs = Object.keys(payload).map(function (k) {
        return encodeURIComponent(k) + '=' + encodeURIComponent(payload[k] == null ? '' : String(payload[k]));
      }).join('&');
      var img = new Image();
      img.src = ctaApi + '?action=hit&' + qs;
    }
    try {
      if (window.fetch && window.URLSearchParams) {
        var body = new URLSearchParams();
        Object.keys(payload).forEach(function (k) { body.set(k, payload[k] == null ? '' : String(payload[k])); });
        window.fetch(ctaApi, { method: 'POST', mode: 'no-cors', body: body, keepalive: true }).catch(beacon);
        return;
      }
    } catch (e) {}
    beacon();
  }

  // '출간 알림 뉴스레터 구독' 버튼: 구독란으로 부드럽게 스크롤하고 이메일 칸에 포커스 + 클릭 계측
  var cta = document.querySelector('[data-ebook-subscribe]');
  if (cta) {
    cta.addEventListener('click', function (event) {
      trackCta(cta.getAttribute('data-cta-slug') || 'ebook-cta-newsletter', '전자책 배너 · 출간 알림 뉴스레터 구독 클릭');
      var section = document.getElementById('subscribe');
      if (!section) return;
      event.preventDefault();
      section.scrollIntoView({ behavior: 'smooth', block: 'center' });
      var input = document.getElementById('subscribe-email');
      if (input) window.setTimeout(function () { input.focus({ preventScroll: true }); }, 450);
    });
  }

  // '강의·컨설팅 문의' 버튼: /contact/ 로 이동하는 링크는 막지 않고 클릭만 기록한다.
  var contactCta = document.querySelector('[data-ebook-contact]');
  if (contactCta) {
    contactCta.addEventListener('click', function () {
      trackCta(contactCta.getAttribute('data-cta-slug') || 'ebook-cta-contact', '전자책 배너 · 강의·컨설팅 문의 클릭');
    });
  }

  var form = document.querySelector('.subscribe-form');
  if (!form) return;
  var api = (form.getAttribute('data-api') || '').trim();
  if (!api || api.indexOf('script.google.com') === -1) return;

  var email = form.querySelector('input[name="email"]');
  var agree = form.querySelector('input[name="agree"]');
  var trap = form.querySelector('input[name="website"]');
  var button = form.querySelector('button[type="submit"]');
  var msg = form.querySelector('.subscribe-msg');
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function say(text, kind) {
    msg.textContent = text;
    msg.className = 'subscribe-msg' + (kind ? ' is-' + kind : '');
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var value = (email.value || '').trim();
    if (!EMAIL_RE.test(value)) { say('이메일 주소를 다시 확인해 주세요.', 'error'); email.focus(); return; }
    if (!agree.checked) { say('개인정보 수집·이용에 동의해 주세요.', 'error'); agree.focus(); return; }

    var body = new URLSearchParams();
    body.set('action', 'subscribe');
    body.set('email', value);
    body.set('website', trap ? trap.value : '');
    body.set('page', location.pathname);

    button.disabled = true;
    say('신청하는 중입니다…', '');
    window.fetch(api, { method: 'POST', mode: 'no-cors', body: body })
      .then(function () {
        form.reset();
        say('확인 메일을 보냈습니다. 메일의 [구독 확인] 버튼을 누르면 구독이 완료됩니다. (스팸함도 확인해 주세요)', 'ok');
      })
      .catch(function () {
        say('신청이 전송되지 않았습니다. 잠시 후 다시 시도해 주세요.', 'error');
      })
      .then(function () { button.disabled = false; });
  });
})();
