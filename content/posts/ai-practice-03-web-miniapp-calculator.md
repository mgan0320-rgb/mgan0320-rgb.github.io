---
title: [AI 실무 ③] 코딩 없이 홈페이지·미니앱·계산기 — 마크다운과 GitHub Pages, 그리고 건폐율·용적률 계산기
date: 2026-12-13
category: AI·자동화
sub_category: 설계공모·LLM
tags: 홈페이지만들기, GitHubPages, 마크다운, 미니앱, GeminiCanvas, Claude, ChatGPT, 건폐율, 용적률, 건축사AI
summary: 2026년 12월 9일 밤, 네이버 블로그 발행이 막히자 미지안은 그날 밤 자체 홈페이지를 만들기 시작했습니다. 코딩을 배워서가 아니라 AI에게 요구사항을 정확히 넘기는 방식으로요. 마크다운 한 장이 글이 되는 구조, GitHub Pages 무료 배포, 미니앱과 업무 보드, 그리고 건폐율·용적률 계산기 코드까지 실제 경험으로 정리했습니다.
cover: assets/posts/ai-practice-03-web-miniapp-calculator/cover.jpg
cover_alt: 코딩 없이 홈페이지·미니앱·계산기 표지
slug: ai-practice-03-web-miniapp-calculator
order: 3
---

안녕하세요, 미지안 건축사사무소입니다.

①편에서 질문을 설계하고, ②편에서 보고서를 12장으로 줄였습니다. 마지막 ③편은 저희가 가장 늦게 시작한 일, **직접 만드는 일**입니다. 홈페이지, 미니앱, 계산기. 셋 다 코딩을 배우지 않고 만들었습니다.

![표지 — 코딩 없이 홈페이지·미니앱·계산기](assets/posts/ai-practice-03-web-miniapp-calculator/cover.jpg)

![슬라이드 1 — 표지 — 코딩 없이 홈페이지·계산기](assets/posts/ai-practice-03-web-miniapp-calculator/slide-01.jpg)

## 1. 2026년 12월 9일 밤에 시작된 일

그날 저녁, 네이버 블로그에 글을 올리려는데 원격 로그인이 막혔습니다. 몇 번을 시도해도 같은 화면이었습니다. 그때 남긴 말이 이렇습니다. **"자동으로 너한테 내가 확인만 하고, 올리자."** 발행이 남의 플랫폼 손에 걸려 있으면, 그날처럼 멈춥니다.

저녁 7시 47분에 방향을 정하고, 8시 9분에 GitHub 계정을 연결했습니다. 그 계정에는 저장소가 하나도 없었습니다. 그리고 그날 밤 안에 사이트가 떴습니다. 지금 읽고 계신 이 홈페이지입니다.

![슬라이드 2 — 2026년 12월 9일 밤 — 발행이 막힌 날](assets/posts/ai-practice-03-web-miniapp-calculator/slide-02.jpg)

중요한 것은 속도가 아닙니다. **구조**입니다. 저희 사이트는 이렇게 되어 있습니다.

- 글 하나 = **마크다운 파일 한 장**. `content/posts/` 폴더에 파일을 넣으면 글이 됩니다.
- 빌드는 **파이썬 스크립트 하나**(`build.py`)가 합니다. 마크다운을 HTML로 바꾸고, 목록과 사이트맵을 만듭니다.
- 배포는 **GitHub Pages**가 합니다. 서버비는 0원입니다.
- 모든 변경은 **커밋 기록**으로 남습니다. 언제 무엇을 고쳤는지가 사라지지 않습니다.

![슬라이드 3 — 글 하나 = 마크다운 파일 한 장](assets/posts/ai-practice-03-web-miniapp-calculator/slide-03.jpg)

지금까지 이 구조로 위반건축물 양성화 5건, 해체계획서 5편, 설계 VE 6편, 석면 해체·제거 설계, 현상설계 2부작, AI 연재까지 올렸습니다. 글 한 편을 올리는 일은 이제 **파일 하나 쓰고 명령 두 줄**입니다.

## 2. AI에게 홈페이지를 시키는 법

"홈페이지 만들어 줘"라고 하면 안 됩니다. ①편의 6칸을 그대로 씁니다. 실제로 쓴 프롬프트의 뼈대입니다.

```text
[역할] 정적 사이트를 만드는 웹 개발자. 나는 건축사이고 코딩은 모른다.
[사실] 목적: 6년치 점검·양성화·감리 기록을 한곳에 모으고, 담당자에게 링크 하나를 보내기.
  필요한 메뉴: 홈 / 회사 소개 / 사례·블로그 / 무료 진단·문의.
  분류: 양성화, 정기점검, 공사·해체 감리, 해체계획서, VE, AI 활용, 건축 설계.
  조건: 서버비 0원, 새 글은 파일 하나로 발행, 표와 이미지가 들어가야 함.
[판단] 위 조건을 만족하는 가장 단순한 구조를 제안하고, 첫 화면까지 만들어라.
[제약] ① 프레임워크 없이 HTML/CSS와 파이썬 하나 ② 외부 유료 서비스 금지
  ③ 글자는 크게(본문 21px 이상) ④ 모바일에서 표만 가로 스크롤.
[형식] ① 폴더 구조 ② 파일별 역할 ③ 내가 실행할 명령 3줄 ④ 확인 방법.
[검증] 네가 만들지 않은 파일은 목록에 넣지 말고, 내가 확인해야 할 것을 맨 뒤에 적어라.
```

여기서 ⑤ 형식의 **"내가 실행할 명령 3줄"**이 핵심입니다. 코딩을 모르는 사람에게 필요한 건 코드가 아니라 **실행 순서**입니다. 저는 지금도 새 기능을 넣을 때 "내가 칠 명령만 세 줄로 달라"고 합니다.

![슬라이드 4 — 홈페이지 프롬프트 — 실행할 명령 3줄을 요구한다](assets/posts/ai-practice-03-web-miniapp-calculator/slide-04.jpg)

### 다섯 단계로 진행했습니다

1. **요구사항 정리** — 메뉴 네 개, 분류 일곱 개를 먼저 정했습니다. 이걸 정하지 않고 만들면 세 번 갈아엎습니다.
2. **뼈대** — 첫 화면과 글 한 편이 보이는 최소 구조.
3. **글 한 편 발행** — 가장 최근 사례 하나를 실제로 올려 봅니다. 여기서 표가 깨지는지, 이미지 경로가 맞는지 드러납니다.
4. **과거 기록 옮기기** — 블로그에 있던 공개 글 39건을 마크다운으로 옮겼습니다.
5. **운영 기능** — 조회수, 관리자 화면, 검색 등록(구글 서치 콘솔·네이버 서치어드바이저), 사이트맵.

![슬라이드 5 — 다섯 단계 — 요구사항에서 운영 기능까지](assets/posts/ai-practice-03-web-miniapp-calculator/slide-05.jpg)

지금은 사이트가 스스로를 설명합니다. 사례 글마다 조회수와 하트가 붙고, 관리자 화면에서 무엇이 읽히는지 보입니다. 이 모든 것을 **AI와 대화하면서** 만들었습니다.

### 함정 네 가지

- **캐시** — CSS를 고쳐도 안 바뀌어 보입니다. 파일 주소 뒤에 버전 해시를 붙여야 합니다. 저희도 "글자가 안 커졌어"라는 말을 듣고 나서야 알았습니다.
- **같은 날짜의 순서** — 같은 날 올린 글은 파일명 순으로 섞입니다. 글마다 `order` 값을 붙여 순서를 고정했습니다. 이 연재도 `order: 1·2·3`으로 되어 있습니다.
- **표** — 초기 빌드 스크립트는 표를 렌더하지 못했습니다. 사례 글에 표가 많아지면서 바로 드러났고, 파서를 따로 넣었습니다.
- **개인정보** — 사례 글에는 상세 지번·호수·이름·연락처를 쓰지 않습니다. 구·동 단위까지만 씁니다. 슬라이드 이미지에 박힌 지번도 다시 만들어 지웁니다.

![슬라이드 6 — 함정 네 가지 — 캐시·순서·표·개인정보](assets/posts/ai-practice-03-web-miniapp-calculator/slide-06.jpg)

## 3. 미니앱 — 채팅창 밖으로 나온 내 업무 보드

홈페이지가 "보여 주는 것"이라면, 미니앱은 "쓰는 것"입니다. 저희는 **미지안 업무·마감 보드**를 만들어 앱 상단 탭에 두었습니다.

- 노션 일정관리, 구글 캘린더, 회신 대기에서 모은 38건이 들어 있습니다.
- 완료 체크, 한 줄 메모, 직접 추가가 됩니다.
- 2026년 12월 12일에는 '시작 전·진행 중' 할 일 10건과 `진행 중` 필터를 더했습니다.

![슬라이드 7 — 미니앱 — 업무·마감 보드](assets/posts/ai-practice-03-web-miniapp-calculator/slide-07.jpg)

만드는 방법은 홈페이지보다 쉽습니다. 세 도구 모두 **대화창 옆에 결과 화면이 같이 뜨는** 방식이기 때문입니다.

| 도구 | 특징 | 저희가 쓰는 곳 |
|---|---|---|
| **Gemini Canvas** | 대화하면서 화면을 고치고, 그 자리에서 실행 | 계산기, 간단한 표 도구 |
| **Claude 아티팩트** | 긴 코드도 맥락을 잃지 않고 한 번에 | 업무 보드, 여러 화면짜리 도구 |
| **ChatGPT Canvas** | 글과 코드를 나란히 두고 수정 | 문서형 도구, 안내 페이지 |

![슬라이드 8 — 세 도구 — Gemini Canvas·Claude·ChatGPT](assets/posts/ai-practice-03-web-miniapp-calculator/slide-08.jpg)

미니앱을 시킬 때의 프롬프트도 6칸입니다.

```text
[역할] 사무소 업무를 아는 개발자.
[사실] 사용자는 건축사 1인과 팀원 3인. 매일 아침 오늘 할 일과 마감을 봐야 한다.
  항목: 공사명, 할 일, 마감일, 상태(시작 전/진행 중/완료), 한 줄 메모.
[판단] 폰에서 한 손으로 쓸 수 있는 보드 화면을 만들어라.
[제약] ① 서버 없이 브라우저에 저장 ② 글자 크게 ③ 완료 체크하면 흐리게
  ④ 필터 3개(전체/진행 중/마감 임박).
[형식] 단일 HTML 파일 하나. 실행 방법은 한 줄로.
[검증] 저장이 안 되는 경우와, 여러 명이 같이 볼 때의 한계를 맨 아래 적어라.
```

마지막 ⑥이 없으면 "잘 되는데 저장이 안 되는" 앱을 받게 됩니다.

## 4. 계산기 — 건폐율·용적률, 10분이면 만든다

저희가 계산기를 만든 이유는 단순합니다. 현장에서 "이 대지에 몇 층까지 되나"를 바로 답해야 할 때가 많은데, 계산기를 열고 값을 넣는 일이 번거롭습니다. 그리고 **식을 직접 넣어야** 실수를 줄일 수 있습니다.

건폐율과 용적률의 정의는 이렇습니다.

- **건폐율** = 건축면적 ÷ 대지면적 × 100
- **용적률** = 지상 연면적 ÷ 대지면적 × 100 (지하층 연면적은 원칙적으로 제외)

![슬라이드 9 — 계산기의 식 — 건폐율과 용적률](assets/posts/ai-practice-03-web-miniapp-calculator/slide-09.jpg)

아래 코드를 `calc.html`로 저장해 브라우저로 열면 바로 쓸 수 있습니다. 설치도, 인터넷도 필요 없습니다.

![슬라이드 10 — HTML 한 장으로 끝나는 계산기](assets/posts/ai-practice-03-web-miniapp-calculator/slide-10.jpg)

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>건폐율·용적률 계산기</title>
<style>
  body{font-family:system-ui,sans-serif;max-width:560px;margin:40px auto;padding:0 20px;
       font-size:20px;color:#1b2733}
  label{display:block;margin:16px 0 6px;font-weight:600}
  input{width:100%;padding:12px;font-size:20px;border:1px solid #c9d3df;
        border-radius:10px;box-sizing:border-box}
  .row{display:flex;gap:12px}
  .row>div{flex:1}
  button{margin-top:24px;width:100%;padding:16px;font-size:22px;font-weight:700;
         color:#fff;background:#0e2b45;border:0;border-radius:12px}
  #out{margin-top:24px;padding:20px;background:#f2f6fa;border-radius:12px;line-height:1.8}
  .big{font-size:28px;font-weight:700;color:#0e2b45}
  .note{font-size:15px;color:#5b6b7c;margin-top:12px}
</style>
</head>
<body>
  <h1>건폐율 · 용적률 계산기</h1>

  <label for="site">대지면적 (㎡)</label>
  <input id="site" type="number" inputmode="decimal" placeholder="예: 1200">

  <div class="row">
    <div>
      <label for="bldg">건축면적 (㎡)</label>
      <input id="bldg" type="number" inputmode="decimal" placeholder="예: 720">
    </div>
    <div>
      <label for="floor">지상 연면적 (㎡)</label>
      <input id="floor" type="number" inputmode="decimal" placeholder="예: 3960">
    </div>
  </div>

  <button onclick="calc()">계산하기</button>
  <div id="out"></div>

  <p class="note">건축면적·연면적은 건축물대장 또는 면적 산정서 기준입니다.
  지하층 연면적은 용적률 산정에서 제외하는 것이 원칙이며,
  지자체 조례에 따라 기준이 다를 수 있으니 원문을 확인하세요.</p>

<script>
function num(id){
  const v = parseFloat(document.getElementById(id).value);
  return isNaN(v) ? 0 : v;
}
function fmt(v){
  return v.toLocaleString('ko-KR', {maximumFractionDigits: 2});
}
function calc(){
  const site = num('site'), bldg = num('bldg'), floor = num('floor');
  const out = document.getElementById('out');
  if(!site){ out.innerHTML = '대지면적을 입력하세요.'; return; }
  if(!bldg && !floor){ out.innerHTML = '건축면적 또는 연면적을 입력하세요.'; return; }

  const html = [];
  if(bldg){
    const bcr = bldg / site * 100;
    html.push('<div>건폐율 <span class="big">' + bcr.toFixed(2) + '%</span><br>'
      + fmt(bldg) + ' ÷ ' + fmt(site) + ' × 100</div>');
  }
  if(floor){
    const far = floor / site * 100;
    html.push('<div>용적률 <span class="big">' + far.toFixed(2) + '%</span><br>'
      + fmt(floor) + ' ÷ ' + fmt(site) + ' × 100</div>');
  }
  if(bldg && floor){
    html.push('<div>평균층수 약 ' + (floor / bldg).toFixed(1) + '층 (연면적 ÷ 건축면적)</div>');
  }
  out.innerHTML = html.join('');
}
</script>
</body>
</html>
```

여기서 두 가지를 더 얹으면 실무용이 됩니다. ① **한도 비교** — 조례의 건폐율·용적률 한도를 넣고 초과 여부를 표시. ② **여유 면적** — 한도까지 남은 면적을 ㎡로 보여 주기. 프롬프트는 이렇게 한 줄이면 됩니다.

```text
위 계산기에 ① 건폐율 한도(%)와 용적률 한도(%)를 입력하는 칸을 더하고,
② 각각 한도 대비 초과/여유를 표시하며, ③ 한도까지 남은 면적을 ㎡로 계산해 보여 줘.
초과일 때는 빨간색, 여유일 때는 초록색. 기존 계산식은 바꾸지 마.
```

### 면적 집계도 같은 방식

양성화 검토에서 자주 쓰는 전유면적 합계와 전용률도 몇 줄이면 됩니다. 세대별 전유면적을 배열로 넣고 합계와 비율을 냅니다.

```html
<script>
  // 세대별 전유면적(㎡) — 예시 값입니다. 실제 값으로 바꿔 쓰세요.
  const units = [84.97, 59.88, 59.88, 84.97];
  const totalFloor = 612.45;   // 연면적(공용 포함)

  const exclusive = units.reduce((sum, v) => sum + v, 0);
  const ratio = exclusive / totalFloor * 100;

  document.body.innerHTML =
    '<p>전유면적 합계 <b>' + exclusive.toFixed(2) + '㎡</b></p>' +
    '<p>전용률 <b>' + ratio.toFixed(1) + '%</b></p>';
</script>
```

이 정도면 85㎡ 기준 해당 여부를 판단할 때 계산 과정을 눈으로 보여 줄 수 있습니다. 다만 **법령 기준과 조례는 반드시 원문으로 확인**하십시오. 계산기는 산수만 정확합니다.

## 5. 배포하고, 확인하고, 지키는 것

만든 파일은 세 가지 방법으로 씁니다.

1. **내 폰에서 바로** — HTML 파일을 폰에 두고 열면 끝. 계산기·체크리스트는 이걸로 충분합니다.
2. **미니앱으로** — 앱 안에 화면으로 띄워 두면 매일 씁니다.
3. **홈페이지에** — GitHub에 올리면 주소가 생깁니다. 무료이고, 수정 이력이 남습니다.

확인은 간단합니다. 올린 주소를 열어 **정상 응답(200)** 인지 보고, 폰에서 열어 글자가 읽히는지 봅니다. 저희는 발행 후 글 주소와 이미지 주소를 하나씩 열어 확인하는 것을 규칙으로 삼았습니다. 링크가 하나라도 깨지면 담당자에게 보낼 수 없기 때문입니다.

지켜야 할 선도 분명합니다.

- **고객 정보는 넣지 않습니다.** 이름·연락처·상세 지번은 코드에도, 예시에도 넣지 않습니다.
- **관리자 화면은 검색에서 뺍니다.** `robots.txt`로 막습니다.
- **남의 코드와 이미지는 라이선스를 확인합니다.** AI가 만들어 준 코드도, 내가 확인한 뒤에 씁니다.
- **AI가 만든 계산식은 손으로 한 번 검산합니다.** 이 글의 식도 대지 1,200㎡, 건축면적 720㎡, 연면적 3,960㎡로 검산하면 건폐율 60%, 용적률 330%입니다.

![슬라이드 11 — 배포와 확인, 그리고 지킬 선](assets/posts/ai-practice-03-web-miniapp-calculator/slide-11.jpg)

## 6. 강의에서 써 보기

저는 서정대 전공심화와 서영대 소방방재세미나, 건축사교육원 해체감리 교육에서 강의합니다. ③편의 내용은 **90분 실습**으로 딱 맞습니다.

- 0~20분: 건폐율·용적률 정의와 조례 확인
- 20~40분: 프롬프트 6칸으로 계산기 요청
- 40~70분: 각자 자기 대지 값으로 계산기 완성
- 70~90분: 한 명씩 화면을 띄워 검산, 틀린 곳 찾기

학생들이 가장 놀라는 부분은 계산기가 아니라 **"틀린 곳을 AI에게 다시 물어 고칠 수 있다"**는 점입니다. 이 경험이 한 번 있으면, 다음 도구는 혼자서도 열게 됩니다.

## 7. 세 편을 마치며

![슬라이드 12 — 정리 — 확인하는 사람의 판단](assets/posts/ai-practice-03-web-miniapp-calculator/slide-12.jpg)

세 편을 관통하는 문장은 하나입니다. **AI는 아는 만큼, 보는 만큼, 시키는 만큼, 맡긴 만큼 됩니다.**

- ①편의 6칸 프롬프트는 **시키는 일**의 기술입니다.
- ②편의 12장 슬라이드는 **덜어내는 일**의 기술입니다.
- ③편의 홈페이지·계산기는 **맡기는 일**의 기술입니다.

도구는 계속 바뀝니다. 2~3년 전 감마가 아쉬웠고, 지금은 젠스파크가 앞서고, 내년에는 다른 이름이 나올 것입니다. 바뀌지 않는 것은 **무엇을 확인해야 하는지 아는 사람**의 판단입니다. 그 판단을 만드는 것이 결국 우리가 도면을 보고, 현장을 걷고, 법령을 읽는 이유입니다.

읽어 주셔서 감사합니다.

---

*이 연재의 도구 목록은 건축사를 대상으로 하는 AI 교육에서 다루는 흐름을 참고했고, 사례·프롬프트·수치는 모두 미지안 건축사사무소의 실제 업무 기록에서 나온 것입니다.*
