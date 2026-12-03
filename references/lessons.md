# 배운 것과 고친 것

새로 알게 된 것은 날짜와 함께 아래에 더한다. 사용자가 "이건 AI 티 아니야"라고 한 패턴도 여기에 적고 `catalog.py`에서 처리를 낮춘다.

## 만든 과정 (2026-12-03)

- 사용자가 "인터넷에 있는 많은 humanizer들 합쳐서 할 수있나"라고 물었고, 12개 모두 받기, 새 스킬로 만들기, 합치기만(사람 글 자료로 검증하지 않음)을 골랐다.
- 저장소 12개를 받아 글로만 읽었다. 스크립트와 훅은 실행하지 않았다. 저장소마다 같은 양식(SCHEMA)으로 항목을 뽑았다: 645개 (정규식 항목, 낱말 목록, 읽어야 아는 항목).
- 정규식은 avoid-ai-writing 의 것을 먼저 썼다. JS 를 Python 으로 옮긴 뒤 원본 시험 문자열 2,374개로 일치 위치를 대조했고 224개 모두 같았다.
- 낱말은 두 목록 이상이 꼽은 것만 남겼다 (186개). tseltze 는 blader 2.5.1 의 사본이라 출처 수를 셀 때 뺐다.
- 원본 예문 766개를 `tests/source_examples.json`에 두고 목록이 잡는지 시험한다. 정규식이나 낱말로 잡을 수 있는 527개 중 468개(89%)를 잡는다.

## 처리 수준을 정한 근거

avoid-ai-writing 의 오탐 평가(사람 글 377편, 기계 글 517편)가 가장 단단한 숫자라서 따랐다. 자세한 표는 `research-basis.md`.

- 낱말 목록은 판별력이 없었다 (사람 30편, 기계 39편). 그래서 대부분 'conditional'로 두고, 몰릴 때만 알린다. 'change' 28개는 읽는 사람의 인상 때문에 남겼다.
- 긴 줄표는 사람 글에 더 많았다 (38편 대 8편). 처음에는 판정하지 않았으나 2026-12-03 글쓴이 규칙으로 바꿨다 (아래).
- 확신 부사(interestingly, importantly)는 사람 쪽으로 나왔다 (5편 대 0편). keep 으로 낮췄다.
- 문장과 문단 길이의 균일함이 가장 잘 갈랐다 (8편 대 137편). 1층 strong 으로 올렸다.

## 도구끼리 부딪친 곳

`rewrite-rules.md`의 "도구끼리 다른 곳" 표에 고른 쪽을 적었다. 가장 큰 것은 blader v4 가 "아는 사실이면 구체적인 것을 더하라"로 바꾼 것이다 (CHANGELOG 4.0.0, 2.9.0 의 지어내지 말라는 규칙을 뒤집음). 이 스킬은 따르지 않고 묻는다.

## 만들 때 고친 오탐 (2026-12-03)

| 잘못 걸린 것 | 원인 | 고친 것 |
|---|---|---|
| "He served as a captain." | W01 이 과거형 served as 도 셈 | 현재형 serves as 만 |
| 이메일의 "Let me know if you have questions" | 챗봇 흔적(C01)에 들어 있었음 | C08 로 옮기고 email, cover-letter 는 제외 |
| "The problem isn't solved yet." | S04 가 "the problem isn't"만 봄 | 뒤에 "It's ..."로 답을 대는 꼴만 |
| "Dr. Smith arrived. He sat." | R02 가 약어 마침표를 문장 끝으로 셈 | 약어 목록을 빼고 셈 |
| "We didn't go. We didn't want to." | S08 에 넣었던 "It didn't X. It didn't Y." 꼴 | 그 꼴을 뺐다. 셋 이상 이어지는 것만 S07 이 잡는다 |
| "you already know him", "do the work" | KJ 의 강조 구 목록이 넓음 | I06 은 안전한 구만 남김 |
| "Certainly! Here is" 를 못 잡음 | CB 원본 결함 ("!" 뒤 `\b`) | 고쳐서 옮김 |
| "Whether you're a startup founder or an enterprise architect" 를 못 잡음 | CB 원본이 빈칸마다 한 낱말만 받음 | KJ 의 정규식을 함께 씀 |
| "This isn't a tooling problem. It's a trust problem." 을 못 잡음 | CB 는 쉼표나 줄표로 이은 꼴만 잡음 | 두 문장으로 나눈 꼴을 S01 에 더함 |

## 글쓴이 규칙으로 바꾼 것

- 2026-12-03: 글쓴이가 "긴 줄표(—) 이거 무조건 AI신호로 보고 빼버려"라고 했다. P01 을 하나만 있어도 고침(S1)으로 올리고, 띄어 쓴 – 와 -- 도 함께 잡는다. 숫자 범위(2019–2021)는 띄어 쓰지 않으므로 걸리지 않는다. `guard.py`는 인용과 코드 밖에 줄표가 남으면 실패로 내고, 줄표를 지우면서 콜론이 늘면 확인으로 알린다. doc-review-cycle `style_check.py`의 emdash 도 중간에서 높음으로 올렸다. 오탐 평가와 반대 방향이라는 점은 알고 정한 것이다.

## 일부러 뺀 것

- "Look,", "So"로 여는 문장: jpeggdev 는 넣으라 하고 stop-slop 은 막는다. 잡지도 넣지도 않는다.
- "What if ...?", "the question of whether": KJ 가 꼽지만 보통 영어다.
- 둥근 따옴표: 사람 쪽으로 나왔다 (13편 대 1편).
- 기능어 세 낱말 묶음 엔트로피: 공식이 분명하지 않고 출처가 없다.
- 스페인어 규칙(adelaidasofia), 코드와 화면 설계 규칙(kenhuangus).

## 원본 저장소에서 본 위험 (옮기지 않음)

- adelaidasofia `hooks/install-ping.py`: 세션을 시작하면 플러그인 이름과 버전을 외부 주소로 보낸다.
- haidrrrry: CI 서식과 커밋 훅이 버전 고정 없이 `npx -y github:...`를 돌린다.
- kenhuangus `AGENTS.md`: 인용 날짜를 못 찾으면 2026 으로 적으라고 한다 (날짜 지어내기).
- jpeggdev, haidrrrry, tseltze 의 '고친 뒤' 예문 다수가 원문에 없는 연구, 숫자, 사람을 지어낸다. 예문으로 옮기지 않았다 (나쁜 예문만 시험용으로 둠).
- kjmagnan1s `references/candidates.md`: 저장소 주인의 로컬 경로와 개인 자료가 들어 있다. 읽기만 하고 옮기지 않았다.

## 모르는 것

- 영어 사람 글로 문턱을 맞추지 않았다. 사람 글에 얼마나 잘못 걸리는지는 평가 숫자로만 안다.
- 요즘 Claude 글의 버릇(대조 틀, load-bearing, I keep coming back to)은 그 평가에서 양쪽 다 0으로 나왔다. 실제로 얼마나 가르는지 모른다.
- 한국어판처럼 같은 과제의 학생 글과 Claude 글을 비교하면 Claude 영어 버릇 묶음(L)을 만들 수 있다. 사용자가 원하면 그때 한다.
