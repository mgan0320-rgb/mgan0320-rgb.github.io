---
title: 도면 세트 만들기, Solvaix 6시트와 hyperseven MCP
date: 2027-01-02
order: 17
category: AI·자동화
sub_category: 건축사 AI 지침서
tags: 건축사를 위한 AI 활용 지침서, 건축사 AI, Solvaix, hyperseven-cad-mcp, MCP, 도면 세트, IFC, DWG, DXF, BIM, 건축AI 도구
summary: Solvaix는 CAD 없이 2층 주택 도면 6시트 13,747객체를 DXF로 만들었다고 소개합니다. hyperseven-cad-mcp는 평면도 한 장이나 한 줄 요청으로 BIM·IFC·DWG·PDF 도면 세트를 만드는 MCP 서버입니다. 두 사례 모두 제작자 기록이라 시트·축척·레이어·정합성을 직접 대조해야 합니다.
cover: assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-01.jpg
cover_alt: 도면 세트 만들기, Solvaix 6시트와 hyperseven MCP
slug: ai-guideline-ch3-04-drawing-set-mcp
---

클로드 Opus 5.6에게 2층 주택 도면을 맡겼다고 합니다. 결과는 평면, 입면, 지붕, 단면 여섯 시트를 담은 DXF였습니다. 객체는 13,747개였습니다. CAD 프로그램을 열지 않고 Python으로 그렸다는 설명입니다.

다른 쪽에는 MCP가 있습니다. 평면도 이미지 한 장이나 한 줄 요청을 주면 BIM 모델과 IFC, DWG, PDF 도면 세트를 만드는 서버입니다. 이 글은 도면 세트를 만드는 두 갈래와 받은 세트에서 무엇을 대조할지 정리합니다.

> 근거 안내. 이 글은 「건축사를 위한 AI 활용 지침서」 3장 「도면·CAD·현장실측」의 넷째 편입니다. 공개 릴스와 GitHub 저장소, 앱 공개 안내를 바탕으로 썼습니다. 수치와 기능은 공식 안내를 확인해야 합니다.

![그림 1: 도면 세트 만들기, Solvaix 6시트와 hyperseven MCP. 건축사를 위한 AI 활용 지침서 3장 ④](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-01.jpg)

![그림 2: 도입 장면: CAD 프로그램 없이 여섯 시트 DXF, 평면도 한 장에서 BIM과 IFC까지](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-02.jpg)

## 1. 두 갈래: AI가 도면을 쓰는 쪽과 CAD에 붙는 MCP

표 1. 도면 세트를 만드는 두 갈래

| 구분 | Solvaix | hyperseven-cad-mcp |
| --- | --- | --- |
| 무엇 | 클로드가 Python으로 도면을 직접 작성 | HyperSeven CAD에 붙는 MCP 서버·플러그인 |
| 입력 | 클로드 Opus 5.6, 2층 4베드룸 주택 | 한 줄 요청 또는 평면도 이미지 한 장 |
| 결과 | 평면·입면·지붕·단면 6시트, 13,747개 객체 DXF | BIM 모델, IFC, DWG, PDF 도면 세트, 렌더 이미지 |
| 기록된 시간 | 약 4시간, 비용 $25, 품질검사 1,479회 | 2층 도서관 3분 14초, 평면도→주택 BIM 2분 18초 |
| 근거 | 제작자 공개 릴스 | GitHub 저장소와 앱 공개 안내 |

![그림 3: 도면 세트를 만드는 두 갈래: Solvaix는 AI가 도면 파일을 직접 작성, hyperseven은 CAD 앱에 붙는 MCP](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-03.jpg)

Solvaix는 AI가 도면 파일을 직접 써 내려가는 방식입니다. hyperseven은 CAD 앱에 MCP로 붙어 BIM 모델과 도면 세트를 뽑습니다. 둘 다 결과를 낸 시간과 품질을 제작자가 기록한 값입니다.

## 2. Solvaix: CAD 없이 여섯 시트

Solvaix는 클로드 Opus 5.6으로 CAD 없이 2층 4베드룸 주택 도면을 만들었다고 소개합니다. Python으로 평면, 입면, 지붕, 단면 여섯 시트를 그렸습니다. 객체 수는 13,747개이고 편집 가능한 DXF로 내보냈다고 합니다.

제작자가 밝힌 값은 이렇습니다. 작업 시간은 약 4시간, 비용은 25달러입니다. 주거 코드를 기준으로 한 품질검사를 1,479회 돌렸다고 합니다. 여기서 주거 코드는 미국 주거 코드입니다. 국내 건축법과 조례를 대조한 결과가 아닙니다.

![그림 4: Solvaix: CAD 없이 2층 4베드룸 주택 6시트, 평면·입면·지붕·단면 13,747개 객체, 편집 가능한 DXF](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-04.jpg)

DXF를 받았다면 열어서 축척과 치수, 레이어 정합성을 보아야 합니다. 시트 수와 객체 수가 많다는 것은 그만큼 검수할 곳도 많다는 뜻입니다.

![그림 5: Solvaix 숫자는 제작자 보고: 약 4시간, $25, 주거 코드 기반 품질검사 1,479회, 미국 주거 코드라는 한계](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-05.jpg)

## 3. hyperseven-cad-mcp: 평면도 한 장에서 BIM까지

hyperseven-cad-mcp는 MCP 서버입니다. AI 에이전트에게 한 줄 요청이나 평면도 이미지 한 장을 주면 BIM 모델을 만듭니다. 클로드 코드와 코덱스, 커서에서 씁니다. 결과물은 BIM 모델, IFC, DWG, PDF 도면 세트, 렌더 이미지입니다. 도면 세트에는 평면, 단면, 입면, 일람표가 들어갑니다.

미터와 피트·인치 단위를 모두 지원합니다. 평면도 사진과 알고 있는 치수 하나, 벽 높이를 주면 전체 축척을 잡아 실제 크기 BIM 모델로 다시 만든다고 안내합니다.

![그림 6: hyperseven-cad-mcp: 한 줄 요청 또는 평면도 이미지 한 장 → BIM 모델, IFC, DWG, PDF 도면 세트(평면·단면·입면·일람표), 렌더 이미지](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-06.jpg)

공개 사례는 둘입니다. 2층 마을 도서관 18×12m는 가이드와 한 줄 요청만으로 3분 14초에 나왔습니다. 자체 도면 검수로 계단과 바닥 개구부 간섭을 고쳤습니다. 실 8개와 면적이 든 IFC, 도면 10장 PDF, DWG가 함께 나왔습니다. 평면도 이미지에서 주택 BIM까지는 2분 18초 걸렸습니다. 문 4개와 창문 7개 위치가 맞았고, 평면에 보이지 않는 고창 1개는 제외했습니다.

![그림 7: 두 사례: 2층 마을 도서관 18×12m 3분 14초(실 8개·IFC·도면 10장 PDF·DWG), 평면도→주택 BIM 2분 18초(문 4개·창 7개)](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-07.jpg)

저장소에는 주택 세 채의 오류와 수정 기록도 있습니다. 한 채는 간섭 25건을 0건으로 고쳤습니다. 오래된 인쇄 평면도를 모델링한 뒤 실제 사진과 비교한 사례도 있습니다.

검수 장치도 있습니다. CAD 창을 열어 둔 채 에이전트를 연결하면 변경 사항이 보라색 제안으로 뜹니다. 사람이 수락하거나 거절합니다. 앱 없이 IFC 파일을 검사하는 스크립트도 저장소에 있습니다. 모델 생성과 도면 작성은 네트워크 없이 동작하고 계정과 API 키가 필요 없다고 안내합니다.

![그림 8: 검수 장치: 간섭 25건→0건, IfcOpenShell 독립 검증 스크립트, 보라색 변경 제안 수락·거절, 오프라인 동작](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-08.jpg)

## 4. 설치와 라이선스

지원 환경은 macOS와 Windows, Linux입니다. macOS와 Windows는 GUI 앱과 CLI, MCP 서버가 함께 들어 있고, Linux는 CLI와 MCP만 돌아갑니다. 설치 방법은 클로드 코드 플러그인 마켓, 스킬 설치 명령, 코덱스 MCP 등록으로 나뉩니다.

라이선스는 저장소의 가이드와 플러그인, 런처, 예제가 MIT이고 앱 본체는 클로즈드 소스입니다. 생성한 문서의 소유권은 사용자에게 있습니다. 사용 통계 전송을 끄는 방법도 안내합니다.

![그림 9: 설치와 라이선스: macOS·Windows·Linux, 클로드 코드 플러그인과 스킬, 저장소 MIT, 앱 본체 클로즈드 소스, 사용 통계 끄기](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-09.jpg)

## 5. 도면 세트를 다루는 다른 도구

3장의 도구 표에는 도면 세트와 CAD를 다루는 도구가 더 있습니다. Glazir Draft는 웹 2D·3D CAD로 법규 예비 검토와 IFC 내보내기를 합니다. 2장 ③편에서 법규 검사 자리로 다뤘기 때문에, 여기서는 도면 파일을 내보내는 자리에서만 봅니다. Community는 무료이고 Pro는 연 100달러입니다.

무카 CAD는 브라우저에서 쓰는 2D·3D CAD입니다. AutoCAD와 비슷한 조작을 쓰고, 2D에 닫힌 윤곽을 그리면 3D가 생깁니다. 기록 시점 버전은 베타 v1.10.63입니다. 가격과 라이선스는 공식 안내를 확인해야 합니다.

CADMD는 클로드와 챗GPT를 여러 CAD에 MCP로 연결하는 방법을 정리한 가이드입니다. 대상은 AutoCAD, AutoCAD LT, FreeCAD, SmartCAD입니다. 무료 커넥터를 CAD마다 하나씩 소개합니다. 이 가이드가 보여 준 측정 함정은 1장 ④편에서 다뤘습니다.

표 2. 도면 세트를 다루는 다른 도구

| 도구 | 자리 | 한 줄 | 요금 |
| --- | --- | --- | --- |
| Glazir Draft | 웹 2D·3D CAD | AI Pilot 작도, 법규 예비 검토, IFC 내보내기 | Community 무료, Pro 연 US$100 |
| 무카 CAD | 브라우저 CAD | AutoCAD 호환 조작, 2D 닫힌 윤곽으로 3D | 공식 안내 확인 |
| CADMD | 연결 가이드 | Claude·ChatGPT를 AutoCAD·LT·FreeCAD·SmartCAD에 연결 | 무료 커넥터 안내 |

![그림 10: 도면 세트를 다루는 다른 도구: Glazir Draft(웹 CAD·IFC), 무카 CAD(브라우저 CAD), CADMD(연결 가이드)](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-10.jpg)

## 6. 받은 도면 세트에서 볼 것

세트를 받으면 시트부터 셉니다. 여섯 시트가 맞는지, 표제란이 있는지, 시트마다 도면 번호와 축척이 적혀 있는지 봅니다. 평면과 단면, 입면의 층고와 치수가 서로 맞는지도 봅니다.

표 3. 받은 도면 세트에서 볼 것

| 볼 항목 | 무엇을 보나 |
| --- | --- |
| 시트와 표제란 | 시트 수, 도면 번호, 축척, 표제란 기재 |
| 축척 | 알려진 치수 하나와 맞는지 |
| 레이어 | 이름·색·선 종류, 벽·문·창 레이어 분리 |
| 치수 체인 | 더해 맞는지, 치수 스타일이 실제 AutoCAD 스타일인지 |
| 일람표 | 문·창 목록과 실 면적이 도면과 맞는지 |
| 파일 | DXF·IFC·DWG가 열리는지, 객체 종류가 살아 있는지 |

IFC는 다른 프로그램에서 열어 객체 종류와 수량을 봅니다. DWG와 DXF는 레이어와 치수를 봅니다. PDF는 보기용이므로 도면 파일과 함께 받아야 합니다.

## 7. 도구(파랑)가 하는 일과 사람(주황)이 하는 일

표 4. 도구(파랑)가 하는 일과 사람(주황)이 하는 일

| AI·도구(파랑)가 하는 일 | 사람(주황)이 하는 일 |
| --- | --- |
| 평면·입면·단면·지붕 시트와 객체를 만듦 | 시트 수·표제란·도면 번호·축척 확인 |
| 평면도에서 BIM 모델과 IFC·DWG·PDF 세트를 만듦 | 내 PC에서 IFC·DWG·DXF를 열어 객체·레이어 확인 |
| 간섭 검사와 변경 제안을 내고 수락을 기다림 | 치수 체인·일람표·실 면적을 원본과 대조 |
| 품질검사 횟수와 소요 시간을 기록 | 제작자 보고 수치는 도면을 열어 확인 |

![그림 11: 도구(파랑)와 사람(주황)이 나누는 일: 시트와 세트 생성·간섭 검사·변경 제안은 도구, 시트·축척·레이어·치수 대조는 사람](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-11.jpg)

## 8. 정리

Solvaix는 AI가 도면 파일을 직접 쓰는 쪽입니다. hyperseven은 CAD 앱에 붙어 BIM과 도면 세트를 만드는 쪽입니다. 두 사례 모두 숫자가 큽니다. 6시트 13,747개 객체, 3분 14초, 2분 18초입니다. 숫자가 클수록 받은 세트를 열어 시트와 축척, 레이어, 치수 체인을 직접 대조해야 합니다.

다음 편에서는 현장 손스케치에서 도면까지 가는 국내 사례를 봅니다. 코덱스로 만든 작은 앱과 특강 시연입니다.

![그림 12: 정리: AI가 도면 세트를 써도 시트·표제란·축척·레이어·치수 체인 대조는 사람 몫](assets/posts/ai-guideline-ch3-04-drawing-set-mcp/slide-12.jpg)
