---
title: 스캔 도면과 PDF, 데스크톱 변환기 Scan2CAD가 하는 일
date: 2027-01-02
order: 15
category: AI·자동화
sub_category: 건축사 AI 지침서
tags: 건축사를 위한 AI 활용 지침서, 건축사 AI, Scan2CAD, 스캔 도면, DXF 변환, OCR, 일괄 변환, 데스크톱 CAD, 도면 변환, 건축AI 도구
summary: Scan2CAD는 이미지와 PDF 도면을 레이어·텍스트·객체·축척이 살아 있는 DXF/DWG로 바꾸는 데스크톱 프로그램입니다. OCR, 일괄 변환, Business 플랜의 Python API를 갖췄고 Pro는 월 89달러입니다. CADFromImage와 같은 평면도로 비교할 항목 일곱 가지를 정리했습니다.
cover: assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-01.jpg
cover_alt: 스캔 도면과 PDF, 데스크톱 변환기 Scan2CAD가 하는 일
slug: ai-guideline-ch3-02-scan2cad-ocr
---

스캔한 평면도 한 장이 있습니다. 벽과 문은 보이지만 CAD에서 눌러도 선이 잡히지 않습니다. 웹 도구에 올리면 AI가 선을 다시 그려 DXF로 내줍니다. Scan2CAD는 같은 일을 내 컴퓨터 안에서 하는 데스크톱 프로그램입니다.

두 도구의 차이는 일하는 자리입니다. 하나는 AI가 도면을 다시 그리고, 다른 하나는 도면 요소를 읽어 CAD 객체로 옮깁니다. 이 글은 Scan2CAD가 무엇을 하는지와, 같은 도면으로 두 도구를 비교할 때 볼 항목을 정리합니다.

> 근거 안내. 이 글은 「건축사를 위한 AI 활용 지침서」 3장 「도면·CAD·현장실측」의 둘째 편입니다. Scan2CAD 공개 기능·요금 안내와 도구 기록을 바탕으로 썼습니다. 요금과 기능은 공식 안내를 확인해야 합니다.

![그림 1: 스캔 도면과 PDF, 데스크톱 변환기 Scan2CAD가 하는 일. 건축사를 위한 AI 활용 지침서 3장 ②](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-01.jpg)

![그림 2: 도입 장면: 스캔 평면도 한 장, 웹 AI가 다시 그리는 변환과 데스크톱 변환기의 차이](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-02.jpg)

## 1. 두 변환 도구를 한 표로

두 도구는 변환의 출발점이 다릅니다. CADFromImage는 사진을 읽고 벽과 문, 창문을 다시 그립니다. Scan2CAD는 도면 요소를 읽어 CAD 객체로 옮깁니다. 1장 ①편과 3장 ①편에서 본 웹 도구와 나란히 두었습니다.

표 1. 두 변환 도구 비교

| 구분 | CADFromImage | Scan2CAD |
| --- | --- | --- |
| 운영 형태 | 웹, AI가 도면을 다시 그림 | 데스크톱 독립 프로그램 |
| 입력 | JPG·PNG·TIFF·PDF, 최대 30MB | 이미지·PDF, 다중 페이지 PDF |
| 출력 | AIA·NCS 레이어 DXF, AC1032 DWG | DXF·DWG |
| OCR | 한글 방 이름 인식(직접 시험) | 텍스트 OCR, Enhanced OCR |
| 일괄 변환 | 공개 안내에 일괄 변환 없음 | 폴더·다중 페이지 PDF 한 번에 |
| 자동화 | 공개 안내에 자동화 API 없음 | Python API(Business) |
| 요금 | Free 1크레딧, Starter $9, Architect 월 $29, Studio 월 $79 | Pro 월 $89, 무료 체험판 |

![그림 3: 두 변환 도구 비교: 웹 AI 재구성(CADFromImage)과 데스크톱 변환기(Scan2CAD)](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-03.jpg)

요금 구조부터 다릅니다. CADFromImage는 크레딧을 쓰고, Scan2CAD는 Pro 월 구독입니다. 둘 다 무료로 먼저 써 볼 수 있습니다.

## 2. Scan2CAD는 독립형 데스크톱 프로그램입니다

Scan2CAD는 독립형 데스크톱 CAD 변환 소프트웨어입니다. 별도 CAD 프로그램이나 플러그인 없이 단독으로 실행합니다. 지원 환경은 Windows 7 이상과 macOS 14.8 이상입니다. 무료 체험판도 있습니다.

![그림 4: Scan2CAD는 독립형 데스크톱 프로그램: Windows 7 이상, macOS 14.8 이상, 플러그인 없이 단독 실행](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-04.jpg)

## 3. Scan2CAD가 하는 일

하는 일은 다섯 가지로 정리됩니다. 이미지와 PDF를 DXF·DWG로 바꿉니다. 레이어 구조를 유지하고, 도면 요소를 대응하는 CAD 객체로 인식합니다. 결과물의 실제 축척을 유지하는 정밀 축척 보정 기능도 있습니다. 지원 도면 유형에는 건축 도면과 평면도, 전기 도면, 등고선 지도 등이 들어 있습니다.

![그림 5: Scan2CAD의 기능: DXF·DWG 변환, 레이어 유지, 객체 인식, 정밀 축척 보정, 건축·평면·전기·등고선 도면](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-05.jpg)

## 4. 텍스트를 읽는 OCR과 Enhanced OCR

텍스트 변환은 OCR로 합니다. 도면 안의 글자를 CAD에서 편집할 수 있는 텍스트 객체로 바꿉니다. Enhanced OCR은 그 정확도를 높이는 선택 기능입니다. 공식 요금 안내에는 모든 플랜에 Enhanced OCR 크레딧이 무료로 들어 있다고 적혀 있습니다. 변환할 때마다 크레딧을 하나씩 쓴다고 안내합니다.

![그림 6: 텍스트 OCR과 Enhanced OCR: 도면 글자를 편집 가능한 텍스트 객체로, Enhanced OCR 크레딧은 모든 플랜에 무료 포함](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-06.jpg)

다만 공개 안내에는 한국어 도면 사례가 없습니다. 한글 방 이름과 치수가 어떤 글꼴과 객체로 남는지는 직접 확인해야 합니다. 한글 글꼴이 깨지거나 치수 숫자가 글자 그림으로 남으면 다시 손봐야 합니다.

![그림 7: 한글 도면에서 먼저 볼 것: 방 이름이 편집 가능한 텍스트 객체인지, 글꼴, 치수 표기](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-07.jpg)

## 5. 일괄 변환, Python API, 라이선스

일괄 변환은 지정한 폴더의 여러 파일이나 다중 페이지 PDF를 한 번에 바꾸는 기능입니다. Business 플랜에는 Scan2CAD Automate라는 Python API가 더해집니다. 이 API로 변환을 다른 업무 프로그램과 이어 붙일 수 있습니다.

라이선스는 Standard, Floating Network, Offline 가운데 고릅니다. Business에는 Pro 기능 전체와 일괄 변환, Python API, 네트워크 라이선스, 오프라인 라이선스가 들어갑니다. 다만 오프라인 라이선스에서는 Enhanced OCR을 쓸 수 없다고 공식 안내에 적혀 있습니다. 인터넷이 끊긴 PC라면 이 점을 먼저 봐야 합니다.

![그림 8: 일괄 변환·Python API·라이선스: 폴더와 다중 페이지 PDF 한 번에, Automate API는 Business, Standard·Floating Network·Offline](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-08.jpg)

## 6. 요금

Pro는 월 89달러입니다. 연간 결제로 바꾸면 109달러를 아낀다고 요금 페이지에 적혀 있습니다. 무제한 변환과 Enhanced OCR 크레딧, 24시간 이메일 지원, 업데이트가 들어갑니다. 지원 회신은 보통 2시간 안에 온다고 안내합니다. 자동 갱신이고 언제든 해지할 수 있습니다.

Business는 기업과 자동화를 위한 플랜입니다. 일괄 변환과 Python API, 네트워크·오프라인 라이선스가 붙습니다. 요금은 공식 안내나 문의로 확인해야 합니다. 공식 요금 페이지에서 월 89달러와 연간 결제 할인 109달러를 다시 확인했습니다.

![그림 9: Scan2CAD 요금: Pro 월 $89, 연간 결제 $109 할인, 무료 체험판, Business는 별도 문의](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-09.jpg)

## 7. 같은 평면도로 비교한다면

같은 평면도 한 장을 두 도구에 넣어 결과를 나란히 비교하는 일은 다음 과제로 남아 있습니다. 그때 볼 항목을 먼저 정했습니다. 표 2에 일곱 가지로 정리했습니다.

표 2. 같은 평면도로 두 도구를 비교할 항목

| 볼 항목 | 무엇을 보나 |
| --- | --- |
| 축척 | 알려진 치수 하나와 맞는지, 오차는 몇 mm인지 |
| 한글 텍스트 | 방 이름이 편집 가능한 텍스트 객체로 남는지, 글꼴은 무엇인지 |
| 치수 표기 | 숫자가 치수 객체로 남는지, 값이 원본과 같은지 |
| 레이어 | 이름·색·선 종류가 사무소 기준에 맞는지 |
| 문·창 | 문 스윙 아크와 창문 세 줄 선이 살아 있는지 |
| 벽체 | 닫힌 벽체와 해치가 유지되는지 |
| 객체 수 | 잡선과 가구까지 객체로 남았는지, 걸러졌는지 |

![그림 10: 같은 평면도로 비교할 일곱 항목: 축척, 한글 텍스트, 치수 표기, 레이어, 문·창, 벽체, 객체 수](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-10.jpg)

특히 한글 도면은 텍스트와 치수 표기가 먼저입니다. 선이 그럴듯해도 방 이름이 깨지거나 치수가 그림으로 남으면 도면을 고쳐 쓰기 어렵습니다. 축척은 알려진 치수 하나를 기준으로 오차를 mm 단위로 재 봅니다.

## 8. 도구(파랑)가 하는 일과 사람(주황)이 하는 일

표 3. 도구(파랑)가 하는 일과 사람(주황)이 하는 일

| AI·도구(파랑)가 하는 일 | 사람(주황)이 하는 일 |
| --- | --- |
| 레이어·객체·텍스트를 읽어 DXF·DWG로 옮김 | 원본 도면의 종류와 선명도 확인 |
| OCR로 글자를 편집 가능한 텍스트 객체로 바꿈 | 한글 글꼴·치수 표기·레이어 이름 대조 |
| 일괄 변환과 Python API로 반복 작업을 처리 | 축척 보정과 원본 오버레이 대조 |
| 결과물의 실제 축척을 유지해 내보냄 | 어긋남·간섭 확인, 최종 도면 확정 |

변환기로 바꾸면 일의 속도가 오릅니다. 그래서 더 봐야 할 것은 변환기가 읽은 글자와 숫자입니다. 글자가 깨졌는지, 치수가 원본과 같은지는 사람이 원본과 견줘 봅니다.

![그림 11: 도구(파랑)와 사람(주황)이 나누는 일: 변환과 일괄 처리는 도구, 원본 확인과 글꼴·치수·축척 대조는 사람](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-11.jpg)

## 9. 정리

Scan2CAD는 내 컴퓨터 안에서 도면 요소를 읽어 DXF·DWG로 옮기는 도구입니다. 일괄 변환과 Python API, 오프라인 라이선스가 강점입니다. 다만 한글 도면에서 글꼴과 치수가 어떻게 남는지는 직접 비교해야 합니다.

다음 편에서는 AI가 CAD 안으로 들어가는 흐름을 봅니다. 클로드와 Datum, AutoCAD의 Autodesk Assistant입니다.

![그림 12: 정리: Scan2CAD는 데스크톱에서 요소를 읽어 옮기는 도구, 한글 글꼴과 치수는 직접 비교](assets/posts/ai-guideline-ch3-02-scan2cad-ocr/slide-12.jpg)
