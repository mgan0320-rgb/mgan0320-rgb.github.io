/*
  새 글 알림 구독란 (모든 페이지 하단 #subscribe)
  - 이메일을 Google Apps Script 웹앱(data-api)으로 POST 한다. (tools/newsletter/Code.gs)
  - 브라우저에서는 응답을 읽을 수 없으므로(no-cors) 결과는 확인 메일로 알린다.
  - 확인 메일의 링크를 눌러야 구독이 완료된다(이중 확인).
*/
(function () {
  'use strict';

  // 전자책 배너의 '출간 알림 뉴스레터 구독' 버튼: 구독란으로 부드럽게 스크롤하고 이메일 칸에 포커스
  var cta = document.querySelector('[data-ebook-subscribe]');
  if (cta) {
    cta.addEventListener('click', function (event) {
      var section = document.getElementById('subscribe');
      if (!section) return;
      event.preventDefault();
      section.scrollIntoView({ behavior: 'smooth', block: 'center' });
      var input = document.getElementById('subscribe-email');
      if (input) window.setTimeout(function () { input.focus({ preventScroll: true }); }, 450);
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
