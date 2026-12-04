# 합친 기록 (merge map)

공개 영어 humanizer 12개에서 뽑은 항목 645개가 이 스킬의 어디로 갔는지 적었다. 2026-12-04 다시 합치기 때 작업용 추출 자료(보관하지 않음)로 자동으로 만들었다. 처음 합칠 때(2026-12-03)는 읽어야 아는 항목을 한 줄짜리 점검표 22개로 줄였고, 한 목록만 꼽은 낱말과 둥근 따옴표 등을 뺐다. 이번에는 겹치는 것만 합치고 모두 넣었다.

| 결과 | 항목 수 |
|---|---|
| 패턴이나 낱말 목록이 잡음 (정규식 갈래 모두, 예문 모두, 낱말 모두) | 383 |
| 읽어야 아는 규칙으로 옮김 (judgment-rules.md) | 226 |
| 일부러 뺌 | 36 |

원본이 든 나쁜 예문(정규식과 낱말 목록 항목, 뺀 항목 제외) 520개 중 520개를 잡는다. 빈칸 틀로 적힌 예문 31개는 빈칸에 보통 낱말을 넣어 시험한다 (tests/source_examples.json 의 test_text).

칸 설명: '어디로'의 S01 같은 번호는 patterns.json, 'L:등급:낱말' 은 lexicon.json 의 낱말(change, conditional, weak), JR 번호는 judgment-rules.md 의 규칙이다. 메모의 'words' 는 원본 낱말이 lexicon 의 어느 등급에 들어갔는지 센 것이고, covered 는 패턴이나 더 긴 낱말이 이미 잡는다는 뜻, in construction 은 원본 정규식이 그 낱말을 특정 구문 안에서만 찾으므로(예: without sacrificing quality 의 quality) 낱말 대신 그 구문을 갈래 점검으로 확인했다는 뜻이다.

'regex branches k/n caught' 는 원본 정규식을 맨 바깥 | 로 나눈 갈래마다 견본 문장을 만들어, 이 스킬의 패턴이나 낱말 목록이 잡는지 본 결과다. 견본을 자동으로 만들 수 없는 갈래(이모지 범위, 보이지 않는 문자, 닮은꼴 글자 등)는 손으로 쓴 시험 문장으로 확인했다(by hand test). 'some forms left out' 은 갈래의 다른 꼴은 잡지만 일부러 뺀 꼴이 있다는 뜻이고, 그 까닭을 함께 적었다.


## AD

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| 1 | Undue Emphasis on Significance, Legacy, and Broader Trends | wordlist | pattern | I01, L:change:pivotal, L:weak:the evolution of, L:weak:evolution | regex branches 1/1 caught; examples 1/1 caught; words: covered 17 |
| 2 | Undue Emphasis on Notability and Media Coverage | wordlist | pattern | A03, L:weak:cited in [a list of outlets], L:weak:maintains [a], A01 | regex branches 1/1 caught; examples 2/2 caught; words: covered 4 |
| 3 | Superficial Analyses with -ing Endings | regex | pattern | L:conditional:symbolizing, L:weak:land, L:weak:diverse, L:conditional:reflecting | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 2, lexicon:conditional 7, lexicon:weak 2 |
| 4 | Promotional and Advertisement-like Language | wordlist | pattern | L:weak:rich, I01, L:conditional:nestled, L:conditional:vibrant | regex branches 1/1 caught; examples 1/1 caught; words: covered 5, lexicon:change 2, lexicon:conditional 8, lexicon:weak 1 |
| 5 | Vague Attributions and Weasel Words | wordlist | pattern | I01, A01, L:conditional:crucial, L:conditional:ecosystem | regex branches 1/1 caught; examples 1/1 caught; words: covered 6 |
| 6 | Outline-like "Challenges and Future Prospects" Sections | wordlist | pattern | S21 | regex branches 2/2 caught; examples 1/1 caught; words: covered 4 |
| 7 | Overused "AI Vocabulary" Words | wordlist | pattern | L:conditional:additionally, L:weak:x is the y of z, R04, L:change:testament | regex branches 1/1 caught; examples 2/2 caught; words: covered 2, lexicon:change 6, lexicon:conditional 11, lexicon:weak 4 |
| 8 | Avoidance of "is"/"are" (Copula Avoidance) | wordlist | pattern | I01, L:weak:features, L:weak:features [a], W01 | regex branches 2/2 caught; examples 1/1 caught; words: covered 3, lexicon:weak 4 |
| 9 | Negative Parallelisms and Tailing Negations | regex | pattern | S04, S01, S09, L:weak:no guessing | regex branches 5/5 caught; examples 2/2 caught; words: covered 1, lexicon:weak 3 |
| 10 | Rule of Three Overuse | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| 11 | Elegant Variation (Synonym Cycling) | judgment | rule | JR107 | reading only |
| 12 | False Ranges | judgment | rule | JR049 | reading only |
| 13 | Passive Voice and Subjectless Fragments | judgment | rule | JR016 | reading only |
| 14 | Em Dash Overuse | regex | pattern | P01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| 15 | Overuse of Boldface | regex | pattern | L:weak:results, F01, F07, L:weak:key | regex branches 1/1 caught; examples 1/1 caught |
| 16 | Inline-Header Vertical Lists | regex | pattern | F02, F01, F07, W05 | regex branches 1/1 caught; examples 2/2 caught |
| 17 | Title Case in Headings | regex | pattern | F03, L:weak:strategic, F07 | regex branches 1/1 caught; examples 1/1 caught |
| 18 | Emojis | regex | pattern | F04, F07, F01 | regex branches 1/1 caught, 1 by hand test; examples 2/2 caught |
| 19 | Curly Quotation Marks | regex | pattern | P02 | regex branches 1/1 caught, 1 by hand test; examples 1/1 caught; words: covered 2 |
| 20 | Collaborative Communication Artifacts | wordlist | pattern | L:weak:revolution, C01, C08, C12 | regex branches 2/2 caught; examples 1/1 caught; words: covered 8, lexicon:conditional 1 |
| 21 | Knowledge-Cutoff Disclaimers | wordlist | pattern | C03 | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, in construction 1 |
| 22 | Sycophantic/Servile Tone | wordlist | pattern | L:weak:complex, W04, C12, C02 | regex branches 1/1 caught; examples 1/1 caught; words: covered 4, lexicon:conditional 1 |
| 23 | Filler Phrases | wordlist | pattern | X01, W02, L:weak:note that, L:weak:important | regex branches 1/1 caught; examples 3/3 caught; words: covered 6 |
| 24 | Excessive Hedging | judgment | rule | JR110 | scripts: pattern H01 and guard.py hedge counts |
| 25 | Generic Positive Conclusions | wordlist | pattern | L:weak:excellence, L:conditional:look, I01, L:conditional:journey | regex branches 1/1 caught; examples 1/1 caught; words: covered 4 |
| 26 | Hyphenated Word Pair Overuse | wordlist | pattern | L:weak:deliver, W10 | regex branches 1/1 caught; examples 1/1 caught; words: covered 8, lexicon:weak 2 |
| 27 | Persuasive Authority Tropes | wordlist | pattern | L:conditional:what, L:weak:matters, W04, L:conditional:at its core | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, lexicon:conditional 2, lexicon:weak 2 |
| 28 | Signposting and Announcements | wordlist | pattern | L:conditional:dive into, L:conditional:what, L:conditional:how, S26 | regex branches 1/1 caught; examples 1/1 caught; words: covered 6 |
| 29 | Fragmented Headers | judgment | rule | JR005 | reading only |
| soul-1 | Every sentence is the same length and structure | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| soul-2 | No opinions, just neutral reporting | judgment | rule | JR088 | reading only |
| soul-3 | No acknowledgment of uncertainty or mixed feelings | judgment | rule | JR086 | reading only |
| soul-4 | No first-person perspective when appropriate | judgment | rule | JR087 | reading only |
| soul-5 | No humor, no edge, no personality | judgment | rule | JR093 | reading only |
| soul-6 | Reads like a Wikipedia article or press release | judgment | rule | JR089 | reading only |
| es-1 | Spanish: inflated connectors | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-2 | Spanish: formulaic openers | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-3 | Spanish: promotional inflation | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-4 | Spanish: copula avoidance | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-5 | Spanish: generic closers | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-6 | Spanish: signposting | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-7 | Spanish: academic inflation | wordlist | excluded | - | Spanish rules; this skill is English only |
| es-8 | Spanish: sycophantic openers | wordlist | excluded | - | Spanish rules; this skill is English only |
| density-abstract | Abstract nouns dominate over concrete ones | judgment | rule | JR099 | reading only |
| density-contractions | Absence of contractions, colloquialisms, slang | judgment | rule | JR080 | scripts: guard.py contraction checks |
| density-paragraphs | Uniform paragraph lengths | judgment | rule | JR039 | scripts: measure.py para_len_cv |
| doctype-linkedin | LinkedIn: generic 'this made me think' openers | wordlist | pattern | lexicon.json (weak) | regex branches 1/1 caught; words: lexicon:weak 1 |
| doctype-email | Email: warmup phrases and sign-off sycophancy | judgment | rule | JR131 | reading only |

## BL

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| 1 | Not X but Y | regex | pattern | S01, S04, L:conditional:which, L:weak:every | regex branches 5/5 caught; examples 3/3 caught; words: covered 7, in construction 1 |
| 2 | One-line closers and dramatic fragments | judgment | rule | JR014 | scripts: patterns S24, I06 (surface forms) |
| 3 | Sayings that sound deep | wordlist | pattern | S34, L:conditional:what, L:weak:matters, W04 | regex branches 1/1 caught; examples 2/2 caught; words: covered 5, lexicon:conditional 2, lexicon:weak 6 |
| 4 | Staged run-up before the point | wordlist | pattern | L:conditional:how, S13, L:conditional:dive into, L:conditional:what | regex branches 2/2 caught; examples 3/3 caught; words: covered 16, in construction 1, lexicon:conditional 1, lexicon:weak 1 |
| 5 | Arguing with no one | wordlist | pattern | S35, L:weak:every | regex branches 1/1 caught; examples 2/2 caught; words: covered 10, lexicon:conditional 1 |
| 6 | Forced triads | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| 7 | Repeated sentence openings | judgment | rule | JR033 | scripts: pattern R04 and measure.py starter_pct |
| 8 | Dashes as the universal connector | regex | pattern | P01 | regex branches 3/3 caught, 1 by hand test; examples 2/2 caught; words: covered 3 |
| 9 | Stacked qualifiers | wordlist | pattern | L:weak:outcomes, H01, L:weak:potential | regex branches 1/1 caught; examples 1/1 caught; words: covered 2, lexicon:weak 4 |
| 10 | Hyphenated pairs everywhere | regex | pattern | L:weak:well-documented, W10, L:weak:process | regex branches 1/1 caught; examples 1/1 caught; words: covered 5, lexicon:weak 1 |
| 11 | Passive voice and missing subjects | judgment | rule | JR016 | reading only |
| 12 | Overused AI words | wordlist | pattern | L:conditional:additionally, L:weak:x is the y of z, R04, L:change:testament | regex branches 1/1 caught; examples 2/2 caught; words: covered 2, lexicon:change 8, lexicon:conditional 13, lexicon:weak 7 |
| 13 | Inflated significance | wordlist | pattern | I01, L:change:pivotal, L:weak:the evolution of, L:weak:evolution | regex branches 1/1 caught; examples 3/3 caught; words: covered 20 |
| 14 | Vague connection or association | wordlist | pattern | I14, L:conditional:which | regex branches 1/1 caught; examples 2/2 caught; words: covered 6 |
| 15 | Shallow -ing phrases | regex | pattern | L:conditional:symbolizing, L:weak:land, L:weak:diverse, L:conditional:reflecting | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 2, lexicon:conditional 7, lexicon:weak 2 |
| 16 | Sales language | wordlist | pattern | L:weak:rich, I01, L:conditional:nestled, L:conditional:vibrant | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, lexicon:change 1, lexicon:conditional 8, lexicon:weak 2 |
| 17 | Borrowed authority | wordlist | pattern | A01, A03, I01, L:conditional:crucial | regex branches 1/1 caught; examples 3/3 caught; words: covered 8, lexicon:weak 4 |
| 18 | Avoiding is, are, and has | wordlist | pattern | I01, L:weak:features, L:weak:features [a], W01 | regex branches 2/2 caught; examples 1/1 caught; words: covered 3, lexicon:weak 8 |
| 19 | Bold as decoration | regex | pattern | F01, F07, L:weak:results, L:weak:key | regex branches 1/1 caught; examples 2/2 caught |
| 20 | Decorative headings | regex | pattern | F07, F03, L:weak:strategic, F04 | regex branches 2/2 caught, 1 by hand test; examples 3/3 caught; words: covered 1 |
| 21 | Curly quotation marks | regex | pattern | P02 | regex branches 1/1 caught, 1 by hand test; examples 1/1 caught; words: covered 2 |
| 22 | Chatbot residue | wordlist | pattern | C12, C01, C08, C02 | regex branches 2/2 caught; examples 2/2 caught; words: covered 9, lexicon:conditional 1 |
| 23 | Knowledge-limit disclaimers and guesses | wordlist | pattern | C03, L:weak:maintains [a], L:weak:maintains, L:conditional:shape | regex branches 1/1 caught; examples 3/3 caught; words: covered 10, in construction 2, lexicon:weak 1 |
| 24 | A heading repeated in the first sentence | judgment | rule | JR005 | reading only |
| 25 | Writing about the document instead of its subject | judgment | rule | JR064 | reading only |
| 26 | Re-explaining what the reader knows | judgment | rule | JR056 | reading only |

## CB

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| tier1:words | Tier 1A AI vocabulary (single words) | wordlist | pattern | L:change:delve, L:weak:results | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, lexicon:change 11, lexicon:conditional 19 |
| tier1:delve-into | "delve into" | regex | pattern | L:change:delve | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1:landscape | "landscape" (metaphor) | regex | pattern | L:conditional:landscape | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 1 |
| tier1:realm | "realm" | regex | pattern | lexicon.json (change) | regex branches 1/1 caught; words: lexicon:change 1 |
| tier1:testament-to | "testament to" | regex | pattern | I01, L:change:testament | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1:leverage | "leverage" (verb) | regex | pattern | L:conditional:leverage | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 4 |
| tier1:watershed-moment | "watershed moment" | regex | pattern | I01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1:marking-a-pivotal-moment | "marking a pivotal moment" | regex | pattern | I01, L:change:pivotal | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1:future-looks-bright | "the future looks bright" | regex | pattern | I01, S23, L:conditional:look | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1:only-time-will-tell | "only time will tell" | regex | pattern | S23 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1:despite-challenges-thrive | "despite challenges ... continues to thrive" (formulaic challenge) | regex | pattern | I01, S21 | regex branches 1/1 caught; examples 2/2 caught; words: in construction 2 |
| tier1:deep-dive | "deep dive" | regex | pattern | L:conditional:dive into, L:weak:dive, L:conditional:deep dive | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 1 |
| tier1:dive-into | "dive into" | regex | pattern | L:conditional:dive into, L:weak:dive, L:conditional:deep dive | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 1 |
| tier1:unpack | "unpack / unpacking" | regex | pattern | L:conditional:unpack | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 2 |
| tier1:complexities | "complexities" | regex | pattern | L:weak:complexity | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:weak 1 |
| tier1:thought-leader | "thought leader / thought leadership" | regex | pattern | L:conditional:thought leader, L:change:thought leadership | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 1, lexicon:conditional 1 |
| tier1:best-practices | "best practices" | regex | pattern | L:conditional:best practices | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 1 |
| tier1:at-its-core | "at its core" | regex | pattern | L:conditional:at its core | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 1 |
| tier1-clarity:in-order-to | "in order to" (Tier 1B clarity) | regex | pattern | X01, W02 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1-clarity:due-to-the-fact-that | "due to the fact that" (Tier 1B clarity) | regex | pattern | X01, W02 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1-clarity:serves-as | "serves as" (Tier 1B clarity, copula avoidance) | regex | pattern | I01, W01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| tier1-clarity:features-verb | "features" as a verb (Tier 1B clarity, copula avoidance) | regex | pattern | L:weak:features [a], L:weak:features, W01 | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:weak 1 |
| tier1-clarity:boasts | "boasts" (Tier 1B clarity, copula avoidance) | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 1 |
| tier1-clarity:utilize | "utilize" (Tier 1B clarity) | regex | pattern | lexicon.json (conditional) | regex branches 1/1 caught; words: lexicon:conditional 4 |
| tier1:showcase | "showcase / showcasing" | regex | pattern | L:change:showcase | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 4 |
| tier1:embark | "embark" | regex | pattern | lexicon.json (change) | regex branches 1/1 caught; words: lexicon:change 4 |
| tier1-clarity:commence | "commence" (Tier 1B clarity) | regex | pattern | W02 | regex branches 1/1 caught; examples 1/1 caught; words: covered 4 |
| tier1-clarity:ascertain | "ascertain" (Tier 1B clarity) | regex | pattern | W02 | regex branches 1/1 caught; examples 1/1 caught; words: covered 4 |
| tier1-clarity:endeavor | "endeavor / endeavour" (Tier 1B clarity) | regex | pattern | L:conditional:endeavor | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 2 |
| tier1:underscores | "underscores / underscoring / underscored" | regex | pattern | L:change:underscore | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 3 |
| tier1:load-bearing | "load-bearing" (metaphor, abstract-noun boundary) | regex | pattern | W08, W04, W06 | regex branches 1/1 caught, 1 by hand test; examples 1/1 caught; words: covered 1 |
| tier2:words | Tier 2 cluster words | wordlist | pattern | L:conditional:navigate, L:weak:shift, L:conditional:paradigm, L:change:paradigm-shifting | regex branches 1/1 caught; examples 2/2 caught; words: lexicon:change 7, lexicon:conditional 36, lexicon:weak 5 |
| tier2:deeply | "deeply" significance collocations (conditional Tier 2) | regex | pattern | W04, W07, L:conditional:integrate, I01 | regex branches 1/1 caught; examples 3/3 caught; words: covered 12 |
| tier3:words | Tier 3 density words | wordlist | pattern | L:weak:verbatim | regex branches 1/1 caught, 1 with some forms left out: joined spellings without hyphens (stateoftheart, bestinclass): not an AI sign; examples 1/1 caught; words: covered 3, lexicon:conditional 12, lexicon:weak 7 |
| tier3-phrase | Tier 3 boilerplate phrases (repeated) | regex | pattern | X05 | regex branches 10/10 caught; examples 2/2 caught; words: covered 10 |
| tier3-phrase-cluster | Tier 3 boilerplate phrase cluster | regex | pattern | X05, W10 | regex branches 10/10 caught |
| transition | AI transition phrases | regex | pattern | L:conditional:moreover, R04, L:weak:in today's [x], S18 | regex branches 13/13 caught; examples 3/3 caught; words: covered 7, lexicon:conditional 4, lexicon:weak 3 |
| chatbot | Chatbot artifacts | regex | pattern | C01, C08, C12, L:conditional:in this article | regex branches 9/9 caught, 4 by hand test; examples 3/3 caught; words: covered 9 |
| sycophantic | Sycophantic tone | regex | pattern | C02, C12, W04, C01 | regex branches 4/4 caught; examples 3/3 caught; words: covered 4 |
| filler | Filler phrases | regex | pattern | X01, L:weak:note that, L:weak:important, X02 | regex branches 4/4 caught; examples 3/3 caught; words: covered 4 |
| generic-conclusion | Generic conclusions | regex | pattern | S23, I01, L:conditional:look | regex branches 4/4 caught; examples 3/3 caught; words: covered 4 |
| lets-construction | "Let's" constructions | regex | pattern | S26, L:conditional:explore, L:conditional:look | regex branches 5/5 caught; examples 3/3 caught; words: covered 9 |
| reasoning-artifact | Reasoning chain artifacts | regex | pattern | C07, C13, L:weak:process | regex branches 6/6 caught; examples 3/3 caught; words: covered 6 |
| significance-inflation | Significance inflation | regex | pattern | I01, L:weak:the evolution of, L:weak:evolution, L:change:pivotal | regex branches 4/4 caught; examples 2/2 caught; words: covered 4 |
| vague-attribution | Vague attributions | regex | pattern | A01 | regex branches 4/4 caught; examples 3/3 caught; words: covered 4 |
| hollow-intensifier | Hollow intensifiers | regex | pattern | W04 | regex branches 5/5 caught; examples 3/3 caught; words: covered 6 |
| emotional-flatline | Stock reaction framing (emotional flatline) | regex | pattern | V01, S44, L:conditional:what, L:weak:discover | regex branches 6/6 caught; examples 3/3 caught; words: covered 6 |
| lingering-attention | Lingering-attention claims | regex | pattern | V02, L:weak:thinking | regex branches 5/5 caught; examples 3/3 caught; words: covered 4, in construction 1 |
| novelty-inflation | Novelty inflation (scarcity-of-knowledge framings) | regex | pattern | S12, W06, W08, A02 | regex branches 4/4 caught; examples 3/3 caught; words: covered 4 |
| cutoff-disclaimer | Cutoff disclaimers and AI self-identification | regex | pattern | C03, L:weak:model, C08, L:weak:real | regex branches 8/8 caught; examples 3/3 caught; words: covered 7, in construction 1 |
| ai-placeholder | Unfilled placeholders | regex | pattern | C04 | regex branches 6/6 caught; examples 3/3 caught; words: covered 6, in construction 2 |
| ai-citation-markup | Chatbot citation markup leaks | regex | pattern | C05 | regex branches 5/5 caught; examples 3/3 caught; words: covered 5 |
| ai-utm-source | AI-tool URL parameters | regex | pattern | C06, C05 | regex branches 2/2 caught; examples 3/3 caught; words: covered 1, in construction 5 |
| template-phrase | Template phrases (slot-fill constructions) | regex | pattern | S28, L:weak:whether you're a, L:weak:architect | regex branches 3/3 caught; examples 3/3 caught; words: covered 3 |
| false-concession | False concession structure | regex | pattern | S10, L:weak:impressive | regex branches 2/2 caught; examples 2/2 caught; words: in construction 6 |
| rhetorical-question | Rhetorical question openers | regex | pattern | S16, L:conditional:what, L:conditional:why, S45 | regex branches 3/3 caught; examples 3/3 caught; words: covered 3 |
| hedge-stack | Hedge-stacked predictions | regex | pattern | H01, L:conditional:create, L:weak:potential, L:conditional:unlock | regex branches 2/2 caught; examples 3/3 caught; words: covered 2 |
| future-narrative | Generic future-narrative closers | regex | pattern | S23, L:weak:important | regex branches 2/2 caught; examples 2/2 caught; words: covered 2 |
| real-actual-inflation | "Real/actual" adjective inflation | regex | pattern | W03, L:weak:real, W04 | regex branches 1/1 caught; examples 3/3 caught; words: covered 1 |
| social-cta-closer | Social endorsement / engagement-bait closers | regex | pattern | I09, L:weak:worth your time, L:weak:thank me later | regex branches 10/10 caught; examples 3/3 caught; words: covered 8, lexicon:weak 2 |
| performed-insight | Performed-insight phrases | regex | pattern | I08, I06, L:weak:matters | regex branches 10/10 caught; examples 3/3 caught; words: covered 9, lexicon:weak 1 |
| performed-insight:staged-discovery | Staged discovery (performed insight) | regex | pattern | I08, L:weak:real | regex branches 2/2 caught, 1 by hand test; examples 2/2 caught; words: in construction 1, lexicon:weak 1 |
| negation-chain | Negation chains | regex | pattern | S07, S36 | regex branches 3/3 caught, 1 by hand test; examples 3/3 caught; words: covered 2, in construction 1 |
| negative-parallelism:reveal | Negative parallelism, minimizer reveal ("isn't just X, it's Y") | regex | pattern | S01, L:weak:trust, L:weak:just, S04 | regex branches 1/1 caught; examples 2/2 caught; words: in construction 4 |
| negative-parallelism:contrast | Negative parallelism, plain contrast and split-sentence reveal | regex | pattern | S04, S02, S35, L:weak:trust | regex branches 2/2 caught; examples 2/2 caught; words: covered 4 |
| negative-parallelism:minimizer | Minimizer contrast ("rather than merely/simply/just", "is not simply") | regex | pattern | S06, L:weak:the goal is, R05, W04 | regex branches 2/2 caught, 1 by hand test; examples 1/1 caught; words: covered 4 |
| tradeoff-free-promise | Tradeoff-free promises ("without sacrificing quality") | regex | pattern | I05, L:weak:faster, L:conditional:without compromising | regex branches 1/1 caught; examples 2/2 caught; words: in construction 9, lexicon:conditional 1 |
| trailing-significance-participle | Trailing significance participle (", highlighting its commitment to...") | regex | pattern | L:conditional:commitment to, I02, X05, L:weak:highlight | regex branches 1/1 caught; examples 1/1 caught; words: in construction 8, lexicon:change 2, lexicon:conditional 3, lexicon:weak 7 |
| less-more-reframe | "Less like X, more like Y" reframes | regex | pattern | S11, L:weak:think of, S33 | regex branches 1/1 caught; examples 2/2 caught; words: in construction 3 |
| dev-blog-boilerplate | Dev-blog boilerplate | regex | pattern | I12, L:weak:just | regex branches 4/4 caught; examples 3/3 caught; words: covered 5 |
| formulaic-opener | Formulaic openers | regex | pattern | L:weak:rapidly-evolving, S18, L:weak:evolve | regex branches 5/5 caught; examples 1/1 caught; words: covered 2, in construction 3 |
| speculative-opener | Speculative scenario openers | regex | pattern | S19, L:conditional:where, S33, L:weak:imagine a world | regex branches 1/1 caught; examples 3/3 caught; words: covered 3 |
| launch-intro | Launch-copy dramatic introductions | regex | pattern | S20 | regex branches 2/2 caught; examples 2/2 caught; words: in construction 4 |
| crowd-contrast | Dramatized contrast against the crowd | regex | pattern | S31, W06 | regex branches 3/3 caught; examples 2/2 caught; words: covered 3 |
| fake-casual-prop | Fake-casual props (stage directions and wink asides) | regex | pattern | V03, L:weak:real, W04 | regex branches 2/2 caught; examples 3/3 caught; words: covered 11 |
| parenthetical-hedge | Parenthetical hedging asides | regex | pattern | H02, L:weak:precise, W05, L:weak:perhaps | regex branches 4/4 caught; examples 3/3 caught; words: covered 5 |
| title-case-header | Title Case section headers | regex | pattern | F03, L:weak:strategic, L:weak:key, F07 | regex branches 1/1 caught; examples 2/2 caught |
| confidence-calibration | Confidence calibration phrases (emphasis stacking) | regex | pattern | W05, R04 | regex branches 7/7 caught; examples 3/3 caught; words: covered 5, lexicon:weak 2 |
| unnecessary-hyphenation:open | Unnecessary hyphenation: welded open noun phrases | regex | pattern | W12, L:weak:impact, L:weak:strategy | regex branches 7/7 caught; examples 3/3 caught |
| unnecessary-hyphenation:closed | Unnecessary hyphenation: compounds whose standard spelling is closed | regex | pattern | W12, L:weak:map | regex branches 4/4 caught; examples 3/3 caught |
| unnecessary-hyphenation:attributive | Unnecessary hyphenation: attributive-only forms used adverbially or as nouns | regex | pattern | W12, W10, L:weak:real | regex branches 3/3 caught; examples 3/3 caught |
| em-dash | Em dash overuse | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 2 |
| formatting:bold | Bold overuse | regex | pattern | F01 | regex branches 1/1 caught |
| hashtag-stuff | Hashtag stuffing | regex | pattern | L:conditional:innovation, F06 | regex branches 1/1 caught; examples 1/1 caught; words: covered 6 |
| normalization-flag:zero-width | Bypass-trick characters: zero-width chars inside words | regex | pattern | lexicon.json (weak) | regex branches 1/1 caught, 1 by hand test; words: lexicon:weak 5 |
| normalization-flag:homoglyph | Bypass-trick characters: Cyrillic/Greek homoglyphs in Latin words | regex | pattern | lexicon.json (weak) | regex branches 1/1 caught, 1 by hand test; words: lexicon:weak 15 |
| normalization-flag:roleplay | Roleplay *action* markers | regex | pattern | lexicon.json (conditional, weak) | regex branches 1/1 caught, 1 by hand test; words: lexicon:conditional 1, lexicon:weak 28 |
| metric:uniformity-sentence | Sentence-length uniformity | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| metric:uniformity-paragraph | Paragraph-length uniformity | judgment | rule | JR039 | scripts: measure.py para_len_cv |
| metric:low-ttr | Low vocabulary diversity (moving-average TTR) | judgment | rule | JR104 | scripts: measure.py mattr200 |
| metric:punct-distribution | Uniform punctuation density across paragraphs | judgment | rule | JR128 | scripts: measure.py punct_para_cv |
| metric:fnword-trigram-entropy | Low function-word trigram entropy (grammar repetition) | judgment | rule | JR030 | scripts: measure.py fnword_tri_entropy (shown only) |
| metric:cross-para-burstiness | Cross-paragraph rhythm uniformity | judgment | rule | JR024 | scripts: measure.py burst_cv_sd |
| metric:bullet-np-list | Bullet lists of bare noun phrases | judgment | rule | JR117 | scripts: measure.py np_bullet_run |
| metric:smart-punct-signature | Smart-punctuation co-occurrence signature | judgment | rule | JR127 | scripts: pattern P02 |
| metric:hard-wrap-artifact | Hard-wrapped prose run (destination-gated) | judgment | rule | JR119 | scripts: pattern F11 |
| skill:aphorism-formulas | Aphorism formulas | judgment | rule | JR066 | reading only |
| skill:mannered-prose | Mannered prose (figure instead of a plain statement) | judgment | rule | JR105 | reading only |
| skill:transformation-crutch | Transformation crutch (unexplained relabeling) | judgment | rule | JR062 | reading only |
| skill:subjectless-fragments | Subjectless fragments and agentless passives | judgment | rule | JR016 | reading only |
| skill:false-agency | False agency (obscured decision-maker) | judgment | rule | JR083 | scripts: pattern V04 (surface forms) |
| skill:synonym-cycling | Synonym cycling | judgment | rule | JR107 | reading only |
| skill:notability-name-dropping | Notability name-dropping and historical analogy stacking | judgment | rule | JR076 | scripts: pattern A03 (surface forms) |
| skill:vague-third-party-validation | Vague third-party validation | judgment | rule | JR077 | reading only |
| skill:false-ranges | False ranges | judgment | rule | JR049 | reading only |
| skill:inline-header-lists | Inline-header lists (label repeats itself) | judgment | rule | JR122 | scripts: patterns F02, F10 |
| skill:list-label-periods | List-label periods | judgment | rule | JR126 | reading only |
| skill:hyphenated-modifier-stacking | Hyphenated modifier stacking | judgment | rule | JR102 | reading only |
| skill:speculative-gap-filling | Speculative gap-filling | judgment | rule | JR059 | reading only |
| skill:infomercial-hooks | Infomercial engagement hooks and fake-candid openers | judgment | rule | JR029 | scripts: pattern S16 |
| skill:numbered-list-inflation | Numbered list inflation | judgment | rule | JR012 | reading only |
| skill:narrated-candor | Narrated candor | judgment | rule | JR084 | reading only |
| skill:acknowledgment-loops | Acknowledgment loops (restating the prompt) | judgment | rule | JR129 | scripts: pattern C09 |
| skill:self-labeling-significance | Self-labeling significance | judgment | rule | JR072 | reading only |
| skill:wall-of-text-replies | Wall-of-text replies (missing line breaks) | judgment | rule | JR124 | reading only |
| skill:recap-flattery-opener | Recap-flattery opener | judgment | rule | JR133 | reading only |
| skill:excessive-structure | Excessive structure (headers and list items) | judgment | rule | JR120 | reading only |
| skill:formulaic-section-headers | Formulaic section headers | wordlist | pattern | F08, L:weak:key | regex branches 1/1 caught; examples 2/2 caught; words: in construction 5 |
| skill:fragmented-headers | Fragmented headers (warm-up line restating the heading) | judgment | rule | JR005 | reading only |
| skill:diff-anchored-writing | Diff-anchored writing | judgment | rule | JR048 | reading only |
| skill:stacked-rhetorical-questions | Stacked rhetorical questions | judgment | rule | JR037 | scripts: pattern S17 |
| skill:same-opener-runs | Same-opener sentence runs | judgment | rule | JR033 | scripts: pattern R04 and measure.py starter_pct |
| skill:stranded-auxiliary-contrast | Stranded auxiliary contrast | judgment | rule | JR038 | scripts: patterns S01, S02 (surface forms) |
| skill:colon-into-triple | Colon into a triple | judgment | rule | JR001 | scripts: pattern R03 and measure.py triad_1000 |
| skill:staccato-drama | Manufactured punchlines and staccato drama | judgment | rule | JR036 | scripts: pattern R02 |
| skill:repeated-empty-concessions | Repeated empty concessions | judgment | rule | JR032 | reading only |
| skill:repeated-setup-reversal | Repeated setup/reversal punchlines | judgment | rule | JR034 | reading only |
| skill:paragraph-reshuffle-immunity | Paragraph-reshuffle immunity (structure test) | judgment | rule | JR015 | reading only |
| skill:treadmill-effect | Treadmill effect / low information density | judgment | rule | JR063 | reading only |
| skill:missing-bridge-sentences | Missing bridge sentences | judgment | rule | JR009 | reading only |
| skill:rule-of-three | Compulsive rule of three | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| skill:excessive-bullet-lists | Excessive bullet lists (non-list content) | judgment | rule | JR118 | reading only |
| skill:emoji-in-headers | Emoji in headers | regex | pattern | F04, F07, L:conditional:what | regex branches 1/1 caught, 1 by hand test; examples 1/1 caught |
| skill:immaculate-typography | Immaculate typography in casual registers | judgment | rule | JR121 | reading only |
| skill:hollow-actually-real | Context-dependent hollow intensifiers ("actually", "real") | judgment | rule | JR114 | reading only |
| skill:vague-endorsement-worth | Vague endorsement ("worth [verb]ing") | wordlist | pattern | X04, L:conditional:look | regex branches 1/1 caught; examples 3/3 caught; words: covered 4, lexicon:weak 2 |
| skill:negation-judgment-forms | Negation forms left to judgment (split-sentence, countdown, tailing negation, ba | judgment | rule | JR011 | scripts: patterns S01, S02 (surface forms) |
| skill:reader-steering-frames | Reader-steering frames ("Here's what's interesting") | wordlist | pattern | L:conditional:what, X03, S13 | regex branches 2/2 caught; examples 3/3 caught; words: covered 4, lexicon:weak 1 |
| skill:persuasive-authority-tropes | Persuasive-authority tropes | wordlist | pattern | S34, L:weak:real, L:weak:the real [x] is, L:conditional:make no mistake | regex branches 4/4 caught; examples 3/3 caught; words: covered 1, lexicon:conditional 3, lexicon:weak 1 |
| skill:consequence-free-explanation | Consequence-free "This matters because" | judgment | rule | JR113 | scripts: pattern I07 |
| skill:source-availability-hedges | Source-availability hedges (cutoff disclaimer, uncovered by the detector) | wordlist | pattern | C03, L:weak:specific details are limited | regex branches 3/3 caught; examples 3/3 caught; words: covered 2, lexicon:weak 1 |
| skill:novelty-coined-claims | Novelty claims ("coined the phrase", "introduced a term") | judgment | rule | JR068 | reading only |
| skill:invented-labels | Invented labels and undefined compound labels | judgment | rule | JR103 | reading only |
| skill:launch-intro-judgment | Launch-copy intros left to judgment ("Enter X.", "Say hello to X") | judgment | rule | JR008 | scripts: pattern S20 |
| skill:fake-casual-judgment | Fake-casual register devices left to judgment | judgment | rule | JR082 | reading only |
| skill:lingering-attention-bare | Bare "I keep coming back to X" | judgment | rule | JR079 | reading only |
| skill:crowd-teaser | Crowd teaser form (invented lagging crowd without "while") | judgment | rule | JR067 | scripts: pattern S31 |
| skill:cold-outreach-flattery | Cold-outreach flattery asks | judgment | rule | JR130 | reading only |
| skill:moral-adjective-category-errors | Moral-adjective category errors | judgment | rule | JR106 | reading only |
| skill:ontological-slop-universal-quantifiers | Ontological slop on assumptions and gratuitous universal quantifiers | judgment | rule | JR054 | reading only |
| skill:invented-contrast-pair | Invented contrast-pair mirroring | judgment | rule | JR006 | reading only |
| skill:performed-insight-judgment | Performed-insight forms left to judgment | judgment | rule | JR069 | reading only |
| skill:batteries-included | "batteries included" (dev-blog slogan, judgment) | judgment | rule | JR065 | scripts: pattern I12 |
| skill:reasoning-step-monologue | Numbered reasoning steps as internal monologue ("Step 1:") | judgment | rule | JR132 | reading only |
| skill:superficial-ing-strings | Superficial -ing analysis strings and meaning-telling glosses | judgment | rule | JR061 | reading only |
| skill:promotional-language | Promotional language (beyond the Tier 1 words) | judgment | rule | JR070 | reading only |
| skill:tradeoff-free-judgment | Tradeoff-free promises with "without losing / without requiring" | judgment | rule | JR073 | scripts: pattern I05 |
| skill:formulaic-challenges | Formulaic challenges (beyond "despite challenges ... thrive") | judgment | rule | JR115 | reading only |
| skill:copula-avoidance-uncovered | Copula avoidance verbs without a detector pattern | wordlist | pattern | L:weak:presents, L:weak:represents | regex branches 2/2 caught; examples 2/2 caught; words: covered 2, lexicon:weak 3 |
| skill:hit-differently | "hit differently / hits different" | regex | pattern | V06 | regex branches 1/1 caught; examples 1/1 caught; words: covered 2 |
| skill:keen-intensifier | "keen" (as intensifier) | wordlist | pattern | L:conditional:keen | examples 1/1 caught; words: lexicon:conditional 1 |
| skill:domain-term-collision | Audience-fit domain-term collision ("proof" in cryptography writing) | judgment | rule | JR100 | reading only |

## HD

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| rule1/banned-vocabulary | Banned vocabulary | wordlist | pattern | I01, L:weak:intricate tapestry, L:change:pivotal, L:change:tapestry | regex branches 1/1 caught; examples 1/1 caught; words: covered 2, lexicon:change 15, lexicon:conditional 22, lexicon:weak 1 |
| rule1/editorializing-openers | Editorializing openers | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 1/1 caught; words: lexicon:conditional 3, lexicon:weak 2 |
| rule1/canned-phrases | Canned phrases | wordlist | pattern | L:change:testament, I01, L:conditional:innovation, L:weak:in today's | regex branches 1/1 caught; examples 1/1 caught; words: covered 6, lexicon:conditional 1 |
| rule2/fake-significance | Fake significance / legacy / broader-trend padding | wordlist | pattern | L:change:testament, I01, L:conditional:commitment to, L:conditional:enduring | regex branches 4/4 caught; examples 1/1 caught; words: covered 11, lexicon:weak 3 |
| rule3/present-participle-padding | Present-participle padding | regex | pattern | I01, L:conditional:contributing to, I02, L:conditional:dynamic | regex branches 1/1 caught; examples 2/2 caught; words: lexicon:conditional 4, lexicon:weak 1 |
| rule4/negative-parallelism | Negative parallelism | regex | pattern | S04, S01, L:weak:just, S03 | regex branches 6/6 caught; examples 2/2 caught; words: covered 6 |
| rule5/rule-of-three | Rule-of-three filler | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| rule6/em-dashes | Em dashes | regex | pattern | L:weak:use, P01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| rule6/curly-quotes | Curly/smart quotes | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 4 |
| rule6/excessive-bold | Excessive boldface for mechanical emphasis | regex | pattern | F01 | regex branches 1/1 caught |
| rule6/title-case-headings | Title Case In Headings | regex | pattern | F03 | regex branches 1/1 caught; examples 1/1 caught |
| rule6/emoji-formatting | Emoji used as bullets or formatting | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| rule6/inline-header-lists | Inline-header vertical lists | regex | pattern | F07, L:weak:use, F01, F12 | regex branches 1/1 caught; examples 1/1 caught |
| tells/6-skipped-heading-levels | Skipped heading levels | judgment | rule | JR123 | reading only |
| tells/6-horizontal-rules-before-headings | Horizontal rules before headings | regex | pattern | F05 | regex branches 1/1 caught |
| rule7/promotional-tone | Promotional / puffery / press-release tone | wordlist | pattern | L:change:seamless, L:weak:deliver, W10, L:conditional:how | regex branches 5/5 caught; examples 2/2 caught; words: covered 5, lexicon:conditional 4, lexicon:weak 3 |
| tells/1-promotional-buzzwords | Promotional buzzwords | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 1/1 caught; words: covered 4, lexicon:change 2, lexicon:conditional 4, lexicon:weak 1 |
| rule8/copula-avoidance | Avoidance of plain copulas | wordlist | pattern | I01, W01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, lexicon:conditional 1, lexicon:weak 6 |
| rule9/weasel-attribution | Weasel attribution | wordlist | pattern | L:weak:use, A01 | regex branches 2/2 caught; examples 1/1 caught; words: covered 8, lexicon:weak 1 |
| tells/5-exaggerated-source-quantity | Exaggerated source quantity | judgment | rule | JR075 | reading only |
| rule9/media-coverage-lists | Notability padding: lists of media the subject appeared in | judgment | rule | JR076 | scripts: pattern A03 (surface forms) |
| rule9/active-social-media-presence | "Active social media presence" | regex | pattern | L:weak:maintains [a], A03, L:weak:maintains, A01 | regex branches 1/1 caught; examples 2/2 caught; words: covered 1 |
| rule10/hollow-conclusions | Hollow conclusions | regex | pattern | L:weak:offers [a], S22, L:conditional:offer | regex branches 1/1 caught; examples 1/1 caught; words: covered 2, lexicon:conditional 1, lexicon:weak 1 |
| rule10/challenges-formula | "Challenges" formula and formula sections | regex | pattern | S21 | regex branches 2/2 caught; examples 1/1 caught; words: covered 4 |
| rule10/future-speculation | Future/potential speculation | judgment | rule | JR050 | reading only |
| rule11/uniform-rhythm | Uniform sentence rhythm | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| rule11/elegant-variation | Elegant variation (synonym cycling) | judgment | rule | JR107 | reading only |
| rule12/copy-paste-artifacts | Markup / technical artifacts (copy-paste leftovers) | wordlist | pattern | lexicon.json () | regex branches 3/3 caught; words: covered 8, in construction 2 |
| tells/7-citation-defects | Citation defects (search-query links, invalid DOI/ISBN, no page numbers, unused  | judgment | rule | JR074 | reading only |
| tells/1-ai-vocab-2023-mid-2024 | AI vocabulary (2023–mid-2024) | wordlist | pattern | lexicon.json (change, conditional) | regex branches 1/1 caught; words: lexicon:change 6, lexicon:conditional 5 |
| tells/1-ai-vocab-mid-2024-mid-2025 | AI vocabulary (mid-2024–mid-2025) | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 1/1 caught; words: covered 1, lexicon:change 1, lexicon:conditional 2, lexicon:weak 2 |
| tells/1-ai-vocab-grok-leaning | AI vocabulary (Grok-leaning) | wordlist | pattern | lexicon.json (change, weak) | regex branches 2/2 caught; words: covered 1, lexicon:change 1, lexicon:weak 3 |
| tells/3-superficial-depth | Superficial depth | judgment | rule | JR061 | reading only |
| tells/4-cultural-heritage-overemphasis | Cultural-heritage over-emphasis | wordlist | pattern | lexicon.json (weak) | regex branches 3/3 caught; words: covered 1, lexicon:weak 2 |
| tells/9-historical-fading-tells | Historical / fading tells | wordlist | pattern | C08 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1, in construction 4 |
| voice/restating-topic | Restating the topic at the start of every section | judgment | rule | JR005 | reading only |
| voice/fake-casualness | Hype or fake slang added to sound human | judgment | rule | JR082 | reading only |
| rewrite/padding-to-length | Padding to hit a length | judgment | rule | JR116 | scripts: guard.py --min-words / --max-words |

## HP

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| phrases/throat-clearing-openers | Throat-Clearing Openers | wordlist | pattern | S13, L:weak:build, F12, L:weak:turns | regex branches 9/9 caught; examples 2/2 caught; words: covered 11, lexicon:conditional 1, lexicon:weak 3 |
| phrases/emphasis-crutches | Emphasis Crutches | wordlist | pattern | I06, L:weak:complex, I07, L:weak:matters | regex branches 6/6 caught; examples 2/2 caught; words: covered 5, lexicon:conditional 1 |
| phrases/business-jargon | Business Jargon | wordlist | pattern | L:conditional:lean into, L:weak:clarity, L:weak:in today's, L:conditional:navigate | regex branches 11/11 caught; examples 1/1 caught; words: lexicon:change 1, lexicon:conditional 9, lexicon:weak 1 |
| phrases/adverbs | Adverbs | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 1/1 caught; words: covered 9, lexicon:conditional 2, lexicon:weak 4 |
| phrases/filler-phrases | Filler phrases ("Also cut these filler phrases") | wordlist | pattern | L:conditional:lean into, L:weak:clarity, L:weak:in today's, L:conditional:navigate | regex branches 7/7 caught; examples 1/1 caught; words: covered 4, lexicon:conditional 2, lexicon:weak 1 |
| phrases/meta-commentary | Meta-Commentary | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 10/10 caught; words: covered 7, lexicon:conditional 1, lexicon:weak 4 |
| phrases/performative-emphasis | Performative Emphasis | wordlist | pattern | lexicon.json (conditional) | regex branches 2/2 caught; words: covered 1, lexicon:conditional 2 |
| phrases/telling-instead-of-showing | Telling Instead of Showing | wordlist | pattern | lexicon.json () | regex branches 3/3 caught; words: covered 4 |
| phrases/vague-declaratives | Vague Declaratives | wordlist | pattern | I10, L:weak:significant, L:weak:implications | regex branches 5/5 caught; examples 2/2 caught; words: covered 5 |
| structures/binary-contrasts | Binary Contrasts | regex | pattern | S04, L:weak:complex, S05, S46 | regex branches 10/10 caught; examples 3/3 caught; words: covered 14 |
| structures/negative-listing | Negative Listing | regex | pattern | S08, S04, S01, S36 | regex branches 2/2 caught; examples 2/2 caught; words: covered 2 |
| structures/dramatic-fragmentation | Dramatic Fragmentation | regex | pattern | R02, R01 | regex branches 3/3 caught; examples 1/1 caught; words: covered 2, lexicon:conditional 1 |
| structures/rhetorical-setups | Rhetorical Setups | regex | pattern | S16, L:conditional:what, L:conditional:optimize, S13 | regex branches 4/4 caught; examples 2/2 caught; words: covered 4 |
| structures/formulaic-by-the-time | Formulaic Constructions: "By the time X, I was Y." | regex | pattern | S37, L:weak:land | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| structures/formulaic-x-that-isnt-y | Formulaic Constructions: "X that isn't Y" | regex | pattern | S38, S43 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| structures/false-agency | False Agency | judgment | rule | JR083 | scripts: pattern V04 (surface forms) |
| structures/narrator-from-a-distance | Narrator-from-a-Distance | judgment | rule | JR085 | reading only |
| structures/passive-voice | Passive Voice | judgment | rule | JR016 | reading only |
| structures/wh-sentence-starters | Sentence Starters to Avoid: Wh- words | regex | pattern | S44, L:conditional:what, S29 | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 7 |
| structures/so-paragraph-starter | Paragraphs starting with "So" | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 1 |
| structures/look-sentence-starter | Sentences starting with "Look," | regex | pattern | lexicon.json (conditional) | regex branches 1/1 caught; words: lexicon:conditional 1 |
| structures/three-item-lists | Three-item lists | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| structures/questions-answered-immediately | Questions answered immediately | judgment | rule | JR031 | scripts: pattern S15 |
| structures/punchy-paragraph-endings | Every paragraph ends punchily | judgment | rule | JR026 | reading only |
| structures/em-dashes | Em-dashes | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 1 |
| structures/staccato-fragmentation | Staccato fragmentation | judgment | rule | JR036 | scripts: pattern R02 |
| structures/hedging-as-reassurance | "Not always. Not perfectly." (hedging disguised as reassurance) | regex | pattern | S08, W06 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| skill/sentence-length-uniformity | Matching sentence lengths (metronomic rhythm) | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| structures/lazy-extremes | Lazy extremes | wordlist | pattern | lexicon.json (weak) | regex branches 1/1 caught; words: covered 5, lexicon:weak 1 |
| skill/rule-8-cut-quotables | Cut quotables | judgment | rule | JR014 | scripts: patterns S24, I06 (surface forms) |
| skill/rule-7-trust-readers | Trust readers (softening, justification, hand-holding) | judgment | rule | JR112 | reading only |

## JP

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| pass1/repeated-callouts | Repeated callout patterns | regex | pattern | S44, S27, L:conditional:what, L:weak:what this means for you | regex branches 1/1 caught; examples 3/3 caught; words: covered 3 |
| pass1/formulaic-section | The Formulaic Section (every section ends with a neat takeaway) | judgment | rule | JR026 | reading only |
| pass1/uniform-section-and-list-sizes | Identical paragraph counts per section / every list the same length | judgment | rule | JR040 | scripts: measure.py sent_len_cv (strong) |
| pass1/challenges-future-outlook-formula | "Despite... faces challenges" loops and "Future Outlook" endings | regex | pattern | S21 | regex branches 3/3 caught; examples 1/1 caught; words: covered 3 |
| ai-tells/parallel-list | The Parallel List | judgment | rule | JR021 | reading only |
| ai-tells/tricolon-close | The Tricolon Close | judgment | rule | JR022 | scripts: pattern R03 and measure.py triad_1000 |
| ai-tells/balanced-conclusion | The Balanced Conclusion | judgment | rule | JR096 | reading only |
| pass2/significance-inflation | Significance inflation | wordlist | pattern | I01, L:change:pivotal, L:weak:the evolution of, L:weak:evolution | regex branches 13/13 caught, 1 by hand test; examples 1/1 caught; words: covered 16 |
| pass2/promotional-language | Promotional language | wordlist | pattern | L:change:groundbreaking, P01, X05, L:conditional:nestled | regex branches 15/15 caught; examples 1/1 caught; words: covered 5, lexicon:change 2, lexicon:conditional 8, lexicon:weak 1 |
| pass3/tier1-vocabulary | AI vocabulary, Tier 1 (immediate red flags) | wordlist | pattern | L:conditional:landscape, L:weak:evolve, L:weak:rapidly-evolving, L:weak:in today's | regex branches 22/22 caught, 1 by hand test; examples 2/2 caught; words: covered 3, lexicon:change 10, lexicon:conditional 9, lexicon:weak 2 |
| pass3/tier2-vocabulary | AI vocabulary, Tier 2 (suspicious in clusters) | wordlist | pattern | L:weak:deliver, L:weak:intuitive, L:weak:powerful, L:change:seamless | regex branches 25/25 caught; examples 1/1 caught; words: covered 1, lexicon:change 5, lexicon:conditional 16, lexicon:weak 3 |
| pass4/copula-avoidance | Copula avoidance | wordlist | pattern | I01, L:weak:features, L:weak:features [a], W01 | regex branches 6/6 caught; examples 1/1 caught; words: covered 3, lexicon:conditional 1, lexicon:weak 4 |
| pass4/superficial-ing-analyses | Superficial -ing analyses | wordlist | pattern | L:weak:highlight, I02, L:conditional:interplay, L:weak:automation | regex branches 1/1 caught; examples 3/3 caught; words: lexicon:change 2, lexicon:conditional 5, lexicon:weak 2 |
| pass4/negative-parallelisms | Negative parallelisms | regex | pattern | L:conditional:unlock, S04, S01, L:weak:just | regex branches 4/4 caught; examples 1/1 caught; words: covered 3 |
| pass4/rule-of-three | Rule of three overuse | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| pass4/synonym-cycling | Synonym cycling (elegant variation) | judgment | rule | JR107 | reading only |
| pass4/false-ranges | False ranges | judgment | rule | JR049 | reading only |
| pass5/metronomic-rhythm | Metronomic sentence rhythm | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| pass5/monotonous-sentence-openings | Every sentence starting with a noun or "The" | judgment | rule | JR033 | scripts: pattern R04 and measure.py starter_pct |
| pass5/em-dash-overuse | Em dash overuse | regex | pattern | L:weak:design, P01, L:weak:handle | regex branches 2/2 caught, 1 by hand test; examples 1/1 caught; words: covered 2 |
| pass5/boldface-overuse | Boldface overuse | regex | pattern | F01 | regex branches 1/1 caught |
| pass5/inline-header-lists | Inline-header lists | regex | pattern | L:weak:improve, F07, F02, F01 | regex branches 1/1 caught; examples 1/1 caught |
| pass5/title-case-headings | Title case in headings | regex | pattern | F03 | regex branches 1/1 caught |
| pass5/emojis | Emojis decorating headings or bullet points | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| pass5/curly-quotes | Curly quotation marks | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 2 |
| pass6/hedging | Hedging | wordlist | pattern | H01, L:weak:potential, W05, W04 | regex branches 10/10 caught; examples 2/2 caught; words: covered 5, lexicon:weak 7 |
| ai-tells/its-worth-family | "It's worth..." family | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 4/4 caught; words: covered 2, lexicon:conditional 1, lexicon:weak 1 |
| ai-tells/in-todays-family | "In today's..." family | wordlist | pattern | lexicon.json () | regex branches 2/2 caught; words: covered 4 |
| ai-tells/at-its-core-family | "At its core..." family | wordlist | pattern | lexicon.json (conditional) | regex branches 3/3 caught; words: covered 1, lexicon:conditional 2 |
| pass6/filler-phrases | Filler phrases (wordy constructions) | wordlist | pattern | X01, W02, L:weak:note that, L:weak:important | regex branches 6/6 caught; examples 3/3 caught; words: covered 6 |
| pass6/vague-attributions | Vague attributions | wordlist | pattern | I01, A01, L:conditional:crucial, L:conditional:ecosystem | regex branches 3/3 caught; examples 1/1 caught; words: covered 3 |
| pass6/chatbot-artifacts | Chatbot artifacts | wordlist | pattern | C08, C12, C02, C01 | regex branches 5/5 caught; examples 2/2 caught; words: covered 6 |
| pass6/knowledge-cutoff-disclaimers | Knowledge-cutoff disclaimers | wordlist | pattern | C03, L:weak:specific details are limited | regex branches 2/2 caught; examples 1/1 caught; words: covered 3 |
| pass6/sycophantic-tone | Sycophantic tone | regex | pattern | L:weak:complex, W04, C12, C02 | regex branches 2/2 caught; examples 1/1 caught |
| pass6/generic-positive-conclusions | Generic positive conclusions / AI closers | wordlist | pattern | L:weak:excellence, L:conditional:look, I01, L:conditional:journey | regex branches 5/5 caught; examples 1/1 caught; words: covered 3, lexicon:conditional 1, lexicon:weak 2 |
| pass7/connective-tissue | AI's favorite transitions (connective tissue) | wordlist | pattern | L:conditional:additionally, R04 | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, lexicon:conditional 4, lexicon:weak 3 |
| pass8/soulless-writing | Soulless writing / no personality | judgment | rule | JR093 | reading only |
| ai-tells/too-balanced | Too Balanced | judgment | rule | JR096 | reading only |
| ai-tells/too-positive | Too Positive | judgment | rule | JR097 | reading only |
| ai-tells/too-smooth | Too Smooth | judgment | rule | JR098 | reading only |
| skill/read-it-out-loud-test | The "Read It Out Loud" Test | judgment | rule | JR095 | reading only |

## KH

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| phrases/throat-clearing-openers | Throat-Clearing Openers | wordlist | pattern | S13, L:weak:build, F12, L:weak:turns | regex branches 10/10 caught; examples 2/2 caught; words: covered 13, lexicon:conditional 1, lexicon:weak 3 |
| clinerules/conversational-openers | Conversational throat-clearing openers (.clinerules) | wordlist | pattern | W05, W04, C12, C01 | regex branches 3/3 caught; examples 1/1 caught; words: covered 2, lexicon:weak 1 |
| phrases/emphasis-crutches | Emphasis Crutches | wordlist | pattern | I06, L:weak:complex, I07, L:weak:matters | regex branches 6/6 caught; examples 2/2 caught; words: covered 5, lexicon:conditional 1 |
| phrases/metaphorical-and-analogical-openers | Metaphorical and Analogical Openers | wordlist | pattern | L:weak:think of, S33 | regex branches 13/13 caught; examples 1/1 caught; words: covered 14 |
| phrases/business-jargon | Business Jargon | wordlist | pattern | L:conditional:lean into, L:weak:clarity, L:weak:in today's, L:conditional:navigate | regex branches 11/11 caught; examples 1/1 caught; words: lexicon:change 1, lexicon:conditional 9, lexicon:weak 1 |
| phrases/adverbs | Adverbs | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 1/1 caught; words: covered 9, lexicon:conditional 2, lexicon:weak 4 |
| phrases/filler-phrases | Filler phrases ("Also cut these filler phrases") | wordlist | pattern | L:conditional:lean into, L:weak:clarity, L:weak:in today's, L:conditional:navigate | regex branches 7/7 caught; examples 1/1 caught; words: covered 4, lexicon:conditional 2, lexicon:weak 1 |
| phrases/meta-commentary | Meta-Commentary | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 10/10 caught; words: covered 7, lexicon:conditional 1, lexicon:weak 4 |
| phrases/performative-emphasis | Performative Emphasis | wordlist | pattern | lexicon.json (conditional) | regex branches 2/2 caught; words: covered 1, lexicon:conditional 2 |
| phrases/telling-instead-of-showing | Telling Instead of Showing | wordlist | pattern | lexicon.json () | regex branches 3/3 caught; words: covered 4 |
| phrases/vague-declaratives | Vague Declaratives | wordlist | pattern | I10, L:weak:significant, L:weak:implications | regex branches 5/5 caught; examples 2/2 caught; words: covered 5 |
| phrases/inflated-claims | Inflated Claims | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 28/28 caught; words: covered 5, lexicon:change 1, lexicon:conditional 6, lexicon:weak 16 |
| skill/prose-4-demand-concrete-facts | Demand concrete facts | judgment | rule | JR055 | scripts: diagnose.py layer 4 content questions |
| structures/binary-contrasts | Binary Contrasts | regex | pattern | S04, L:weak:complex, S05, S46 | regex branches 11/11 caught; examples 3/3 caught; words: covered 16 |
| structures/negative-listing | Negative Listing | regex | pattern | S08, S04, S01, S36 | regex branches 2/2 caught; examples 2/2 caught; words: covered 2, in construction 1 |
| structures/dramatic-fragmentation | Dramatic Fragmentation | regex | pattern | R02, R01 | regex branches 3/3 caught; examples 1/1 caught; words: covered 2, lexicon:conditional 1 |
| structures/rhetorical-setups | Rhetorical Setups | regex | pattern | S16, L:conditional:what, L:conditional:optimize, S13 | regex branches 4/4 caught; examples 2/2 caught; words: covered 4 |
| structures/formulaic-by-the-time | Formulaic Constructions: "By the time X, I was Y." | regex | pattern | S37, L:weak:land | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| structures/formulaic-x-that-isnt-y | Formulaic Constructions: "X that isn't Y" | regex | pattern | S38, S43 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| structures/metaphors-and-direct-analogies | Metaphors and Direct Analogies (zero-metaphor rule) | judgment | rule | JR105 | reading only |
| structures/false-agency | False Agency | judgment | rule | JR083 | scripts: pattern V04 (surface forms) |
| structures/narrator-from-a-distance | Narrator-from-a-Distance | judgment | rule | JR085 | reading only |
| structures/passive-voice | Passive Voice (strict active-voice mandate) | judgment | rule | JR016 | reading only |
| structures/wh-sentence-starters | Sentence Starters to Avoid: Wh- words | regex | pattern | S44, L:conditional:what, S29 | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:conditional 7 |
| structures/so-paragraph-starter | Paragraphs starting with "So" | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 1 |
| structures/look-sentence-starter | Sentences starting with "Look," | regex | pattern | lexicon.json (conditional) | regex branches 1/1 caught; words: lexicon:conditional 1 |
| structures/three-item-lists | Three-item lists | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| structures/questions-answered-immediately | Questions answered immediately | judgment | rule | JR031 | scripts: pattern S15 |
| structures/punchy-paragraph-endings | Every paragraph ends punchily | judgment | rule | JR026 | reading only |
| structures/connecting-dashes | Dashes joining clauses (em-dash, en-dash, hyphen-as-dash) | regex | pattern | lexicon.json () | regex branches 3/3 caught, 1 by hand test; words: covered 2, in construction 1 |
| structures/staccato-fragmentation | Staccato fragmentation | judgment | rule | JR036 | scripts: pattern R02 |
| structures/hedging-as-reassurance | "Not always. Not perfectly." (hedging disguised as reassurance) | regex | pattern | S08, W06 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| skill/prose-5-sentence-length-uniformity | Uniform consecutive sentence lengths | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| structures/lazy-extremes | Lazy extremes | wordlist | pattern | lexicon.json (weak) | regex branches 1/1 caught; words: covered 5, lexicon:weak 1 |
| skill/prose-6-decorative-horizontal-rules | Decorative horizontal rules | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 1 |
| slop-words/tier1/hype-verbs | Tier 1: Hype Verbs | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 40/40 caught; words: lexicon:change 6, lexicon:conditional 20, lexicon:weak 14 |
| slop-words/tier1/grand-metaphors-and-abstract-nouns | Tier 1: Grand Metaphors and Abstract Nouns | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 33/33 caught; words: lexicon:change 3, lexicon:conditional 6, lexicon:weak 24 |
| slop-words/tier1/inflated-adjectives | Tier 1: Inflated Adjectives | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 27/27 caught; words: covered 7, lexicon:change 5, lexicon:conditional 7, lexicon:weak 8 |
| slop-words/tier1/template-intros-and-outros | Tier 1: Template Intros and Outros | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 50/50 caught; words: covered 21, lexicon:conditional 2, lexicon:weak 27 |
| slop-words/tier1/marketing-and-business-cliches | Tier 1: Marketing and Business Clichés | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 54/54 caught; words: covered 7, lexicon:change 1, lexicon:conditional 2, lexicon:weak 44 |
| slop-words/tier1/ai-and-saas-buzzwords | Tier 1: AI and SaaS Buzzwords | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 35/35 caught; words: covered 2, lexicon:change 1, lexicon:conditional 1, lexicon:weak 31 |
| slop-words/tier1/collocations | Tier 1: Collocations | wordlist | pattern | lexicon.json (weak) | regex branches 47/47 caught; words: covered 4, lexicon:weak 43 |
| slop-words/tier1/poetic-metaphors-and-image-filler | Tier 1: Poetic Metaphors and Image Filler | wordlist | pattern | lexicon.json (change, weak) | regex branches 45/45 caught; words: covered 2, lexicon:change 1, lexicon:weak 42 |
| slop-words/tier1/urgency-and-importance-padding | Tier 1: Urgency and Importance Padding | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 28/28 caught; words: covered 3, lexicon:change 3, lexicon:conditional 3, lexicon:weak 19 |
| slop-words/tier1/formulaic-headline-phrases | Tier 1: Formulaic Headline Phrases | wordlist | pattern | lexicon.json (weak) | regex branches 33/33 caught; words: lexicon:weak 33 |
| slop-words/tier1/setup-sentences | Tier 1: Setup Sentences | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 26/26 caught; words: covered 8, lexicon:conditional 1, lexicon:weak 17 |
| slop-words/tier1/generic-audience-phrases | Tier 1: Generic Audience Phrases | wordlist | pattern | lexicon.json (weak) | regex branches 25/25 caught; words: covered 1, lexicon:weak 24 |
| slop-words/tier2/verbs-that-can-be-real-work | Tier 2: Verbs That Can Be Real Work | wordlist | pattern | lexicon.json (conditional, weak) | words: lexicon:conditional 13, lexicon:weak 27 |
| slop-words/tier2/adjectives-that-need-a-number-or-scope | Tier 2: Adjectives That Need a Number or Scope | wordlist | pattern | L:weak:reduce, I15, L:conditional:scalable, L:conditional:robust | examples 2/2 caught; words: covered 1, lexicon:change 2, lexicon:conditional 20, lexicon:weak 34 |
| slop-words/tier2/transitions-and-hedges | Tier 2: Transitions and Hedges | wordlist | pattern | lexicon.json (conditional, weak) | words: covered 2, lexicon:conditional 5, lexicon:weak 33 |
| slop-words/tier2/helper-and-instruction-verbs | Tier 2: Helper and Instruction Verbs | wordlist | pattern | lexicon.json (conditional, weak) | words: covered 3, lexicon:conditional 5, lexicon:weak 38 |
| slop-words/tier2/abstract-nouns | Tier 2: Abstract Nouns | wordlist | pattern | lexicon.json (change, conditional, weak) | words: lexicon:change 1, lexicon:conditional 4, lexicon:weak 40 |
| slop-words/tier2/comparative-filler-and-vague-benefits | Tier 2: Comparative Filler and Vague Benefits | wordlist | pattern | lexicon.json (weak) | words: covered 4, lexicon:weak 44 |
| code/1-syntax-restating-comments | Syntax-restating comments (Unacceptable Code Slop) | judgment | excluded | - | about code, not prose |
| code/2-lazy-stub | The Lazy Stub | regex | excluded | - | about code, not prose |
| code/2-mock-disguised-as-real | The Mock Disguised as Real | judgment | excluded | - | about code, not prose |
| code/2-truncated-code-outputs | Truncated Code Outputs | regex | excluded | - | about code, not prose |
| code/2-fabricated-tests | Fabricated Tests (tautological assertions) | judgment | excluded | - | about code, not prose |
| code/3-premature-generalization | No Premature Generalization | judgment | excluded | - | about code, not prose |
| code/3-flat-over-nested | Flat Over Nested | judgment | excluded | - | about code, not prose |
| code/3-trivial-third-party-packages | Single-purpose third-party packages for trivial operations | judgment | excluded | - | about code, not prose |
| code/4-hardcoded-secrets | No Hardcoded Secrets | judgment | excluded | - | about code, not prose |
| code/4-bypassed-security-gates | Bypassed authentication, TLS verification, or permission checks | judgment | excluded | - | about code, not prose |
| code/4-unverified-success-claims | Claiming success without verified execution | judgment | excluded | - | about code, not prose |
| artifacts/2-form-does-not-match-job | Generic dashboard for every request (form does not match the reader's job) | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/1-unnecessary-artifact | Unnecessary artifact where a short message fits | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.2-missing-header-metadata | Missing header metadata | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.8-first-screen-not-standalone | Initial view does not function independently | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.1-decorative-visuals | Decorative visual elements (fake window controls, bars without values, non-funct | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.4-unanchored-metric-deltas | Deltas without comparative baselines | judgment | rule | JR047 | reading only |
| artifacts/3.3-artificial-headings | Artificial headings and dramatic slogans | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.5-subtitles-and-captions | Secondary subtitles beneath headings or explanatory captions under metric callou | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/4-intro-narrative-before-data | Introductory narrative paragraphs between titles and primary data | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.7-density-limits | Exceeding structural density limits | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/emoji-badges | Emoji badges | regex | excluded | - | about UI and dashboard design, not prose |
| artifacts/4-cluttered-visual-styling | Gradients, neon accents, floating badge tags | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.6-non-semantic-color | Color used for decoration rather than state | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/4-text-overflow | Text overflow and layout clipping across breakpoints | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.10-duplicate-representations | Repetitive representations of the same data | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.2-request-repeated | Request repeated in banners, boxes, and buttons | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.9-hidden-bloat | Hiding excess copy in accordions or tabs | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/4-prose-where-structure-fits | Bullet lists and paragraphs where tables, charts, or metrics fit better | judgment | excluded | - | about UI and dashboard design, not prose |
| artifacts/3.10-figures-do-not-sum | Component figures that do not sum to reported totals | judgment | rule | JR045 | reading only |

## KJ

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| tier-1 | Tier 1 vocabulary (always replace) | wordlist | pattern | L:weak:rich, L:weak:evolve, L:change:synergy, I01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 17, in construction 1, lexicon:change 16, lexicon:conditional 31, lexicon:weak 3 |
| tier-2 | Tier 2 vocabulary (flag in clusters) | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 1/1 caught; words: lexicon:change 7, lexicon:conditional 34, lexicon:weak 1 |
| tier-3 | Tier 3 vocabulary (flag by density) | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 1/1 caught; words: covered 3, lexicon:conditional 11, lexicon:weak 5 |
| template-phrases | Template / slot-fill phrases | regex | pattern | S28, X05, L:weak:whether you're a | regex branches 3/3 caught; examples 3/3 caught |
| c1 | Significance / legacy inflation | judgment | rule | JR071 | reading only |
| c2 | Notability name-dropping | judgment | rule | JR076 | scripts: pattern A03 (surface forms) |
| c3 | Superficial -ing analyses | regex | pattern | L:conditional:symbolizing, L:weak:resonates with, L:conditional:reflecting, L:conditional:resonate | regex branches 1/1 caught; examples 1/1 caught |
| c4 | Promotional / tourism-brochure prose | judgment | rule | JR070 | reading only |
| c5 | Vague attributions / weasel words | regex | pattern | A01 | regex branches 1/1 caught; examples 3/3 caught |
| c6 | Formulaic challenges sections | regex | pattern | I01, S21 | regex branches 1/1 caught; examples 1/1 caught |
| c7 | Copula avoidance | regex | pattern | I01, W01 | regex branches 2/2 caught, 1 with some forms left out: past-tense 'served as' is ordinary biography ('He served as a captain'); W01 keeps serves/serving; examples 1/1 caught; words: covered 2, lexicon:weak 2 |
| binary-contrast | Binary contrasts (the fatal family) / negative parallelism | regex | pattern | S04, S01, L:weak:just, S05 | regex branches 15/15 caught; examples 3/3 caught |
| tailing-negation | Tailing negation | regex | pattern | S09, L:weak:no guessing | regex branches 1/1 caught; examples 1/1 caught |
| c9 | Rule-of-three overuse | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| c10 | Synonym cycling (elegant variation) | judgment | rule | JR107 | reading only |
| c11 | False ranges | judgment | rule | JR049 | reading only |
| c12 | Novelty inflation | judgment | rule | JR068 | reading only |
| c13 | Emotional flatline (claiming the feeling) | judgment | rule | JR081 | reading only |
| false-agency | False agency (inanimate things doing human verbs) | regex | pattern | V04 | regex branches 6/6 caught; examples 3/3 caught |
| negative-listing | Negative listing | regex | pattern | S08 | regex branches 1/1 caught; examples 1/1 caught |
| dramatic-fragmentation | Dramatic fragmentation | regex | pattern | R02, R01 | regex branches 1/1 caught; examples 1/1 caught |
| rhetorical-setups | Rhetorical setups | regex | pattern | L:conditional:what, S16, S39, S44 | regex branches 4/4 caught; examples 3/3 caught |
| faux-insight | Faux-insight setups | regex | pattern | S12, L:conditional:what, W06, S44 | regex branches 3/3 caught; examples 3/3 caught |
| colon-reveal | Colon reveal | regex | pattern | S14, F12, L:weak:simplicity | regex branches 1/1 caught; examples 2/2 caught |
| narrator-distance | Narrator-from-a-distance | judgment | rule | JR085 | reading only |
| passive-subjectless | Passive voice / subjectless fragments | judgment | rule | JR016 | reading only |
| wh-openers | Wh- openers as a crutch | regex | pattern | S44, L:conditional:what, S29 | regex branches 1/1 caught; examples 1/1 caught |
| length-uniformity | Sentence- and paragraph-length uniformity (the metronome) | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| dense-prose | Dense prose | judgment | rule | JR025 | reading only |
| mannered-prose | Mannered prose (metaphor standing in for a statement) | judgment | rule | JR105 | reading only |
| chatbot-artifacts | Chatbot artifacts | regex | pattern | C12, C01, C08, W05 | regex branches 5/5 caught; examples 3/3 caught |
| cutoff-disclaimers | Cutoff disclaimers | regex | pattern | C03, L:weak:specific details are limited | regex branches 3/3 caught; examples 2/2 caught |
| sycophancy | Sycophancy | regex | pattern | C02, W04, C12, L:weak:real | regex branches 2/2 caught; examples 2/2 caught |
| validation-tails | Validation tails | regex | pattern | I11, L:weak:pipeline, L:weak:compound, L:weak:land | regex branches 2/2 caught; examples 3/3 caught |
| acknowledgment-loops | Acknowledgment loops | regex | pattern | C09, X06 | regex branches 2/2 caught; examples 2/2 caught |
| confidence-adverbs | Confidence-calibration adverbs | wordlist | pattern | W05, R04, L:weak:important | regex branches 1/1 caught; examples 2/2 caught; words: covered 3, lexicon:weak 2 |
| filler-phrases | Filler phrases | regex | pattern | X01, L:weak:note that, L:weak:important, X02 | regex branches 3/3 caught; examples 3/3 caught |
| excessive-hedging | Excessive hedging | regex | pattern | H01, L:weak:potential | regex branches 3/3 caught; examples 1/1 caught |
| generic-conclusions | Generic positive conclusions | regex | pattern | I01, S23, L:conditional:look, L:weak:exciting | regex branches 3/3 caught; examples 3/3 caught |
| fake-profound-kicker | Fake-profound kicker | judgment | rule | JR014 | scripts: patterns S24, I06 (surface forms) |
| reasoning-chain | Reasoning-chain artifacts | regex | pattern | C13, C07, L:weak:process | regex branches 4/4 caught; examples 3/3 caught |
| signposting | Signposting and 'let's' openers | regex | pattern | S26, L:weak:dive, C01, L:conditional:explore | regex branches 3/3 caught; examples 3/3 caught |
| em-dash | Em dashes | regex | pattern | P01 | regex branches 2/2 caught |
| bold-overuse | Boldface overuse | regex | pattern | F01 | regex branches 1/1 caught |
| inline-header-lists | Inline-header vertical lists | regex | pattern | L:weak:improve, F12, F10 | regex branches 1/1 caught; examples 1/1 caught |
| title-case-headings | Title case in headings | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| emoji-headers | Emoji in headers | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| curly-quotes | Curly quotes | regex | pattern | P02 | regex branches 1/1 caught |
| excessive-bullets | Excessive bullet lists | judgment | rule | JR118 | reading only |
| fragmented-headers | Fragmented headers | judgment | rule | JR005 | reading only |
| portability | Portability test | judgment | rule | JR055 | scripts: diagnose.py layer 4 content questions |
| sterile-prose | Sterile is also slop (voiceless, stanceless prose) | judgment | rule | JR093 | reading only |
| seam-monotony | Seam monotony / bolted-on transitions | judgment | rule | JR020 | reading only |
| anti-em-dash-displacement | Anti-em-dash displacement | judgment | rule | JR125 | scripts: pattern P01 and guard.py colon check |
| concession-reflex | Concession reflex | regex | pattern | S30, L:weak:to be fair, L:weak:that said | regex branches 1/1 caught; examples 1/1 caught |
| second-order-uniformity | Second-order uniformity (consolidation: terminal beats, entry points, sentence c | judgment | rule | JR040 | scripts: measure.py sent_len_cv (strong) |
| closed-loop-narrative-economy | Closed-loop narrative / zero-residue argument | judgment | rule | JR044 | reading only |
| rhetorical-figure-flourish | Performed literary figures (zeugma, chiasmus, withheld-name reveals) | judgment | rule | JR017 | reading only |
| quietly-becoming | 'Quietly' as stealth-hype adverb | wordlist | pattern | L:weak:quietly, W09 | regex branches 1/1 caught; examples 1/1 caught; words: covered 2, lexicon:weak 2 |
| subtext-vacuum | Subtext vacuum (making the implicit explicit) | judgment | rule | JR060 | reading only |
| machine-reference-artifacts | Machine citation residue | regex | pattern | C05, C06 | regex branches 5/5 caught; examples 2/2 caught; words: covered 3, in construction 3 |
| markdown-residue | Markdown residue on non-markdown surfaces | regex | pattern | F01, F07 | regex branches 3/3 caught |
| placeholder-residue | Placeholder residue | regex | pattern | C04 | regex branches 2/2 caught; examples 3/3 caught |
| ai-native-pitch-vocab | AI-native pitch vocabulary | wordlist | pattern | L:weak:ai-native, L:weak:layer, L:weak:intelligence layer, L:weak:operating system for x | regex branches 4/4 caught; examples 3/3 caught; words: lexicon:weak 4 |
| treadmill-paragraphs | Treadmill paragraphs | judgment | rule | JR063 | reading only |
| actorless-scene | Actorless scene (attendance asserted, not remembered) | judgment | rule | JR041 | reading only |
| canonical-detail | Canonical detail (retrieved, not observed) | judgment | rule | JR042 | reading only |
| scheduled-humility-beat | Scheduled humility beat (incl. self-verdict tag) | judgment | rule | JR019 | reading only |
| contraction-register-mismatch | Contraction rate mismatched to register | judgment | rule | JR080 | scripts: guard.py contraction checks |
| anglo-weight-words | Anglo weight words and importance flags | wordlist | pattern | I07, L:weak:matters, L:weak:compound | regex branches 10/10 caught; examples 3/3 caught; words: covered 12, lexicon:conditional 1, lexicon:weak 11 |
| register-discontinuity | Register discontinuity between sections | judgment | rule | JR090 | reading only |
| flat-syntactic-spine | Flat syntactic spine | judgment | rule | JR028 | reading only |
| named-entity-vacuum | Named-entity vacuum (numerically dense, nominally empty) | judgment | rule | JR053 | reading only |
| performed-refusal | Performed refusal | regex | pattern | L:weak:productivity, V05 | regex branches 4/4 caught; examples 1/1 caught |
| one-job-per-paragraph | One job per paragraph (reconstructible outline) | judgment | rule | JR013 | reading only |
| discourse-vocabulary-bleed | AI-discourse vocabulary bleed | wordlist | pattern | W08 | regex branches 1/1 caught; examples 2/2 caught; words: covered 9, lexicon:weak 1 |
| citation-integrity | Citation integrity (links and sources that do not resolve) | judgment | rule | JR074 | reading only |
| uniform-hedge-per-number | Uniform hedge per number | regex | pattern | H03 | regex branches 1/1 caught; examples 3/3 caught |
| monotonic-recall-order | Monotonic recall order | judgment | rule | JR010 | reading only |
| reply-shaped-registers | Self-contained arc on a reply-shaped surface | judgment | rule | JR091 | reading only |
| forced-parable | Forced parable | judgment | rule | JR003 | reading only |
| isolated-turn-paragraph | Isolated turn paragraph | judgment | rule | JR007 | reading only |
| unsolicited-validation | Unsolicited validation | regex | pattern | I11 | regex branches 3/3 caught; examples 3/3 caught |
| single-use-character | Single-use character | judgment | rule | JR057 | reading only |
| de-bulleted-list | De-bulleted list (list with the bullets filed off) | judgment | rule | JR002 | reading only |
| chimera-proper-noun | Chimera proper noun | judgment | rule | JR043 | reading only |
| weight-assignment-phrases | Weight-assignment phrases | regex | pattern | I06, I08 | regex branches 13/13 caught; examples 3/3 caught; words: covered 9, in construction 3, lexicon:weak 4 |
| sourcing-apparatus-in-copy | Sourcing apparatus in copy | judgment | rule | JR134 | reading only |
| second-person-conditional-premise | Second-person conditional premise | regex | pattern | S32, L:weak:real, W04 | regex branches 3/3 caught; examples 3/3 caught |
| stance-discharged-at-hook | Stance discharged at the hook | judgment | rule | JR094 | reading only |
| quantity-means-implication | Quantity-means-implication frame | regex | pattern | S41 | regex branches 1/1 caught; examples 2/2 caught |
| affect-vacuum | Affect vacuum | judgment | rule | JR078 | reading only |
| instrumentless-precision | Instrumentless precision | judgment | rule | JR052 | reading only |
| on-page-derivation | On-page derivation of figures | regex | pattern | S42, H03, W06 | regex branches 2/2 caught; examples 3/3 caught |
| single-axis-humanization | Single-axis humanization (consolidation) | judgment | rule | JR092 | reading only |

## MS

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| W1 | Slop vocabulary | wordlist | pattern | L:conditional:unlock, L:weak:workflow, L:conditional:robust, W04 | regex branches 1/1 caught; examples 1/1 caught; words: covered 7, lexicon:change 37, lexicon:conditional 64, lexicon:weak 13 |
| W2 | Slop phrases | wordlist | pattern | L:conditional:at its core, L:weak:in today's [x], S18, L:weak:fast-paced | regex branches 1/1 caught; examples 3/3 caught; words: covered 35, lexicon:change 3, lexicon:conditional 15, lexicon:weak 45 |
| W3 | Canned sentence opener | wordlist | pattern | R04, L:conditional:moreover, L:conditional:ultimate, L:weak:in essence | regex branches 1/1 caught, 1 by hand test; examples 3/3 caught; words: covered 11, lexicon:conditional 7, lexicon:weak 13 |
| W4 | Assistant voice | wordlist | pattern | C08, C02, C12 | regex branches 1/1 caught; examples 3/3 caught; words: covered 31 |
| W5 | Filler intensifier | wordlist | pattern | lexicon.json (change, weak) | regex branches 2/2 caught; words: covered 20, lexicon:change 1, lexicon:weak 6 |
| W6 | Weasel attribution | wordlist | pattern | L:weak:significant, A01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 20 |
| W7 | Lazy extreme | wordlist | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 7 |
| S1 | Negative parallelism | regex | pattern | S04, S01, L:weak:trust, L:conditional:which | regex branches 8/8 caught; examples 3/3 caught |
| S2 | Throat-clearing opener | regex | pattern | S13 | regex branches 8/8 caught; examples 3/3 caught |
| S3 | Faux-insight setup | regex | pattern | S12, W06, S44, L:conditional:what | regex branches 7/7 caught; examples 3/3 caught |
| S4 | Rhetorical setup | regex | pattern | S16, S44, L:conditional:what, L:conditional:think about it | regex branches 8/8 caught; examples 3/3 caught |
| S5 | Colon reveal | regex | pattern | S14, F12 | regex branches 1/1 caught; examples 2/2 caught |
| S6 | Trailing -ing analysis | regex | pattern | L:conditional:commitment to, L:weak:workflow, I02, L:weak:highlight | regex branches 1/1 caught; examples 1/1 caught |
| S7 | Importance puffery | regex | pattern | I01, L:weak:marks, L:weak:marks [a], L:change:pivotal | regex branches 7/7 caught; examples 1/1 caught |
| S8 | Interpretive metadiscourse | regex | pattern | S27, L:weak:key | regex branches 9/9 caught; examples 3/3 caught |
| S9 | Fake-strong verb | regex | pattern | I01, W01 | regex branches 8/8 caught; examples 1/1 caught |
| S10 | False agency | regex | pattern | V04, L:weak:shift | regex branches 5/5 caught; examples 3/3 caught |
| S11 | Dramatic fragmentation | regex | pattern | R02, R01 | regex branches 5/5 caught; examples 1/1 caught |
| S12 | Fake-profound kicker | regex | pattern | S24, S04, I08, L:weak:that's the whole x | regex branches 7/7 caught; examples 3/3 caught |
| S13 | Summary-recap ending | regex | pattern | S22 | regex branches 3/3 caught; examples 3/3 caught |
| S14 | Vague declarative | regex | pattern | I10, L:weak:significant, L:weak:implications | regex branches 4/4 caught; examples 2/2 caught |
| S15 | Hedge stacking | regex | pattern | H01, L:weak:potential, L:weak:perhaps, L:weak:generally | regex branches 4/4 caught; examples 3/3 caught |
| F1 | Em dash or en dash | regex | pattern | P01 | regex branches 3/3 caught |
| F2 | Emoji as structure | regex | pattern | (branch check) | regex branches 2/2 caught, 2 by hand test |
| F3 | Rule of three | regex | pattern | R03 | regex branches 1/1 caught |
| F4 | Promotional adjective stack | regex | pattern | I04, L:weak:powerful, L:weak:intuitive, L:weak:flexible | regex branches 1/1 caught; examples 2/2 caught |
| W8 | Vague population | wordlist | pattern | A02, W06 | regex branches 1/1 caught; examples 3/3 caught; words: covered 8 |
| S16 | Partition template | regex | pattern | S25, L:weak:strategy | regex branches 5/5 caught; examples 2/2 caught |
| S17 | Stilted register | regex | pattern | L:conditional:when, W11 | regex branches 6/6 caught; examples 1/1 caught |
| D1 | Contrastive tail | regex | pattern | R05 | regex branches 6/6 caught; examples 1/1 caught |
| D2 | Rhetorical question density | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| U1 | Invisible character | regex | pattern | (branch check) | regex branches 2/2 caught, 2 by hand test |
| SAN-TYPO | Typographic substitutions (sanitizer) | regex | pattern | P02 | regex branches 1/1 caught |
| R1 | Metronomic rhythm | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| R2 | Stacked fragments | judgment | rule | JR036 | scripts: pattern R02 |
| F5 | Decorative bold | regex | pattern | F01 | regex branches 1/1 caught |
| F6 | Heading over a stub | judgment | rule | JR120 | reading only |
| F7 | Title Case heading | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| synonym-cycling | Synonym cycling | judgment | rule | JR107 | reading only |
| abstraction | Abstraction (portability test) | judgment | rule | JR055 | scripts: diagnose.py layer 4 content questions |
| fabrication | Confident fabrication (invented specifics and connective tissue) | judgment | rule | JR046 | reading only |
| meaning-drift | Meaning drift (dropped hedge, reversed or strengthened claim) | judgment | rule | JR111 | scripts: guard.py numbers, hedges, negations, names |
| hollowing | Hollowing out | judgment | rule | JR051 | reading only |
| framing-damage | Framing damage (stripping the diplomacy) | judgment | rule | JR135 | scripts: guard.py numbers, hedges, negations, names |
| terminology-damage | Terminology damage | judgment | rule | JR108 | scripts: guard.py numbers, hedges, negations, names |
| scrubbed-slop | Scrubbed slop (over-correction into flat uniform prose) | judgment | rule | JR035 | reading only |
| paragraph-shape | Uniform paragraph shape | judgment | rule | JR039 | scripts: measure.py para_len_cv |
| device-count | Repeated rhetorical device (template by count) | judgment | rule | JR018 | reading only |
| passive-dodge | Passive voice that dodges a known actor | judgment | rule | JR016 | reading only |
| format-follows-content | Format does not follow content | judgment | rule | JR118 | reading only |
| no-contractions | Missing contractions | judgment | rule | JR080 | scripts: guard.py contraction checks |

## PG

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| words/banned-outright | Words to cut: banned outright | wordlist | pattern | lexicon.json (change, conditional, weak) | regex branches 26/26 caught; words: covered 3, lexicon:change 10, lexicon:conditional 11, lexicon:weak 2 |
| words/often-empty-adverbs | Words to cut: often-empty adverbs | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 11/11 caught; words: covered 6, lexicon:conditional 2, lexicon:weak 3 |
| words/often-empty-phrases | Words to cut: often-empty phrases | wordlist | pattern | lexicon.json (conditional, weak) | regex branches 16/16 caught; words: covered 10, lexicon:conditional 4, lexicon:weak 2 |
| patterns/binary-contrasts | Binary contrasts | regex | pattern | S04, S46, S01, S02 | regex branches 2/2 caught; examples 3/3 caught; words: covered 3 |
| patterns/throat-clearing-openers | Throat-clearing openers | wordlist | pattern | lexicon.json () | regex branches 5/5 caught; words: covered 5 |
| patterns/faux-insight-setups | Faux-insight setups | wordlist | pattern | S14, F12, S12, L:weak:real | regex branches 4/4 caught; examples 1/1 caught; words: covered 4 |
| patterns/colon-reveals | Colon reveals | regex | pattern | S14, F12 | regex branches 1/1 caught; examples 2/2 caught |
| patterns/colon-sentence-case | Sentence case after a colon | regex | pattern | F12 | regex branches 1/1 caught |
| patterns/superficial-analysis | Superficial analysis (trailing -ing clauses) | regex | pattern | L:weak:workflow, L:conditional:commitment to, L:weak:better, L:weak:highlight | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 2, lexicon:conditional 1, lexicon:weak 1 |
| patterns/importance-puffery | Importance puffery | wordlist | pattern | I01, L:weak:marks, L:weak:marks [a], L:change:pivotal | regex branches 5/5 caught; examples 1/1 caught; words: covered 4, lexicon:weak 1 |
| patterns/interpretive-metadiscourse | Interpretive metadiscourse | wordlist | pattern | lexicon.json (weak) | regex branches 5/5 caught; words: covered 4, lexicon:weak 1 |
| patterns/weasel-attribution | Weasel attribution | wordlist | pattern | lexicon.json () | regex branches 5/5 caught; words: covered 5 |
| patterns/fake-strong-verbs | Fake-strong verbs | judgment | rule | JR101 | reading only |
| patterns/synonym-cycling | Synonym cycling | judgment | rule | JR107 | reading only |
| patterns/negative-listing | Negative listing | regex | pattern | S08 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| patterns/dramatic-fragmentation | Dramatic fragmentation | regex | pattern | R02, R01, S24, L:weak:that's the whole x | regex branches 2/2 caught; examples 2/2 caught; words: covered 2 |
| patterns/robotic-rhythm | Robotic rhythm | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| patterns/rhetorical-setups | Rhetorical setups | regex | pattern | lexicon.json () | regex branches 3/3 caught; words: covered 3, in construction 1 |
| patterns/fake-profound-kickers | Fake-profound kickers | judgment | rule | JR014 | scripts: patterns S24, I06 (surface forms) |
| patterns/summary-recap-endings | Summary-recap endings | regex | pattern | lexicon.json (conditional, weak) | regex branches 1/1 caught; words: covered 1, lexicon:conditional 1, lexicon:weak 1 |
| patterns/formatting-slop-emoji-headings | Formatting slop: emoji in headings | regex | pattern | (branch check) | regex branches 1/1 caught, 1 by hand test |
| patterns/formatting-slop-mid-sentence-bold | Formatting slop: bold sprinkled mid-sentence for emphasis | regex | pattern | F01 | regex branches 1/1 caught |
| patterns/formatting-slop-bullets-for-prose | Formatting slop: bullet lists where two sentences of prose would read better | judgment | rule | JR118 | reading only |
| patterns/formatting-slop-headers-over-tiny-sections | Formatting slop: headers over two-sentence sections | judgment | rule | JR120 | reading only |
| patterns/em-dashes | Em dashes | regex | pattern | lexicon.json () | regex branches 1/1 caught; words: covered 1 |
| principles/portability-test | Portability test | judgment | rule | JR055 | scripts: diagnose.py layer 4 content questions |
| principles/show-dont-tell | Telling the reader what to think (labeling a point important, surprising, subtle | judgment | rule | JR072 | reading only |
| principles/be-concrete-and-specific | Abstraction instead of concrete detail | judgment | rule | JR055 | scripts: diagnose.py layer 4 content questions |
| principles/protect-the-specific-fact | Smoothing a useful detail into generic importance | judgment | rule | JR058 | reading only |
| principles/make-verbs-do-the-work | Weak verb phrases | judgment | rule | JR109 | reading only |
| principles/active-voice | Passive voice and inanimate subjects doing human verbs | judgment | rule | JR016 | reading only |
| principles/empty-qualifiers | Empty qualifiers | judgment | rule | JR110 | scripts: pattern H01 and guard.py hedge counts |
| principles/tangled-sentences | Hard-to-read prose: jargon, long sentences, abstract nouns, tangled structure | judgment | rule | JR004 | reading only |

## SP

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| essay-words | Over-represented words in LLM essays | wordlist | pattern | lexicon.json (change, conditional, weak) | words: lexicon:change 6, lexicon:conditional 65, lexicon:weak 34 |
| essay-phrases | Repeated stock phrases in LLM essays | wordlist | pattern | I01, L:conditional:crucial, L:conditional:make informed decisions | examples 2/2 caught; words: covered 21, lexicon:conditional 15, lexicon:weak 3 |

## TS

| 번호 | 이름 | 종류 | 결과 | 어디로 | 메모 |
|---|---|---|---|---|---|
| 1 | Undue Emphasis on Significance, Legacy, and Broader Trends | wordlist | pattern | I01, L:change:pivotal, L:weak:the evolution of, L:weak:evolution | regex branches 1/1 caught; examples 1/1 caught; words: covered 15 |
| 2 | Undue Emphasis on Notability and Media Coverage | wordlist | pattern | A03, L:weak:cited in [a list of outlets], L:weak:maintains [a], A01 | regex branches 1/1 caught; examples 2/2 caught; words: covered 4 |
| 3 | Superficial Analyses with -ing Endings | regex | pattern | L:conditional:symbolizing, L:weak:land, L:weak:diverse, L:conditional:reflecting | regex branches 1/1 caught; examples 1/1 caught; words: lexicon:change 2, lexicon:conditional 7, lexicon:weak 2 |
| 4 | Promotional and Advertisement-like Language | wordlist | pattern | L:weak:rich, I01, L:conditional:nestled, L:conditional:vibrant | regex branches 1/1 caught; examples 1/1 caught; words: covered 5, lexicon:change 2, lexicon:conditional 8, lexicon:weak 1 |
| 5 | Vague Attributions and Weasel Words | wordlist | pattern | I01, A01, L:conditional:crucial, L:conditional:ecosystem | regex branches 1/1 caught; examples 1/1 caught; words: covered 5 |
| 6 | Outline-like "Challenges and Future Prospects" Sections | wordlist | pattern | S21 | regex branches 2/2 caught; examples 1/1 caught; words: covered 4 |
| 7 | Overused "AI Vocabulary" Words | wordlist | pattern | L:conditional:additionally, L:weak:x is the y of z, R04, L:change:testament | regex branches 1/1 caught; examples 2/2 caught; words: covered 2, lexicon:change 6, lexicon:conditional 11, lexicon:weak 4 |
| 8 | Avoidance of "is"/"are" (Copula Avoidance) | wordlist | pattern | I01, L:weak:features, L:weak:features [a], W01 | regex branches 2/2 caught; examples 1/1 caught; words: covered 3, lexicon:weak 4 |
| 9 | Negative Parallelisms and Tailing Negations | regex | pattern | S04, S01, S09, L:weak:no guessing | regex branches 5/5 caught; examples 2/2 caught; words: covered 1, lexicon:weak 3 |
| 10 | Rule of Three Overuse | judgment | rule | JR023 | scripts: pattern R03 and measure.py triad_1000 |
| 11 | Elegant Variation (Synonym Cycling) | judgment | rule | JR107 | reading only |
| 12 | False Ranges | judgment | rule | JR049 | reading only |
| 13 | Passive Voice and Subjectless Fragments | judgment | rule | JR016 | reading only |
| 14 | Em Dash Overuse | regex | pattern | P01 | regex branches 1/1 caught; examples 1/1 caught; words: covered 1 |
| 15 | Overuse of Boldface | regex | pattern | L:weak:results, F01, F07, L:weak:key | regex branches 1/1 caught; examples 1/1 caught |
| 16 | Inline-Header Vertical Lists | regex | pattern | F02, F01, F07, W05 | regex branches 1/1 caught; examples 2/2 caught |
| 17 | Title Case in Headings | regex | pattern | F03, L:weak:strategic, F07 | regex branches 1/1 caught; examples 1/1 caught |
| 18 | Emojis | regex | pattern | F04, F07, F01 | regex branches 1/1 caught, 1 by hand test; examples 2/2 caught |
| 19 | Curly Quotation Marks | regex | pattern | P02 | regex branches 1/1 caught, 1 by hand test; examples 1/1 caught; words: covered 2 |
| 20 | Collaborative Communication Artifacts | wordlist | pattern | L:weak:revolution, C01, C08, C12 | regex branches 2/2 caught; examples 1/1 caught; words: covered 6, lexicon:conditional 1 |
| 21 | Knowledge-Cutoff Disclaimers | wordlist | pattern | C03 | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, in construction 1 |
| 22 | Sycophantic/Servile Tone | wordlist | pattern | L:weak:complex, W04, C12, C02 | regex branches 1/1 caught; examples 1/1 caught; words: covered 3 |
| 23 | Filler Phrases | wordlist | pattern | X01, W02, L:weak:note that, L:weak:important | regex branches 1/1 caught; examples 3/3 caught; words: covered 6 |
| 24 | Excessive Hedging | judgment | rule | JR110 | scripts: pattern H01 and guard.py hedge counts |
| 25 | Generic Positive Conclusions | wordlist | pattern | L:weak:excellence, L:conditional:look, I01, L:conditional:journey | regex branches 1/1 caught; examples 1/1 caught; words: covered 4 |
| 26 | Hyphenated Word Pair Overuse | wordlist | pattern | L:weak:deliver, W10 | regex branches 1/1 caught; examples 1/1 caught; words: covered 8, lexicon:weak 2 |
| 27 | Persuasive Authority Tropes | wordlist | pattern | L:conditional:what, L:weak:matters, W04, L:conditional:at its core | regex branches 1/1 caught; examples 1/1 caught; words: covered 3, lexicon:conditional 2, lexicon:weak 2 |
| 28 | Signposting and Announcements | wordlist | pattern | L:conditional:dive into, L:conditional:what, L:conditional:how, S26 | regex branches 1/1 caught; examples 1/1 caught; words: covered 6 |
| 29 | Fragmented Headers | judgment | rule | JR005 | reading only |
| soul-1 | Every sentence is the same length and structure | judgment | rule | JR027 | scripts: measure.py sent_len_cv (strong) |
| soul-2 | No opinions, just neutral reporting | judgment | rule | JR088 | reading only |
| soul-3 | No acknowledgment of uncertainty or mixed feelings | judgment | rule | JR086 | reading only |
| soul-4 | No first-person perspective when appropriate | judgment | rule | JR087 | reading only |
| soul-5 | No humor, no edge, no personality | judgment | rule | JR093 | reading only |
| soul-6 | Reads like a Wikipedia article or press release | judgment | rule | JR089 | reading only |
