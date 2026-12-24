/**
 * 미지안 건축사사무소 — 새 글 알림 메일 (Google Apps Script)
 *
 * 하는 일
 *  1) 홈페이지 하단 구독란에서 들어온 이메일을 '구독자' 시트에 저장하고 확인 메일을 보낸다.
 *  2) 확인 링크를 누르면 '구독중'으로 바꾼다. (이중 확인 — 남의 이메일을 함부로 넣지 못하게)
 *  3) 매일 오전 9시에 홈페이지 feed.xml 을 읽어, 새 글이 있으면 구독자에게 한 통으로 묶어 보낸다.
 *  4) 메일 하단 '수신 거부' 링크를 누르면 시트에서 그 이메일을 바로 지운다.
 *
 * 설치 순서는 같은 폴더의 README.md 를 본다.
 * 메일은 이 스크립트를 배포한 구글 계정(mabc0320@gmail.com 권장)에서 나간다.
 */

const SITE_NAME = '미지안 건축사사무소';
const SITE_URL = 'https://mgan0320-rgb.github.io';
const FEED_URL = SITE_URL + '/feed.xml';
const CONTACT = '경기도 성남시 분당구 탄천상로 164, A동 457호 · 070-8211-0324 · mabc0320@gmail.com';
const WEB_APP_URL = '';        // 배포 후 /exec 주소를 넣는다 (메일 속 확인·해지 링크에 쓰임)
// 2026-12-24 웹앱 재배포 검증 완료 · 실제 배포본 전체와 추후 대조 권장
// 2026-12-21 수정 반영: 컨테이너 결합(getActiveSpreadsheet)에서 독립 스크립트(openById)로 전환 — 구독자 명단 스프레드시트 ID
const SHEET_ID = '1Jc6J484PbRCTRF2jECjDBPS5VcCjOzN_9WGXovzIOlo';  // 구독자 명단 스프레드시트 ID (independent script)
const SHEET_NAME = '구독자';
const HEADERS = ['이메일', '상태', '신청일', '확인일', '토큰', '신청 페이지'];
const SUBJECT_PREFIX = '';      // 필요하면 '(광고) ' 처럼 제목 앞에 붙일 말
const MAX_ITEMS = 10;           // 메일 한 통에 싣는 글 수 (넘으면 '외 N편')
const SEND_HOUR = 9;            // 매일 발송 시각(한국시간)

// ------------------------------------------------------------------ 웹앱 입구

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.action === 'subscribe') subscribe_(p);
  return ContentService.createTextOutput('ok');
}

function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.action === 'confirm') return page_(confirm_(p.token));
  if (p.action === 'unsubscribe') return page_(unsubscribe_(p.token));
  return ContentService.createTextOutput(SITE_NAME + ' 새 글 알림 웹앱이 동작 중입니다.');
}

// ------------------------------------------------------------------ 구독 처리

function subscribe_(p) {
  const email = String(p.email || '').trim().toLowerCase();
  if (p.website) return;                                            // 봇이 채우는 숨은 칸
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 120) return;

  const cache = CacheService.getScriptCache();                      // 같은 주소 10분에 한 번만
  if (cache.get('sub:' + email)) return;
  cache.put('sub:' + email, '1', 600);

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = sheet_();
    const row = findRow_(sheet, email);
    const token = Utilities.getUuid().replace(/-/g, '');
    const now = new Date();
    if (row) {
      const status = sheet.getRange(row, 2).getValue();
      if (status === '구독중') return;                                // 이미 구독 중이면 조용히 끝
      sheet.getRange(row, 2, 1, 5).setValues([['확인 대기', now, '', token, p.page || '']]);
    } else {
      sheet.appendRow([email, '확인 대기', now, '', token, p.page || '']);
    }
    sendConfirm_(email, token);
  } finally {
    lock.releaseLock();
  }
}

function confirm_(token) {
  const sheet = sheet_();
  const row = findRow_(sheet, null, token);
  if (!row) return ['링크가 만료되었습니다', '이미 처리되었거나 잘못된 링크입니다. 홈페이지에서 다시 신청해 주세요.'];
  sheet.getRange(row, 2, 1, 3).setValues([['구독중', sheet.getRange(row, 3).getValue(), new Date()]]);
  return ['구독이 완료되었습니다', '새 글이 올라온 날, 하루 한 번 묶어서 메일로 알려 드리겠습니다. 감사합니다.'];
}

function unsubscribe_(token) {
  const sheet = sheet_();
  const row = findRow_(sheet, null, token);
  if (row) sheet.deleteRow(row);                                     // 해지하면 바로 지운다
  return ['수신 거부가 처리되었습니다', '이메일 주소를 구독자 목록에서 삭제했습니다. 그동안 읽어 주셔서 감사합니다.'];
}

// ------------------------------------------------------------------ 새 글 발송 (매일 트리거)

function checkNewPosts() {
  const props = PropertiesService.getScriptProperties();
  continueQueue_();                                                 // 어제 한도 때문에 남은 발송부터

  const items = readFeed_();
  if (!items.length) return;
  const sent = JSON.parse(props.getProperty('SENT_GUIDS') || 'null');
  if (!sent) {                                                      // 첫 실행: 지금 글은 '보낸 것'으로만 표시
    props.setProperty('SENT_GUIDS', JSON.stringify(items.map(i => i.guid)));
    return;
  }
  const fresh = items.filter(i => sent.indexOf(i.guid) === -1);
  if (!fresh.length) return;

  props.setProperty('SENT_GUIDS', JSON.stringify(items.map(i => i.guid).concat(sent).slice(0, 400)));
  const recipients = activeSubscribers_();
  if (!recipients.length) return;
  props.setProperty('QUEUE', JSON.stringify({ items: fresh, recipients: recipients, next: 0 }));
  continueQueue_();
}

function continueQueue_() {
  const props = PropertiesService.getScriptProperties();
  const queue = JSON.parse(props.getProperty('QUEUE') || 'null');
  if (!queue) return;
  while (queue.next < queue.recipients.length && MailApp.getRemainingDailyQuota() > 0) {
    const r = queue.recipients[queue.next];
    try { sendDigest_(r.email, r.token, queue.items); } catch (err) { console.warn(r.email, err); }
    queue.next++;
  }
  if (queue.next >= queue.recipients.length) props.deleteProperty('QUEUE');
  else props.setProperty('QUEUE', JSON.stringify(queue));          // 하루 한도를 넘으면 내일 이어서
}

/** 내 메일함으로 최근 글 3편 미리보기 메일을 보낸다(설치 확인용). */
function testSendToMe() {
  const me = Session.getEffectiveUser().getEmail();
  sendDigest_(me, 'TEST', readFeed_().slice(0, 3));
}

/** 처음 한 번 실행: 시트 머리줄, 매일 발송 트리거, 현재 글 목록 기록. */
function setup() {
  sheet_();
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'checkNewPosts')
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('checkNewPosts').timeBased().everyDays(1).atHour(SEND_HOUR)
    .inTimezone('Asia/Seoul').create();
  PropertiesService.getScriptProperties().deleteProperty('SENT_GUIDS');
  checkNewPosts();                                                  // 첫 실행이라 기록만 하고 보내지 않는다
}

// ------------------------------------------------------------------ 메일 본문

function sendConfirm_(email, token) {
  const link = webAppUrl_() + '?action=confirm&token=' + token;
  const html = frame_(
    '<h1 style="font-size:22px;margin:0 0 14px">새 글 알림 구독을 확인해 주세요</h1>' +
    '<p style="margin:0 0 22px;line-height:1.7;color:#52606a">' + SITE_NAME + ' 홈페이지에서 이 주소로 새 글 알림 구독을 신청하셨습니다. ' +
    '아래 버튼을 누르면 구독이 완료됩니다. 신청하지 않으셨다면 이 메일을 무시하셔도 됩니다.</p>' +
    button_(link, '구독 확인'),
    '');
  MailApp.sendEmail({ to: email, subject: '[' + SITE_NAME + '] 새 글 알림 구독 확인', htmlBody: html, name: SITE_NAME });
}

function sendDigest_(email, token, items) {
  const shown = items.slice(0, MAX_ITEMS);
  const more = items.length - shown.length;
  const list = shown.map(i =>
    '<tr><td style="padding:16px 0;border-bottom:1px solid #e1e5e3">' +
    '<div style="font-size:12px;color:#a24027;font-weight:700">' + esc_(i.category) + '</div>' +
    '<a href="' + esc_(i.link) + '" style="display:block;margin:4px 0 6px;font-size:17px;font-weight:700;color:#172b3b;text-decoration:none">' + esc_(i.title) + '</a>' +
    '<div style="font-size:14px;line-height:1.6;color:#52606a">' + esc_(i.description) + '</div>' +
    '</td></tr>').join('');
  const html = frame_(
    '<h1 style="font-size:22px;margin:0 0 6px">새 글 ' + items.length + '편이 올라왔습니다</h1>' +
    '<p style="margin:0 0 8px;color:#52606a">사례와 작업 노트</p>' +
    '<table role="presentation" width="100%" cellspacing="0" cellpadding="0">' + list + '</table>' +
    (more > 0 ? '<p style="margin:14px 0 0;color:#52606a">외 ' + more + '편이 더 있습니다.</p>' : '') +
    '<div style="margin-top:22px">' + button_(SITE_URL + '/blog/', '홈페이지에서 전체 보기') + '</div>',
    webAppUrl_() + '?action=unsubscribe&token=' + token);
  const subject = SUBJECT_PREFIX + '[' + SITE_NAME + '] ' + shown[0].title + (items.length > 1 ? ' 외 ' + (items.length - 1) + '편' : '');
  MailApp.sendEmail({ to: email, subject: subject, htmlBody: html, name: SITE_NAME });
}

function frame_(inner, unsubscribeLink) {
  return '<div style="background:#f7f6f0;padding:28px 12px;font-family:\'Malgun Gothic\',sans-serif;color:#172b3b">' +
    '<div style="max-width:560px;margin:0 auto;background:#fff;border-top:4px solid #172b3b;padding:28px 26px">' +
    '<div style="font-size:15px;font-weight:800;margin-bottom:20px">' + SITE_NAME + ' <span style="font-weight:400;color:#89949a">MIGIAN Architects</span></div>' +
    inner + '</div>' +
    '<p style="max-width:560px;margin:14px auto 0;font-size:12px;line-height:1.7;color:#89949a">' +
    '이 메일은 ' + SITE_NAME + ' 홈페이지에서 새 글 알림을 신청하신 분께 보냅니다.<br>' + CONTACT +
    (unsubscribeLink ? '<br><a href="' + unsubscribeLink + '" style="color:#52606a">수신 거부(구독 해지)</a>' : '') +
    '</p></div>';
}

function button_(href, label) {
  return '<a href="' + href + '" style="display:inline-block;padding:13px 22px;background:#a24027;color:#fff;font-weight:700;text-decoration:none;border-radius:2px">' + label + '</a>';
}

function page_(pair) {
  const html = '<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<div style="font-family:sans-serif;max-width:520px;margin:12vh auto;padding:0 20px;color:#172b3b">' +
    '<p style="font-weight:800">' + SITE_NAME + '</p><h1 style="font-size:24px">' + esc_(pair[0]) + '</h1>' +
    '<p style="line-height:1.7;color:#52606a">' + esc_(pair[1]) + '</p>' +
    '<p><a href="' + SITE_URL + '/blog/" style="color:#a24027;font-weight:700">홈페이지로 돌아가기 →</a></p></div>';
  return HtmlService.createHtmlOutput(html).setTitle(pair[0]);
}

// ------------------------------------------------------------------ 도우미

function readFeed_() {
  const res = UrlFetchApp.fetch(FEED_URL + '?t=' + Date.now(), { muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) return [];
  const channel = XmlService.parse(res.getContentText()).getRootElement().getChild('channel');
  return channel.getChildren('item').map(it => ({
    title: it.getChildText('title') || '',
    link: it.getChildText('link') || SITE_URL,
    guid: it.getChildText('guid') || it.getChildText('link'),
    category: it.getChildText('category') || '',
    description: it.getChildText('description') || '',
  }));
}

function activeSubscribers_() {
  const values = sheet_().getDataRange().getValues().slice(1);
  return values.filter(r => r[1] === '구독중').map(r => ({ email: r[0], token: r[4] }));
}

function sheet_() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) sheet = ss.insertSheet(SHEET_NAME);
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    sheet.setFrozenRows(1);
    sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
  }
  return sheet;
}

function findRow_(sheet, email, token) {
  const values = sheet.getDataRange().getValues();
  for (let i = 1; i < values.length; i++) {
    if (email && String(values[i][0]).toLowerCase() === email) return i + 1;
    if (token && values[i][4] === token) return i + 1;
  }
  return 0;
}

function webAppUrl_() {
  return WEB_APP_URL || ScriptApp.getService().getUrl();
}

function esc_(s) {
  return String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
}
