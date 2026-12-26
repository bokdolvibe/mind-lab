# 픽랩 | pick-lab

잠깐 멈추고 나를 들여다보는 1분 심리테스트 모음. 설치나 빌드 없이 순수 정적 HTML/CSS/JS로 동작하며, GitHub Pages로 바로 서빙됩니다.

## 라이브 주소

- 허브: https://bokdolvibe.github.io/pick-lab/
- 테스트 01 · 직장·일 번아웃 유형 테스트: https://bokdolvibe.github.io/pick-lab/burnout-test/
- 테스트 02 · 나에게 맞는 모두의 AI는?: https://bokdolvibe.github.io/pick-lab/ai-match-test/
- 테스트 03 · 40억 부동산이 있다면?: https://bokdolvibe.github.io/pick-lab/estate-40b-survey/
- 테스트 04 · 34억 반포124 청약, 내 스타일은?: https://bokdolvibe.github.io/pick-lab/banpo124-survey/
- 테스트 05 · 나의 최애 피자스쿨의 피자는?: https://bokdolvibe.github.io/pick-lab/pizzaschool-survey/
- 결과 공유 링크 예시: https://bokdolvibe.github.io/pick-lab/burnout-test/?result=perfection · https://bokdolvibe.github.io/pick-lab/ai-match-test/?result=modoo · https://bokdolvibe.github.io/pick-lab/estate-40b-survey/?result=allin · https://bokdolvibe.github.io/pick-lab/banpo124-survey/?result=allin84 · https://bokdolvibe.github.io/pick-lab/pizzaschool-survey/?result=goguma

## 테스트 목록

| # | 테스트 | 상태 | 링크 |
|---|--------|------|------|
| 01 | **직장·일 번아웃 유형 테스트** — 출근 전, 내 멘탈 배터리 잔량은? (약 1분 · 10문항 · 6가지 유형) | 공개 | [`/burnout-test/`](./burnout-test/) |
| 02 | **나에게 맞는 모두의 AI는?** — 내 AI 활용 스타일 궁합 테스트 (약 1분 · 10문항 · 6가지 유형) | 공개 | [`/ai-match-test/`](./ai-match-test/) |
| 03 | **40억 부동산이 있다면?** — 노후 부동산 스타일 5문항 앙케이트 (약 30초 · 5문항 · 5가지 스타일) | 공개 | [`/estate-40b-survey/`](./estate-40b-survey/) |
| 04 | **34억 반포124 청약, 내 스타일은?** — 청약 스타일 5문항 앙케이트 (약 30초 · 5문항 · 5가지 스타일) | 공개 | [`/banpo124-survey/`](./banpo124-survey/) |
| 05 | **나의 최애 피자스쿨의 피자는?** — 피자스쿨 최애 메뉴 5문항 앙케이트 (약 30초 · 5문항 · 5가지 유형) | 공개 | [`/pizzaschool-survey/`](./pizzaschool-survey/) |
| 06 | 돈·소비 성향 테스트 | 준비 중 | — |
| 07 | 인간관계 에너지 테스트 | 준비 중 | — |

### Test 01 · 직장·일 번아웃 유형 (6가지)

| 유형 | 배터리 | 성향 | 해시태그 |
|------|--------|------|----------|
| `steady` 🌿 숨 고르는 프로 | 85% | 건강한 리듬 유지형 | #리듬형 #여유 #회복탄력 |
| `caffeine` ☕ 카페인 충전기 | 58% | 체력보다 카페인으로 버티는형 | #카페인 의존 #야근 체질 #근성 |
| `perfection` 📋 완벽주의 과부하 | 42% | 책임감에 스스로 태우는형 | #책임감 #높은 기준 #디테일 집착 |
| `radar` 📡 눈치 레이더 과열 | 35% | 관계·감정노동 방전형 | #눈치 #공감 #감정노동 |
| `autopilot` 🤖 무념무상 생존 모드 | 22% | 감정 끄고 기계처럼 일하는형 | #자동운전 #감정 절전 #무기력 |
| `reboot` 🪫 긴급 절전 모드 | 9% | 지금 당장 리부트가 필요한형 | #위험 신호 #즉시 충전 #리부트 |

**채점 방식** — 10문항의 선택지를 4개 축(신체 고갈 `e`, 완벽주의 `p`, 관계·감정노동 `s`, 무감정·이탈 `d`)에 점수로 더하고, 누적 점수의 가장 큰 축으로 유형을 정합니다. 10문항 중 6개 이상을 건강한 선택지로 답하면 `steady`, '긴급' 선택지가 4개 이상(또는 3개 + 건강한 답이 3개 이하)이면 `reboot`입니다. 전체 `4^10 = 1,048,576` 조합에서 6개 유형 모두 도달 가능함을 검증 스크립트로 확인합니다.

## 구조

```
index.html                허브 랜딩 페이지 (브랜드 · 테스트 01·02·03·04·05 카드 · 다음 테스트 준비 중 카드)
burnout-test/index.html   테스트 01 — CSS/JS 인라인 자체 완결형 (시작 · 질문 · 결과 · 공유)
ai-match-test/index.html  테스트 02 — '나에게 맞는 모두의 AI는?' (시작 · 질문 · 결과 · 공유 · 실시간 통계)
ai-match-test/thumb-card.png   테스트 02 카드형 썸네일 (1200×675)
ai-match-test/thumb-photo.png  테스트 02 실사 사진 기반 썸네일 샘플 (1200×675 · CC0 사진)
ai-match-test/banner.png       테스트 02 버튼형 배너 (1000×240)
estate-40b-survey/index.html   테스트 03 — '40억 부동산이 있다면?' 5문항 앙케이트 (시작 · 질문 · 결과 · 공유 · 통계 숨김)
estate-40b-survey/thumb-photo.png  테스트 03 실사 사진 기반 썸네일 (1200×675 · CC0 사진)
estate-40b-survey/banner.png       테스트 03 버튼형 배너 (1000×240)
banpo124-survey/index.html   테스트 04 — '34억 반포124 청약, 내 스타일은?' 5문항 앙케이트 (시작 · 질문 · 결과 · 공유 · 통계 숨김)
banpo124-survey/thumb-photo.png  테스트 04 실사 사진 기반 썸네일 (1200×675 · CC0 사진)
banpo124-survey/banner.png       테스트 04 버튼형 배너 (1000×240)
pizzaschool-survey/index.html   테스트 05 — '나의 최애 피자스쿨의 피자는?' 5문항 앙케이트 (시작 · 질문 · 결과 · 공유 · 통계 숨김)
pizzaschool-survey/thumb-photo.png  테스트 05 실사 사진 기반 썸네일 (1200×675 · CC0 사진)
pizzaschool-survey/banner.png       테스트 05 버튼형 배너 (1000×240)
scripts/verify_test.py         테스트 01 채점 로직 검증
scripts/verify_ai_match_test.py 테스트 02 채점 로직 검증
scripts/verify_estate40b_test.py 테스트 03 채점 로직 검증
scripts/verify_banpo124_test.py 테스트 04 채점 로직 검증
scripts/verify_pizzaschool_test.py 테스트 05 채점 로직 검증
.nojekyll                 GitHub Pages Jekyll 처리 비활성화
```

### Test 02 · 나에게 맞는 모두의 AI는? (6가지)

| 유형 | 궁합 | 성향 | 해시태그 |
|------|------|------|----------|
| `modoo` 🏠 모두아이 찰떡형 | 95% | 우리말·국내 서비스가 편한 생활형 | #국산 AI #생활 밀착 #한국어 찰떡 |
| `coder` 💻 글로벌 문서·코딩형 | 92% | 긴 문서와 코드를 척척 맡기는 실무형 | #문서 요약 #코딩 #영어 자료 |
| `guardian` 🛡️ 안전 최우선 하이브리드형 | 91% | 정보 지키며 골라 쓰는 신중형 | #보안 #프라이버시 #하이브리드 |
| `creator` 🎨 아이디어 크리에이터형 | 89% | 상상을 글로 옮기는 창작형 | #창작 #브레인스토밍 #문장 |
| `daily` ☕ 가벼운 일상 비서형 | 86% | 필요할 때만 슥 꺼내 쓰는 실용형 | #무료 위주 #짧게 질문 #생활 도우미 |
| `explorer` 🧭 신기술 탐험가형 | 84% | 새 도구를 일단 써 보는 얼리어답터형 | #얼리어답터 #비교 실험 #새기능 |

재미로 보는 사용 습관 테스트이며, 특정 AI 서비스의 공식 추천이나 정부·기관의 안내가 아닙니다.


### Test 04 · 34억 반포124 청약, 내 스타일은? (5가지)

| 유형 | 도전 지수 | 성향 | 해시태그 |
|------|-----------|------|----------|
| `allin84` 🏠 84㎡ 정면돌파형 | 92% | 34억 84㎡, 계약금 6억9천부터 계산하는 도전형 | #84㎡ 정면돌파 #계약금 6억9천 #대담 도전 |
| `smart59` 💰 59㎡ 실속형 | 74% | 계약금 4억9천, 부담 줄여 실속 챙기는 알뜰형 | #59㎡ 실속 #계약금 4억9천 #알뜰 선택 |
| `profit` 📈 시세차익 추격형 | 88% | 인근 50억대 시세, 20억~30억 차익을 노리는 계산형 | #시세차익 #20억~30억 기대 #계산형 |
| `resident` 🏡 실거주 장기사수형 | 81% | 실거주 의무 3년도 좋은, 오래 살 집 마련형 | #2027년 12월 입주 #실거주 3년 #오래 살 집 |
| `observer` 🔭 견본주택 탐방형 | 46% | 일단 구경·조건 확인부터 하는 신중 정보형 | #갤러리 방문 #특공 요건 대조 #신중 정보형 |

재미로 보는 앙케이트이며, 청약·투자·대출 조언이 아닙니다. (실제 청약 조건과 자금 계획은 공고문·전문가 안내를 확인하세요.)

### Test 05 · 나의 최애 피자스쿨의 피자는? (5가지)

| 유형 | 최애 지수 | 성향 | 해시태그 |
|------|-----------|------|----------|
| `goguma` 🍠 고구마피자형 | 92% | 달콤 고구마에 마요머스터드까지, 달콤한 최애형 | #달콤 고구마 #마요머스터드 소스 #10,900원 |
| `potato` 🥔 포테이토피자형 | 88% | 감자·베이컨·마요네즈, 실패 없는 무난한 인기형 | #감자 듬뿍 #베이컨+마요네즈 #11,900원 |
| `bulgogi` 🥩 불고기피자형 | 84% | 한국식 불고기에 양파까지, 익숙해서 더 당기는 인기형 | #한국식 불고기 #양파 듬뿍 #11,900원 |
| `classic` 🍕 치즈·페퍼로니 클래식형 | 79% | 8,900원 치즈피자·9,900원 페퍼로니, 기본이 최고인 클래식형 | #치즈 8,900원 #페퍼로니 9,900원 #기본의 정석 |
| `premium` 🔥 아이리쉬포테이토·직화홀릭바이트형 | 71% | 사워크림 감자와 직화 불맛, 한 끼 제대로 먹는 프리미엄형 | #아이리쉬포테이토 12,900원 #직화홀릭바이트 14,900원 #한 끼 제대로 |

재미로 보는 앙케이트이며, 피자스쿨의 공식 테스트가 아닙니다. (메뉴·가격은 매장과 시점에 따라 달라질 수 있어요.)

### 기능 메모

- **결과 공유**: `?result=<type>` 쿼리로 특정 결과 카드를 바로 열 수 있습니다 (공유 링크 → "나도 테스트 해보기" CTA).
- **공유 버튼**: `결과 링크 복사`(클립보드 + 레거시 폴백), `친구에게 공유하기`(`navigator.share` + 클립보드 폴백), `다시 하기`, `다른 테스트 보기`.
- **광고 자리**: `index.html`과 `burnout-test/index.html`에 주석 처리된 `AD SLOT` 블록이 있어 AdSense / 카카오 AdFit 유닛을 바로 넣을 수 있습니다.
- **글꼴**: Pretendard Variable (CDN) + 시스템 폰트 폴백. 오프라인에서도 시스템 폰트로 정상 표시됩니다.

## 새 테스트 추가 방법

1. `새-테스트/index.html` 폴더를 만들고 `burnout-test/index.html` 구조를 복사합니다.
2. `index.html`의 "다음 테스트" 영역을 카드 링크로 바꿉니다.
3. GitHub Pages(`main` 브랜치 `/` 루트)에 푸시하면 바로 반영됩니다.

## 검증 실행

```bash
python3 scripts/verify_test.py
python3 scripts/verify_ai_match_test.py
python3 scripts/verify_estate40b_test.py
python3 scripts/verify_banpo124_test.py
python3 scripts/verify_pizzaschool_test.py
```

---

재미와 자기 점검을 위한 콘텐츠이며 의학적 진단이 아닙니다. (테스트 02는 특정 AI 서비스의 공식 추천이나 정부·기관의 안내가 아닙니다.)
