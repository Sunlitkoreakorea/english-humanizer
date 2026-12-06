# 근거

영어판은 사용자가 '합치기만'을 골라서 (2026-12-03) 사람 글과 Claude 글을 직접 비교하지 않았다. 대신 공개 도구들이 밝힌 근거 중 숫자가 있는 것을 골라 처리 수준을 정했다.

## 1. avoid-ai-writing 의 오탐 평가 (가장 중요)

conorbronsdon/avoid-ai-writing `evals/fp-by-rule/2026-11-29/results.json` (탐지기 v3.41.0). 사람 글 377편(문단 903개)과 기계 글 517편(문단 775개)에 규칙 종류마다 몇 편이 걸렸는지 센 것이다. 이 스킬에서 각 패턴의 근거 칸에 'fp a/b'로 적었다.

| 규칙 종류 | 사람 글 | 기계 글 | 이 스킬의 처리 |
|---|---|---|---|
| 문장 길이 균일 (cv < 0.25, 평균 10단어 넘음), 문단 길이 균일 | 8/377 | 137/517 | 1층 strong |
| 문단별 문장부호 밀도 균일 | 0 | 24 | 1층 machine-only |
| 문단 사이 리듬 균일 | 0 | 11 | 1층 machine-only |
| 낱말 다양성 낮음 (MATTR 200) | 0 | 26 | 1층 machine-only. 기계 쪽 26편 중 21편이 기본 모델이라 요즘 모델에는 약함 |
| 기능어 3-gram 엔트로피 낮음 (0.82 미만, 150단어 이상) | 0 | 6 | 1층 machine-only. 2026-12-04 다시 합치기에서 추가 (처음에는 공식을 못 찾아 뺐으나 detector 코드에 있었다) |
| 짧은 명사구 글머리표 | 0 | 9 | 1층 machine-only |
| 군말 (It is important to note that) | 9 | 44 | X01 바로 고침 |
| 챗봇 흔적 | 0 | 6 | C01 바로 고침 |
| 문두 연결어 (Moreover, Furthermore) | 23 | 29 | 판별력 없음. R04 몰림만 |
| 1단계 AI 낱말 (delve, tapestry) | 30 | 39 | 판별력 없음. 낱말 목록 'change'는 읽는 사람의 인상 때문에만 둔다 |
| 공허한 강조어 (genuinely, truly) | 12 | 13 | 판별력 없음. W04 keep |
| 확신 부사 (interestingly, importantly) | 5 | 0 | 오히려 사람 쪽. W05 keep |
| 긴 줄표 | 38 | 8 | 거꾸로: 사람 글에 더 많음. 그래도 글쓴이 규칙(2026-12-03)으로 하나라도 지운다 (P01) |
| 둥근 따옴표 + 줄표 + 옥스퍼드 쉼표 조합 | 13 | 1 | 사람 쪽. 처음에는 뺐고, 2026-12-04 다시 합치기에서 서식 항목(P02)으로만 넣었다. 받는 곳이 곧은 따옴표를 쓸 때만 바꾸고 AI 신호로 세지 않는다 |

한계: 기계 글 대부분이 2022년 ChatGPT(HC3)와 RAID 라서, 요즘 Claude 의 버릇("isn't just X, it's Y", "load-bearing", "I keep coming back to")은 양쪽 모두 0으로 나온다. 'unobserved'는 '사람 글에 안 걸렸다'는 뜻이지 '판별력이 확인됐다'는 뜻이 아니다. 같은 저장소의 다른 숫자(HAP-E: 모델 문장 길이 cv 0.40~0.44, 사람 0.65)도 저장소가 인용한 것이고 직접 확인하지 않았다.

## 2. 연구

| 자료 | 내용 | 이 스킬에서 쓴 곳 |
|---|---|---|
| Reinhart 외, PNAS 2025 | 지시를 따르도록 다듬은 모델은 사람보다 명사화를 2.1배, 분사 구문을 5.3배 쓴다. 다듬기 전 기본 모델은 사람과 비슷하다 | 명사화 지표(`nominal_100`), I02 (", highlighting ..." 꼬리 분사) |
| van Nuenen, arXiv 2026 | AI가 사람 글을 고치면 기능어, 1인칭, 구어 축약이 줄고, 구체적인 인과 설명이 추상 요약으로 바뀐다. "목소리를 살려라"라고 해도 정도만 줄 뿐 방향은 그대로다 | `guard.py`가 고친 글이 이 방향으로 흘렀는지 본다 (1인칭, 인과 연결, 축약형이 줄고 명사화가 늘면 확인) |

## 3. Wikipedia "Signs of AI writing"

blader, adelaidasofia, tseltze, haidrrrry 가 이 안내서를 바탕으로 했다. 의미 부풀리기, 꼬리 분사, 홍보 문구, 모호한 출처, 챗봇 흔적이 여기서 왔다. 안내서는 긴 줄표 남용을 "Historical indicators"(예전 신호)로 옮겼다. 위 평가와 같은 방향이다.

## 4. 한국어판에서 가져온 교훈

- 고치는 사람이 Claude 면 고친 글이 다시 Claude 쪽으로 흐른다. 한국어 시험에서 단어만 바꾼 경우 분류기 확률이 거의 그대로였다 (0.94 → 0.84). 문장을 다시 쓰고 사실을 살려야 움직였다 (0.53).
- 한 가지 신호로 판단하지 않는다. 여러 층에서 겹칠 때 고친다.

## 5. 2026 자료 (2026-12-06 갱신)

글쓴이가 GPTZero 에서 받은 이유 네 가지(모든 주장에 조건, 숫자 뒤 해석 문장, 한계마다 대처법, 거친 곳 없음)를 계기로 2026년 자료를 다시 찾았다. 아래 숫자는 각 자료가 밝힌 것이고 직접 재지 않았다. Graphite 의 배수는 따로 적지 않으면 ChatGPT 이전 사람 웹 글과 비교한 값이다.

| 약자 | 자료 | 이 스킬에서 쓴 곳 |
|---|---|---|
| GR | Graphite, "AI Tells" (2026-09-16), https://graphite.io/research/ai-tells ; "Opus 5.5 update" (2026-10-01), https://graphite.io/research/ai-tells-opus-5-5-update ; "Gemini 4 Argon update" (2026-10-21), https://graphite.io/research/ai-tells-gemini-4-argon-update | 모델별 버릇("matters because", "does not establish", "without requiring", "together these", "looking ahead"). I07, S01, S06, R04 넓힘, H04, I16, 낱말 30개, JR143~JR145 |
| W | Wikipedia, "Signs of AI writing" (2026-12-06 에 읽음), https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing | 2026년 중반부터 늘어난 면책 문구, "Y rather than X", 연결어는 혼자서는 약한 신호, 긴 줄표는 예전 신호. H04, R04 문턱 조정, S49 |
| LI | Liao 외 2026, "Defensive Writing in GPT Models", https://arxiv.org/abs/2610.11355 | GPT-5.4 부터 근거 없는 단서가 늘고 GPT-6 Astra 가 가장 많음. Claude Opus 5.5 는 거의 더하지 않음. H04, H05, JR136 |
| CH | Chang 2026, "A Harness Reducing over-Defensive Writing in Agents by Isolating Objections", https://arxiv.org/abs/2610.36717 | 방어적 문장 다섯 종류(D1 말하지 않은 주장 부정, D2 근거 없는 의심, D3 범위 되풀이, D4 약화, D5 반론 미리 막기). H04, H05, S48, JR136, JR139 |
| CZ | smixs, "Claudisms, 2026 field guide", https://github.com/smixs/awesome-claude-output-styles/blob/main/docs/claudisms-2026.md | "worth stating plainly", "honest caveat", 고친 판을 변경 기록처럼 씀, 압축한 명사 덩어리. I06, JR141, JR142 |
| SL | Robitza, "The One Thing I Hate About Claude" (2026-06-22), https://slhck.info/software/2026/06/22/claudish.html | 같은 Claude 버릇 3단계. I06, JR141, JR142 |
| TY | Tracy Sheen, "The new AI writing tells: what to scrub in 2026" (2026-11-22), https://tracysheen.com/resources/articles/ai-writing-tells-2026 | "This shows", "This means" 첫머리, 상관 대조. S47, S49 |
| CY | Cherryleaf, "Indicators that suggest something was written by AI" (2026-02-13), https://www.cherryleaf.com/2026/02/indicators-that-suggest-something-was-written-by-ai/ | "This means" 버릇, 사람 글의 지저분함이 없음. S47, JR138, JR140 |
| R | van Nuenen 2026, https://arxiv.org/abs/2604.22142 ; Isley, Gaebler, Goel 2026, https://arxiv.org/abs/2609.22549 | AI 로 고친 글은 축약형이 줄고 여러 특징의 분산이 좁아짐, AI 로 표시된 에세이는 기계적으로 더 깨끗함. JR140, 1층 거친 곳 지표 |
| UG | 글쓴이의 GPTZero 보고서 (2026-12-06) | 네 가지 이유. 보고서 문장은 옮기지 않고 예문을 새로 썼다 |

### 사람 글로 확인한 오탐

2022년 이전에 사람이 쓴 글 245편을 받아 새 패턴과 지표를 대 보았다: PubMed Central 논문 고찰 39편, arXiv 초록 196편(cs.CV 118, stat.ME 78), Paul Graham 에세이 10편. 기계 글은 직접 쓴 표본 5편(보고서 3, 에세이 2)이다.

| 항목 | 사람 글에서 걸린 편수 | 기계 표본 5편 중 |
|---|---|---|
| H04 정정 면책 | 0 / 245 | 3 |
| H05 방어적 단서 | 0 / 245 | 2 |
| S47 숫자 뒤 해석 | 0 / 245 | 3 |
| S48 한계와 대처법 | 1 / 245 (논문 고찰 1편) | 3 |
| 1층 `qualified_sent_pct` | 4 / 245 (논문 고찰 3, stat 초록 1) | 보고서 3편 모두 |
| 1층 `rough_edges_1000` | 0 (에세이 10편. 논문류는 재지 않음) | 에세이 2편 모두 |
| 1층 `band_8_20_pct` | 1 / 245 (cv 초록 1) | 3 |

한계: 기계 표본이 작고 직접 쓴 것이라, 걸린다는 것만 보였고 얼마나 잘 가르는지는 모른다. LI 와 GR 의 일부 숫자는 사람 글이 아니라 모델끼리 비교한 값이다.

