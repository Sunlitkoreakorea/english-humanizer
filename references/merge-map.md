# 합친 기록 (merge map)

공개 영어 humanizer 12개에서 뽑은 항목 645개가 이 스킬의 어디로 갔는지 적었다. 작업용 임시 폴더의 추출 자료(보관하지 않음)로 자동으로 만들었다 (2026-12-03).

| 결과 | 항목 수 |
|---|---|
| 잡음 (패턴, 낱말 목록, 지표, 검문, 읽기 점검표) | 576 |
| 일부만 (낱말 목록 일부) | 21 |
| 못 잡음 | 1 |
| 일부러 뺌 | 47 |

칸 설명: '어디로'의 S01 같은 번호는 patterns.json, L: 은 lexicon.json, J 번호는 pattern-catalog.md 의 읽기 점검표, measure 는 measure.py 지표, guard 는 guard.py 검문이다. 예문 칸은 원본이 든 나쁜 예문 중 정규식이 잡은 수다.


## AD adelaidasofia/humanizer (MIT License, Copyright (c) 2025 Siqi Chen (LICENSE file, identical to blader's; no fork copyright line). SKILL.md frontmatter, plugin.json and README say MIT.)

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| 1 | Undue Emphasis on Significance, Legacy, and Broader Trends | wordlist | I01, L:pivotal, I02 | 1/1 source examples caught |
| 2 | Undue Emphasis on Notability and Media Coverage | wordlist | A03 | 2/2 source examples caught |
| 3 | Superficial Analyses with -ing Endings | regex | I02, L:landscape | 1/1 source examples caught |
| 4 | Promotional and Advertisement-like Language | wordlist | W01, L:natural beauty, L:nestled | 1/1 source examples caught |
| 5 | Vague Attributions and Weasel Words | wordlist | I01, L:crucial, L:ecosystem | 1/1 source examples caught |
| 6 | Outline-like "Challenges and Future Prospects" Sections | wordlist | S21 | 1/1 source examples caught |
| 7 | Overused "AI Vocabulary" Words | wordlist | L:additionally, R04, L:testament | 2/2 source examples caught |
| 8 | Avoidance of "is"/"are" (Copula Avoidance) | wordlist | W01 | 1/1 source examples caught |
| 9 | Negative Parallelisms and Tailing Negations | regex | S01, S09 | 2/2 source examples caught |
| 10 | Rule of Three Overuse | judgment | L:innovation | 1/1 source examples caught |
| 11 | Elegant Variation (Synonym Cycling) | judgment | J01 | 0/1 examples caught by regex |
| 12 | False Ranges | judgment | L:journey | 1/1 source examples caught |
| 13 | Passive Voice and Subjectless Fragments | judgment | J13 | and V04 for the surface forms; 0/1 examples caught by regex |
| 14 | Em Dash Overuse | regex | P01 | 1/1 source examples caught |
| 15 | Overuse of Boldface | regex | F07, F01 | 1/1 source examples caught |
| 16 | Inline-Header Vertical Lists | regex | F02, F07, F01 | 2/2 source examples caught |
| 17 | Title Case in Headings | regex | F07, F03 | 1/1 source examples caught |
| 18 | Emojis | regex | F07, F01 | 2/2 source examples caught |
| 19 | Curly Quotation Marks | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| 20 | Collaborative Communication Artifacts | wordlist | C08, C01 | 1/1 source examples caught |
| 21 | Knowledge-Cutoff Disclaimers | wordlist | C03 | 1/1 source examples caught |
| 22 | Sycophantic/Servile Tone | wordlist | C02, C08, C01 | 1/1 source examples caught |
| 23 | Filler Phrases | wordlist | W02, X01 | 3/3 source examples caught |
| 24 | Excessive Hedging | judgment | H01 | 1/1 source examples caught |
| 25 | Generic Positive Conclusions | wordlist | S23, L:journey | 1/1 source examples caught |
| 26 | Hyphenated Word Pair Overuse | wordlist | W10 | 1/1 source examples caught |
| 27 | Persuasive Authority Tropes | wordlist | L:at its core, L:the real question is | 1/1 source examples caught |
| 28 | Signposting and Announcements | wordlist | S26 | 1/1 source examples caught |
| 29 | Fragmented Headers | judgment | F07 | 1/1 source examples caught |
| soul-1 | Every sentence is the same length and structure | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03; 0/1 examples caught by regex |
| soul-2 | No opinions, just neutral reporting | judgment | J12 | 0/1 examples caught by regex |
| soul-3 | No acknowledgment of uncertainty or mixed feelings | judgment | J12 | 0/1 examples caught by regex |
| soul-4 | No first-person perspective when appropriate | judgment | guard | guard.py warns when first person drops; restore it from the source only |
| soul-5 | No humor, no edge, no personality | judgment | J12 |  |
| soul-6 | Reads like a Wikipedia article or press release | judgment | J12 | 0/1 examples caught by regex |
| es-1 | Spanish: inflated connectors | wordlist | dropped | Spanish rules; this skill is English only |
| es-2 | Spanish: formulaic openers | wordlist | dropped | Spanish rules; this skill is English only |
| es-3 | Spanish: promotional inflation | wordlist | dropped | Spanish rules; this skill is English only |
| es-4 | Spanish: copula avoidance | wordlist | dropped | Spanish rules; this skill is English only |
| es-5 | Spanish: generic closers | wordlist | dropped | Spanish rules; this skill is English only |
| es-6 | Spanish: signposting | wordlist | dropped | Spanish rules; this skill is English only |
| es-7 | Spanish: academic inflation | wordlist | dropped | Spanish rules; this skill is English only |
| es-8 | Spanish: sycophantic openers | wordlist | dropped | Spanish rules; this skill is English only |
| density-abstract | Abstract nouns dominate over concrete ones | judgment | J09 | and layer 4 (diagnose.py content questions) |
| density-contractions | Absence of contractions, colloquialisms, slang | judgment | guard | guard.py warns when contractions disappear or appear in formal text |
| density-paragraphs | Uniform paragraph lengths | judgment | measure | paragraph uniformity (measure.py) and J05 |
| doctype-linkedin | LinkedIn: generic 'this made me think' openers | wordlist | partly | 0 of 1 words kept, 0 covered; the rest named by one list only |
| doctype-email | Email: warmup phrases and sign-off sycophancy | judgment | C09 |  |

## BL blader/humanizer (MIT License, Copyright (c) 2025 Siqi Chen (LICENSE file); SKILL.md frontmatter and README also say MIT.)

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| 1 | Not X but Y | regex | S01, S09 | 3/3 source examples caught |
| 2 | One-line closers and dramatic fragments | judgment | I06 | 1/3 source examples caught |
| 3 | Sayings that sound deep | wordlist | L:at its core, L:the real question is | 1/2 source examples caught |
| 4 | Staged run-up before the point | wordlist | S26, S17 | 2/3 source examples caught |
| 5 | Arguing with no one | wordlist | partly | 0 of 11 words kept, 0 covered; the rest named by one list only |
| 6 | Forced triads | judgment | L:innovation | 1/2 source examples caught |
| 7 | Repeated sentence openings | judgment | measure | starter_pct (measure.py) and R04; 0/1 examples caught by regex |
| 8 | Dashes as the universal connector | regex | P01 | 2/2 source examples caught |
| 9 | Stacked qualifiers | wordlist | H01 | 1/1 source examples caught |
| 10 | Hyphenated pairs everywhere | regex | W10 | 1/1 source examples caught |
| 11 | Passive voice and missing subjects | judgment | J13 | and V04 for the surface forms; 0/1 examples caught by regex |
| 12 | Overused AI words | wordlist | L:additionally, R04, L:testament | 2/2 source examples caught |
| 13 | Inflated significance | wordlist | I01, L:pivotal, I02 | 3/3 source examples caught |
| 14 | Vague connection or association | wordlist | I10 | 0/2 examples caught by regex |
| 15 | Shallow -ing phrases | regex | I02, L:landscape | 1/1 source examples caught |
| 16 | Sales language | wordlist | W01, L:natural beauty, L:nestled | 1/1 source examples caught |
| 17 | Borrowed authority | wordlist | A03, I01, L:crucial | 3/3 source examples caught |
| 18 | Avoiding is, are, and has | wordlist | W01 | 1/1 source examples caught |
| 19 | Bold as decoration | regex | F07, F01, F02 | 2/2 source examples caught |
| 20 | Decorative headings | regex | F07, F03, F01 | 2/3 source examples caught |
| 21 | Curly quotation marks | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| 22 | Chatbot residue | wordlist | C08, C01, C02 | 2/2 source examples caught |
| 23 | Knowledge-limit disclaimers and guesses | wordlist | C03 | 2/3 source examples caught |
| 24 | A heading repeated in the first sentence | judgment | F07 | 1/1 source examples caught |
| 25 | Writing about the document instead of its subject | judgment | R05 | 1/2 source examples caught |
| 26 | Re-explaining what the reader knows | judgment | R05, C08 | 1/1 source examples caught |

## CB conorbronsdon/avoid-ai-writing (MIT (Copyright (c) 2026 Conor Bronsdon))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| tier1:words | Tier 1A AI vocabulary (single words) | wordlist | L:delve | 1/1 source examples caught |
| tier1:delve-into | "delve into" | regex | L:delve | 1/1 source examples caught |
| tier1:landscape | "landscape" (metaphor) | regex | L:landscape | 1/1 source examples caught |
| tier1:realm | "realm" | regex | lexicon + patterns | 1 of 1 words kept in lexicon, 0 covered by patterns |
| tier1:testament-to | "testament to" | regex | L:testament | 1/1 source examples caught |
| tier1:leverage | "leverage" (verb) | regex | L:leverage | 1/1 source examples caught |
| tier1:watershed-moment | "watershed moment" | regex | I01 | 1/1 source examples caught |
| tier1:marking-a-pivotal-moment | "marking a pivotal moment" | regex | I01, L:pivotal | 1/1 source examples caught |
| tier1:future-looks-bright | "the future looks bright" | regex | S23 | 1/1 source examples caught |
| tier1:only-time-will-tell | "only time will tell" | regex | S23 | 1/1 source examples caught |
| tier1:despite-challenges-thrive | "despite challenges ... continues to thrive" (formulaic challenge) | regex | S21, C04 | 2/2 source examples caught |
| tier1:deep-dive | "deep dive" | regex | L:deep dive | 1/1 source examples caught |
| tier1:dive-into | "dive into" | regex | L:deep dive | 1/1 source examples caught |
| tier1:unpack | "unpack / unpacking" | regex | L:unpack | 1/1 source examples caught |
| tier1:complexities | "complexities" | regex | L:complexities | 1/1 source examples caught |
| tier1:thought-leader | "thought leader / thought leadership" | regex | L:thought leadership | 1/1 source examples caught |
| tier1:best-practices | "best practices" | regex | L:best practices | 1/1 source examples caught |
| tier1:at-its-core | "at its core" | regex | L:at its core | 1/1 source examples caught |
| tier1-clarity:in-order-to | "in order to" (Tier 1B clarity) | regex | W02 | 1/1 source examples caught |
| tier1-clarity:due-to-the-fact-that | "due to the fact that" (Tier 1B clarity) | regex | W02 | 1/1 source examples caught |
| tier1-clarity:serves-as | "serves as" (Tier 1B clarity, copula avoidance) | regex | partly | 0 of 1 words kept, 0 covered; the rest named by one list only |
| tier1-clarity:features-verb | "features" as a verb (Tier 1B clarity, copula avoidance) | regex | W01 | 1/1 source examples caught |
| tier1-clarity:boasts | "boasts" (Tier 1B clarity, copula avoidance) | regex | partly | 0 of 1 words kept, 0 covered; the rest named by one list only |
| tier1-clarity:utilize | "utilize" (Tier 1B clarity) | regex | lexicon + patterns | 4 of 4 words kept in lexicon, 0 covered by patterns |
| tier1:showcase | "showcase / showcasing" | regex | L:showcase | 1/1 source examples caught |
| tier1:embark | "embark" | regex | lexicon + patterns | 4 of 4 words kept in lexicon, 0 covered by patterns |
| tier1-clarity:commence | "commence" (Tier 1B clarity) | regex | W02 | 1/1 source examples caught |
| tier1-clarity:ascertain | "ascertain" (Tier 1B clarity) | regex | W02 | 1/1 source examples caught |
| tier1-clarity:endeavor | "endeavor / endeavour" (Tier 1B clarity) | regex | partly | 0 of 2 words kept, 0 covered; the rest named by one list only |
| tier1:underscores | "underscores / underscoring / underscored" | regex | L:underscore | 1/1 source examples caught |
| tier1:load-bearing | "load-bearing" (metaphor, abstract-noun boundary) | regex | W06, W08 | 1/1 source examples caught |
| tier2:words | Tier 2 cluster words | wordlist | L:navigate, L:paradigm, L:paradigm-shifting | 2/2 source examples caught |
| tier2:deeply | "deeply" significance collocations (conditional Tier 2) | regex | W07 | 3/3 source examples caught |
| tier3:words | Tier 3 density words | wordlist | lexicon + patterns | 12 of 22 words kept in lexicon, 4 covered by patterns |
| tier3-phrase | Tier 3 boilerplate phrases (repeated) | regex | X05 | 2/2 source examples caught |
| tier3-phrase-cluster | Tier 3 boilerplate phrase cluster | regex | X05 |  |
| transition | AI transition phrases | regex | L:moreover, R04, X02 | 2/3 source examples caught |
| chatbot | Chatbot artifacts | regex | C08, C01, L:in this article | 3/3 source examples caught |
| sycophantic | Sycophantic tone | regex | C02, C08, C01 | 3/3 source examples caught |
| filler | Filler phrases | regex | X01, X02, L:the reality is | 3/3 source examples caught |
| generic-conclusion | Generic conclusions | regex | S23 | 3/3 source examples caught |
| lets-construction | "Let's" constructions | regex | S26 | 3/3 source examples caught |
| reasoning-artifact | Reasoning chain artifacts | regex | C07 | 3/3 source examples caught |
| significance-inflation | Significance inflation | regex | I01, L:pivotal | 2/2 source examples caught |
| vague-attribution | Vague attributions | regex | A01 | 3/3 source examples caught |
| hollow-intensifier | Hollow intensifiers | regex | W04 | 3/3 source examples caught |
| emotional-flatline | Stock reaction framing (emotional flatline) | regex | V01 | 3/3 source examples caught |
| lingering-attention | Lingering-attention claims | regex | V02 | 3/3 source examples caught |
| novelty-inflation | Novelty inflation (scarcity-of-knowledge framings) | regex | W06, S12, W08 | 3/3 source examples caught |
| cutoff-disclaimer | Cutoff disclaimers and AI self-identification | regex | C03, C08, W10 | 3/3 source examples caught |
| ai-placeholder | Unfilled placeholders | regex | C04 | 3/3 source examples caught |
| ai-citation-markup | Chatbot citation markup leaks | regex | C05 | 3/3 source examples caught |
| ai-utm-source | AI-tool URL parameters | regex | C05 | 1/3 source examples caught |
| template-phrase | Template phrases (slot-fill constructions) | regex | S28 | 1/3 source examples caught |
| false-concession | False concession structure | regex | S10 | 2/2 source examples caught |
| rhetorical-question | Rhetorical question openers | regex | S16 | 3/3 source examples caught |
| hedge-stack | Hedge-stacked predictions | regex | H01, L:unlock | 3/3 source examples caught |
| future-narrative | Generic future-narrative closers | regex | S23 | 2/2 source examples caught |
| real-actual-inflation | "Real/actual" adjective inflation | regex | W03, W04 | 2/3 source examples caught |
| social-cta-closer | Social endorsement / engagement-bait closers | regex | I09 | 3/3 source examples caught |
| performed-insight | Performed-insight phrases | regex | I08, I06 | 3/3 source examples caught |
| performed-insight:staged-discovery | Staged discovery (performed insight) | regex | I08 | 1/2 source examples caught |
| negation-chain | Negation chains | regex | S07 | 2/3 source examples caught |
| negative-parallelism:reveal | Negative parallelism, minimizer reveal ("isn't just X, it's Y") | regex | S01 | 2/2 source examples caught |
| negative-parallelism:contrast | Negative parallelism, plain contrast and split-sentence reveal | regex | S02 | 2/2 source examples caught |
| negative-parallelism:minimizer | Minimizer contrast ("rather than merely/simply/just", "is not simply") | regex | R05, S06 | 1/1 source examples caught |
| tradeoff-free-promise | Tradeoff-free promises ("without sacrificing quality") | regex | I05 | 2/2 source examples caught |
| trailing-significance-participle | Trailing significance participle (", highlighting its commitment to... | regex | L:commitment to, I02, X05 | 1/1 source examples caught |
| less-more-reframe | "Less like X, more like Y" reframes | regex | S11, S33 | 2/2 source examples caught |
| dev-blog-boilerplate | Dev-blog boilerplate | regex | I12 | 3/3 source examples caught |
| formulaic-opener | Formulaic openers | regex | S18 | 1/1 source examples caught |
| speculative-opener | Speculative scenario openers | regex | S19 | 3/3 source examples caught |
| launch-intro | Launch-copy dramatic introductions | regex | S20 | 2/2 source examples caught |
| crowd-contrast | Dramatized contrast against the crowd | regex | S31, W06 | 2/2 source examples caught |
| fake-casual-prop | Fake-casual props (stage directions and wink asides) | regex | V03 | 3/3 source examples caught |
| parenthetical-hedge | Parenthetical hedging asides | regex | H02, W05 | 1/3 source examples caught |
| title-case-header | Title Case section headers | regex | F03, F07 | 2/2 source examples caught |
| confidence-calibration | Confidence calibration phrases (emphasis stacking) | regex | W05, R04 | 3/3 source examples caught |
| unnecessary-hyphenation:open | Unnecessary hyphenation: welded open noun phrases | regex | W10 | 0/3 examples caught by regex |
| unnecessary-hyphenation:closed | Unnecessary hyphenation: compounds whose standard spelling is closed | regex | W10 | 0/3 examples caught by regex |
| unnecessary-hyphenation:attributive | Unnecessary hyphenation: attributive-only forms used adverbially or as | regex | W10 | 2/3 source examples caught |
| em-dash | Em dash overuse | regex | lexicon + patterns | 0 of 2 words kept in lexicon, 2 covered by patterns |
| formatting:bold | Bold overuse | regex | F01 |  |
| hashtag-stuff | Hashtag stuffing | regex | F06, L:innovation | 1/1 source examples caught |
| normalization-flag:zero-width | Bypass-trick characters: zero-width chars inside words | regex | C10 |  |
| normalization-flag:homoglyph | Bypass-trick characters: Cyrillic/Greek homoglyphs in Latin words | regex | dropped | bypass-trick detection; out of scope for editing (zero-width characters are C10) |
| normalization-flag:roleplay | Roleplay *action* markers | regex | partly | 0 of 29 words kept, 0 covered; the rest named by one list only |
| metric:uniformity-sentence | Sentence-length uniformity | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| metric:uniformity-paragraph | Paragraph-length uniformity | judgment | measure | paragraph uniformity (measure.py) and J05 |
| metric:low-ttr | Low vocabulary diversity (moving-average TTR) | judgment | measure | MATTR window 200 (measure.py, fp 0/26) |
| metric:punct-distribution | Uniform punctuation density across paragraphs | judgment | measure | punctuation density per paragraph (measure.py, fp 0/24) |
| metric:fnword-trigram-entropy | Low function-word trigram entropy (grammar repetition) | judgment | dropped | function-word trigram entropy: formula not specified and uncited; not ported |
| metric:cross-para-burstiness | Cross-paragraph rhythm uniformity | judgment | measure | rhythm across paragraphs (measure.py, fp 0/11) |
| metric:bullet-np-list | Bullet lists of bare noun phrases | judgment | L:optimize | 1/1 source examples caught |
| metric:smart-punct-signature | Smart-punctuation co-occurrence signature | judgment | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| metric:hard-wrap-artifact | Hard-wrapped prose run (destination-gated) | judgment | dropped | only for literal-newline destinations; not ported |
| skill:aphorism-formulas | Aphorism formulas | judgment | S24 | 0/3 examples caught by regex |
| skill:mannered-prose | Mannered prose (figure instead of a plain statement) | judgment | J14 | 0/3 examples caught by regex |
| skill:transformation-crutch | Transformation crutch (unexplained relabeling) | judgment | J17 | 0/3 examples caught by regex |
| skill:subjectless-fragments | Subjectless fragments and agentless passives | judgment | J13 | and V04 for the surface forms; 0/3 examples caught by regex |
| skill:false-agency | False agency (obscured decision-maker) | judgment | V04 | 1/1 source examples caught |
| skill:synonym-cycling | Synonym cycling | judgment | J01 | 0/1 examples caught by regex |
| skill:notability-name-dropping | Notability name-dropping and historical analogy stacking | judgment | A03 | 0/2 examples caught by regex |
| skill:vague-third-party-validation | Vague third-party validation | judgment | A01 | 1/3 source examples caught |
| skill:false-ranges | False ranges | judgment | J02 | 0/2 examples caught by regex |
| skill:inline-header-lists | Inline-header lists (label repeats itself) | judgment | F07, F01 | 1/1 source examples caught |
| skill:list-label-periods | List-label periods | judgment | F07, F02, F01 | 1/1 source examples caught |
| skill:hyphenated-modifier-stacking | Hyphenated modifier stacking | judgment | W10 | 1/1 source examples caught |
| skill:speculative-gap-filling | Speculative gap-filling | judgment | J10 | 0/3 examples caught by regex |
| skill:infomercial-hooks | Infomercial engagement hooks and fake-candid openers | judgment | S17, S15, L:plot twist | 2/3 source examples caught |
| skill:numbered-list-inflation | Numbered list inflation | judgment | J17 | 0/3 examples caught by regex |
| skill:narrated-candor | Narrated candor | judgment | V01 | 0/3 examples caught by regex |
| skill:acknowledgment-loops | Acknowledgment loops (restating the prompt) | judgment | C09, C02, C08 | 3/3 source examples caught |
| skill:self-labeling-significance | Self-labeling significance | judgment | X03 | 1/3 source examples caught |
| skill:wall-of-text-replies | Wall-of-text replies (missing line breaks) | judgment | J17 |  |
| skill:recap-flattery-opener | Recap-flattery opener | judgment | P01 | 1/1 source examples caught |
| skill:excessive-structure | Excessive structure (headers and list items) | judgment | J17 |  |
| skill:formulaic-section-headers | Formulaic section headers | wordlist | F08 | 2/2 source examples caught |
| skill:fragmented-headers | Fragmented headers (warm-up line restating the heading) | judgment | J06 | 0/1 examples caught by regex |
| skill:diff-anchored-writing | Diff-anchored writing | judgment | J08 | 0/1 examples caught by regex |
| skill:stacked-rhetorical-questions | Stacked rhetorical questions | judgment | S17 | 1/1 source examples caught |
| skill:same-opener-runs | Same-opener sentence runs | judgment | W06 | 1/1 source examples caught |
| skill:stranded-auxiliary-contrast | Stranded auxiliary contrast | judgment | S02 | 0/2 examples caught by regex |
| skill:colon-into-triple | Colon into a triple | judgment | R03 | and measure.py triad_1000; 0/1 examples caught by regex |
| skill:staccato-drama | Manufactured punchlines and staccato drama | judgment | J04 | 0/1 examples caught by regex |
| skill:repeated-empty-concessions | Repeated empty concessions | judgment | W06, S08 | 1/1 source examples caught |
| skill:repeated-setup-reversal | Repeated setup/reversal punchlines | judgment | W08 | 1/2 source examples caught |
| skill:paragraph-reshuffle-immunity | Paragraph-reshuffle immunity (structure test) | judgment | J17 |  |
| skill:treadmill-effect | Treadmill effect / low information density | judgment | J09 | and layer 4 (diagnose.py content questions) |
| skill:missing-bridge-sentences | Missing bridge sentences | judgment | J17 |  |
| skill:rule-of-three | Compulsive rule of three | judgment | R03 | and measure.py triad_1000 |
| skill:excessive-bullet-lists | Excessive bullet lists (non-list content) | judgment | J17 |  |
| skill:emoji-in-headers | Emoji in headers | regex | F04, F07 | 1/1 source examples caught |
| skill:immaculate-typography | Immaculate typography in casual registers | judgment | J17 |  |
| skill:hollow-actually-real | Context-dependent hollow intensifiers ("actually", "real") | judgment | W04 | 0/2 examples caught by regex |
| skill:vague-endorsement-worth | Vague endorsement ("worth [verb]ing") | wordlist | X04 | 3/3 source examples caught |
| skill:negation-judgment-forms | Negation forms left to judgment (split-sentence, countdown, tailing ne | judgment | S09 | 1/3 source examples caught |
| skill:reader-steering-frames | Reader-steering frames ("Here's what's interesting") | wordlist | X03 | 3/3 source examples caught |
| skill:persuasive-authority-tropes | Persuasive-authority tropes | wordlist | L:the real question is, L:make no mistake, S13 | 3/3 source examples caught |
| skill:consequence-free-explanation | Consequence-free "This matters because" | judgment | I07 | 1/1 source examples caught |
| skill:source-availability-hedges | Source-availability hedges (cutoff disclaimer, uncovered by the detect | wordlist | C03 | 3/3 source examples caught |
| skill:novelty-coined-claims | Novelty claims ("coined the phrase", "introduced a term") | judgment | I01 | surface forms; the rest is judgment; 0/2 examples caught by regex |
| skill:invented-labels | Invented labels and undefined compound labels | judgment | J15 | 0/3 examples caught by regex |
| skill:launch-intro-judgment | Launch-copy intros left to judgment ("Enter X.", "Say hello to X") | judgment | S02 | 0/2 examples caught by regex |
| skill:fake-casual-judgment | Fake-casual register devices left to judgment | judgment | S17 | 1/2 source examples caught |
| skill:lingering-attention-bare | Bare "I keep coming back to X" | judgment | V02 | 0/1 examples caught by regex |
| skill:crowd-teaser | Crowd teaser form (invented lagging crowd without "while") | judgment | S02 | 0/2 examples caught by regex |
| skill:cold-outreach-flattery | Cold-outreach flattery asks | judgment | C09 | 0/3 examples caught by regex |
| skill:moral-adjective-category-errors | Moral-adjective category errors | judgment | J14 | 0/3 examples caught by regex |
| skill:ontological-slop-universal-quantifiers | Ontological slop on assumptions and gratuitous universal quantifiers | judgment | W06 | 0/2 examples caught by regex |
| skill:invented-contrast-pair | Invented contrast-pair mirroring | judgment | R05, W04 | 1/1 source examples caught |
| skill:performed-insight-judgment | Performed-insight forms left to judgment | judgment | I06 | 2/3 source examples caught |
| skill:batteries-included | "batteries included" (dev-blog slogan, judgment) | judgment | I12 | 0/1 examples caught by regex |
| skill:reasoning-step-monologue | Numbered reasoning steps as internal monologue ("Step 1:") | judgment | C09 |  |
| skill:superficial-ing-strings | Superficial -ing analysis strings and meaning-telling glosses | judgment | L:showcase, L:commitment to | 1/3 source examples caught |
| skill:promotional-language | Promotional language (beyond the Tier 1 words) | judgment | I03, L:nestled, L:vibrant | 3/3 source examples caught |
| skill:tradeoff-free-judgment | Tradeoff-free promises with "without losing / without requiring" | judgment | I05 |  |
| skill:formulaic-challenges | Formulaic challenges (beyond "despite challenges ... thrive") | judgment | L:resilient | 1/1 source examples caught |
| skill:copula-avoidance-uncovered | Copula avoidance verbs without a detector pattern | wordlist | partly | 0 of 5 words kept, 0 covered; the rest named by one list only |
| skill:hit-differently | "hit differently / hits different" | regex | V06 | 1/1 source examples caught |
| skill:keen-intensifier | "keen" (as intensifier) | wordlist | L:keen | 1/1 source examples caught |
| skill:domain-term-collision | Audience-fit domain-term collision ("proof" in cryptography writing) | judgment | W08 | 0/2 examples caught by regex |

## HD haidrrrry/humanize-ai-writing (MIT (Copyright (c) 2025 haidrrrry); README says the tells catalog is adapted from Wikipedia: Signs of AI writing (CC BY-SA))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| rule1/banned-vocabulary | Banned vocabulary | wordlist | L:tapestry, L:underscore, L:delve | 1/1 source examples caught |
| rule1/editorializing-openers | Editorializing openers | wordlist | lexicon + patterns | 3 of 5 words kept in lexicon, 1 covered by patterns |
| rule1/canned-phrases | Canned phrases | wordlist | L:innovation, W01, S18 | 1/1 source examples caught |
| rule2/fake-significance | Fake significance / legacy / broader-trend padding | wordlist | L:commitment to, W01, L:enduring | 1/1 source examples caught |
| rule3/present-participle-padding | Present-participle padding | regex | I02, L:dynamic, L:enhance | 2/2 source examples caught |
| rule4/negative-parallelism | Negative parallelism | regex | S01, S03 | 2/2 source examples caught |
| rule5/rule-of-three | Rule-of-three filler | judgment | L:scalable, W10 | 2/2 source examples caught |
| rule6/em-dashes | Em dashes | regex | P01 | 1/1 source examples caught |
| rule6/curly-quotes | Curly/smart quotes | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| rule6/excessive-bold | Excessive boldface for mechanical emphasis | regex | F01 |  |
| rule6/title-case-headings | Title Case In Headings | regex | F03 | 1/1 source examples caught |
| rule6/emoji-formatting | Emoji used as bullets or formatting | regex | J17 |  |
| rule6/inline-header-lists | Inline-header vertical lists | regex | F07, F01 | 1/1 source examples caught |
| tells/6-skipped-heading-levels | Skipped heading levels | judgment | J17 |  |
| tells/6-horizontal-rules-before-headings | Horizontal rules before headings | regex | F05 |  |
| rule7/promotional-tone | Promotional / puffery / press-release tone | wordlist | L:seamless, W10, L:underscore | 2/2 source examples caught |
| tells/1-promotional-buzzwords | Promotional buzzwords | wordlist | lexicon + patterns | 6 of 11 words kept in lexicon, 3 covered by patterns |
| rule8/copula-avoidance | Avoidance of plain copulas | wordlist | W01 | 1/1 source examples caught |
| rule9/weasel-attribution | Weasel attribution | wordlist | A01 | 1/1 source examples caught |
| tells/5-exaggerated-source-quantity | Exaggerated source quantity | judgment | J20 | 0/1 examples caught by regex |
| rule9/media-coverage-lists | Notability padding: lists of media the subject appeared in | judgment | A03 | 0/1 examples caught by regex |
| rule9/active-social-media-presence | "Active social media presence" | regex | A03 | 2/2 source examples caught |
| rule10/hollow-conclusions | Hollow conclusions | regex | S22 | 1/1 source examples caught |
| rule10/challenges-formula | "Challenges" formula and formula sections | regex | S21 | 1/1 source examples caught |
| rule10/future-speculation | Future/potential speculation | judgment | S23 | 0/3 examples caught by regex |
| rule11/uniform-rhythm | Uniform sentence rhythm | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| rule11/elegant-variation | Elegant variation (synonym cycling) | judgment | J01 | 0/1 examples caught by regex |
| rule12/copy-paste-artifacts | Markup / technical artifacts (copy-paste leftovers) | wordlist | partly | 0 of 10 words kept, 4 covered; the rest named by one list only |
| tells/7-citation-defects | Citation defects (search-query links, invalid DOI/ISBN, no page number | judgment | J20 |  |
| tells/1-ai-vocab-2023-mid-2024 | AI vocabulary (2023–mid-2024) | wordlist | lexicon + patterns | 11 of 11 words kept in lexicon, 0 covered by patterns |
| tells/1-ai-vocab-mid-2024-mid-2025 | AI vocabulary (mid-2024–mid-2025) | wordlist | lexicon + patterns | 3 of 6 words kept in lexicon, 1 covered by patterns |
| tells/1-ai-vocab-grok-leaning | AI vocabulary (Grok-leaning) | wordlist | partly | 1 of 5 words kept, 1 covered; the rest named by one list only |
| tells/3-superficial-depth | Superficial depth | judgment | J09 | and layer 4 (diagnose.py content questions); 0/3 examples caught by regex |
| tells/4-cultural-heritage-overemphasis | Cultural-heritage over-emphasis | wordlist | partly | 0 of 3 words kept, 1 covered; the rest named by one list only |
| tells/9-historical-fading-tells | Historical / fading tells | wordlist | C08 | 1/1 source examples caught |
| voice/restating-topic | Restating the topic at the start of every section | judgment | J06 |  |
| voice/fake-casualness | Hype or fake slang added to sound human | judgment | V01 |  |
| rewrite/padding-to-length | Padding to hit a length | judgment | guard | guard.py --min-words / --max-words |

## HP hardikpandya/stop-slop (MIT (Copyright (c) 2025 Hardik Pandya))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| phrases/throat-clearing-openers | Throat-Clearing Openers | wordlist | S13, L:it turns out | 2/2 source examples caught |
| phrases/emphasis-crutches | Emphasis Crutches | wordlist | I06, I07 | 2/2 source examples caught |
| phrases/business-jargon | Business Jargon | wordlist | L:navigate, L:landscape, S18 | 1/1 source examples caught |
| phrases/adverbs | Adverbs | wordlist | lexicon + patterns | 4 of 15 words kept in lexicon, 4 covered by patterns |
| phrases/filler-phrases | Filler phrases ("Also cut these filler phrases") | wordlist | L:navigate, L:landscape, S18 | 1/1 source examples caught |
| phrases/meta-commentary | Meta-Commentary | wordlist | lexicon + patterns | 0 of 12 words kept in lexicon, 7 covered by patterns |
| phrases/performative-emphasis | Performative Emphasis | wordlist | J17 |  |
| phrases/telling-instead-of-showing | Telling Instead of Showing | wordlist | lexicon + patterns | 0 of 4 words kept in lexicon, 3 covered by patterns |
| phrases/vague-declaratives | Vague Declaratives | wordlist | I10 | 2/2 source examples caught |
| structures/binary-contrasts | Binary Contrasts | regex | S05, S04, S01 | 3/3 source examples caught |
| structures/negative-listing | Negative Listing | regex | S08, S01 | 2/2 source examples caught |
| structures/dramatic-fragmentation | Dramatic Fragmentation | regex | R02, R01 | 1/1 source examples caught |
| structures/rhetorical-setups | Rhetorical Setups | regex | S16, S17, L:optimize | 2/2 source examples caught |
| structures/formulaic-by-the-time | Formulaic Constructions: "By the time X, I was Y." | regex | J17 | 0/1 examples caught by regex |
| structures/formulaic-x-that-isnt-y | Formulaic Constructions: "X that isn't Y" | regex | J17 | 0/1 examples caught by regex |
| structures/false-agency | False Agency | judgment | V04 | 2/3 source examples caught |
| structures/narrator-from-a-distance | Narrator-from-a-Distance | judgment | W06 | 1/3 source examples caught |
| structures/passive-voice | Passive Voice | judgment | A01, V04 | 2/3 source examples caught |
| structures/wh-sentence-starters | Sentence Starters to Avoid: Wh- words | regex | S29 | 1/1 source examples caught |
| structures/so-paragraph-starter | Paragraphs starting with "So" | regex | J17 |  |
| structures/look-sentence-starter | Sentences starting with "Look," | regex | J17 |  |
| structures/three-item-lists | Three-item lists | judgment | J17 |  |
| structures/questions-answered-immediately | Questions answered immediately | judgment | J17 |  |
| structures/punchy-paragraph-endings | Every paragraph ends punchily | judgment | J04 |  |
| structures/em-dashes | Em-dashes | regex | lexicon + patterns | 0 of 1 words kept in lexicon, 1 covered by patterns |
| structures/staccato-fragmentation | Staccato fragmentation | judgment | J17 |  |
| structures/hedging-as-reassurance | "Not always. Not perfectly." (hedging disguised as reassurance) | regex | W06, S08 | 1/1 source examples caught |
| skill/sentence-length-uniformity | Matching sentence lengths (metronomic rhythm) | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| structures/lazy-extremes | Lazy extremes | wordlist | lexicon + patterns | 0 of 6 words kept in lexicon, 5 covered by patterns |
| skill/rule-8-cut-quotables | Cut quotables | judgment | S24 |  |
| skill/rule-7-trust-readers | Trust readers (softening, justification, hand-holding) | judgment | H01 | stacked hedges; guard.py keeps hedge counts |

## JP jpeggdev/humanize-writing (MIT (Copyright (c) 2025 jpeggdev))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| pass1/repeated-callouts | Repeated callout patterns | regex | S27, S22, I07 | 3/3 source examples caught |
| pass1/formulaic-section | The Formulaic Section (every section ends with a neat takeaway) | judgment | J17 |  |
| pass1/uniform-section-and-list-sizes | Identical paragraph counts per section / every list the same length | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| pass1/challenges-future-outlook-formula | "Despite... faces challenges" loops and "Future Outlook" endings | regex | S21 | 1/1 source examples caught |
| ai-tells/parallel-list | The Parallel List | judgment | J17 |  |
| ai-tells/tricolon-close | The Tricolon Close | judgment | R03 | and measure.py triad_1000; 0/1 examples caught by regex |
| ai-tells/balanced-conclusion | The Balanced Conclusion | judgment | J12 | 0/1 examples caught by regex |
| pass2/significance-inflation | Significance inflation | wordlist | I01, L:pivotal, I02 | 1/1 source examples caught |
| pass2/promotional-language | Promotional language | wordlist | L:nestled, L:groundbreaking, P01 | 1/1 source examples caught |
| pass3/tier1-vocabulary | AI vocabulary, Tier 1 (immediate red flags) | wordlist | L:landscape, S18, L:showcase | 2/2 source examples caught |
| pass3/tier2-vocabulary | AI vocabulary, Tier 2 (suspicious in clusters) | wordlist | L:seamless | 1/1 source examples caught |
| pass4/copula-avoidance | Copula avoidance | wordlist | W01 | 1/1 source examples caught |
| pass4/superficial-ing-analyses | Superficial -ing analyses | wordlist | L:showcase, I02, L:interplay | 2/3 source examples caught |
| pass4/negative-parallelisms | Negative parallelisms | regex | S01, L:unlock | 1/1 source examples caught |
| pass4/rule-of-three | Rule of three overuse | judgment | R03, L:innovation | 1/1 source examples caught |
| pass4/synonym-cycling | Synonym cycling (elegant variation) | judgment | J01 | 0/1 examples caught by regex |
| pass4/false-ranges | False ranges | judgment | L:journey | 1/1 source examples caught |
| pass5/metronomic-rhythm | Metronomic sentence rhythm | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| pass5/monotonous-sentence-openings | Every sentence starting with a noun or "The" | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| pass5/em-dash-overuse | Em dash overuse | regex | P01 | 1/1 source examples caught |
| pass5/boldface-overuse | Boldface overuse | regex | F01 |  |
| pass5/inline-header-lists | Inline-header lists | regex | F07, F02, F01 | 1/1 source examples caught |
| pass5/title-case-headings | Title case in headings | regex | F03 |  |
| pass5/emojis | Emojis decorating headings or bullet points | regex | J17 |  |
| pass5/curly-quotes | Curly quotation marks | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| pass6/hedging | Hedging | wordlist | H01, W05 | 2/2 source examples caught |
| ai-tells/its-worth-family | "It's worth..." family | wordlist | lexicon + patterns | 0 of 4 words kept in lexicon, 3 covered by patterns |
| ai-tells/in-todays-family | "In today's..." family | wordlist | lexicon + patterns | 0 of 4 words kept in lexicon, 4 covered by patterns |
| ai-tells/at-its-core-family | "At its core..." family | wordlist | lexicon + patterns | 0 of 3 words kept in lexicon, 2 covered by patterns |
| pass6/filler-phrases | Filler phrases (wordy constructions) | wordlist | W02, X01 | 3/3 source examples caught |
| pass6/vague-attributions | Vague attributions | wordlist | I01, L:crucial, L:ecosystem | 1/1 source examples caught |
| pass6/chatbot-artifacts | Chatbot artifacts | wordlist | C08, C02, C01 | 2/2 source examples caught |
| pass6/knowledge-cutoff-disclaimers | Knowledge-cutoff disclaimers | wordlist | C03 | 1/1 source examples caught |
| pass6/sycophantic-tone | Sycophantic tone | regex | C02, C08, C01 | 1/1 source examples caught |
| pass6/generic-positive-conclusions | Generic positive conclusions / AI closers | wordlist | S23, S22, L:journey | 1/1 source examples caught |
| pass7/connective-tissue | AI's favorite transitions (connective tissue) | wordlist | L:additionally, R04 | 1/1 source examples caught |
| pass8/soulless-writing | Soulless writing / no personality | judgment | J12 | 0/1 examples caught by regex |
| ai-tells/too-balanced | Too Balanced | judgment | J12 |  |
| ai-tells/too-positive | Too Positive | judgment | J12 | 0/3 examples caught by regex |
| ai-tells/too-smooth | Too Smooth | judgment | J12 |  |
| skill/read-it-out-loud-test | The "Read It Out Loud" Test | judgment | J12 |  |

## KH kenhuangus/stop-slop (MIT (LICENSE text unchanged from upstream: Copyright (c) 2025 Hardik Pandya))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| phrases/throat-clearing-openers | Throat-Clearing Openers | wordlist | S13, L:it turns out | 2/2 source examples caught |
| clinerules/conversational-openers | Conversational throat-clearing openers (.clinerules) | wordlist | C08, W05, C01 | 1/1 source examples caught |
| phrases/emphasis-crutches | Emphasis Crutches | wordlist | I06, I07 | 2/2 source examples caught |
| phrases/metaphorical-and-analogical-openers | Metaphorical and Analogical Openers | wordlist | S33 | 1/1 source examples caught |
| phrases/business-jargon | Business Jargon | wordlist | L:navigate, L:landscape, S18 | 1/1 source examples caught |
| phrases/adverbs | Adverbs | wordlist | lexicon + patterns | 4 of 15 words kept in lexicon, 4 covered by patterns |
| phrases/filler-phrases | Filler phrases ("Also cut these filler phrases") | wordlist | L:navigate, L:landscape, S18 | 1/1 source examples caught |
| phrases/meta-commentary | Meta-Commentary | wordlist | lexicon + patterns | 0 of 12 words kept in lexicon, 7 covered by patterns |
| phrases/performative-emphasis | Performative Emphasis | wordlist | J17 |  |
| phrases/telling-instead-of-showing | Telling Instead of Showing | wordlist | lexicon + patterns | 0 of 4 words kept in lexicon, 3 covered by patterns |
| phrases/vague-declaratives | Vague Declaratives | wordlist | I10 | 2/2 source examples caught |
| phrases/inflated-claims | Inflated Claims | wordlist | partly | 7 of 28 words kept, 5 covered; the rest named by one list only |
| skill/prose-4-demand-concrete-facts | Demand concrete facts | judgment | J09 | and layer 4 (diagnose.py content questions); 0/1 examples caught by regex |
| structures/binary-contrasts | Binary Contrasts | regex | S05, S04, S01 | 3/3 source examples caught |
| structures/negative-listing | Negative Listing | regex | S08, S01 | 2/2 source examples caught |
| structures/dramatic-fragmentation | Dramatic Fragmentation | regex | R02, R01 | 1/1 source examples caught |
| structures/rhetorical-setups | Rhetorical Setups | regex | S16, S17, L:optimize | 2/2 source examples caught |
| structures/formulaic-by-the-time | Formulaic Constructions: "By the time X, I was Y." | regex | J17 | 0/1 examples caught by regex |
| structures/formulaic-x-that-isnt-y | Formulaic Constructions: "X that isn't Y" | regex | J17 | 0/1 examples caught by regex |
| structures/metaphors-and-direct-analogies | Metaphors and Direct Analogies (zero-metaphor rule) | judgment | S33 | 1/3 source examples caught |
| structures/false-agency | False Agency | judgment | V04 | 1/3 source examples caught |
| structures/narrator-from-a-distance | Narrator-from-a-Distance | judgment | W06 | 1/3 source examples caught |
| structures/passive-voice | Passive Voice (strict active-voice mandate) | judgment | A01 | 1/3 source examples caught |
| structures/wh-sentence-starters | Sentence Starters to Avoid: Wh- words | regex | S29 | 1/1 source examples caught |
| structures/so-paragraph-starter | Paragraphs starting with "So" | regex | J17 |  |
| structures/look-sentence-starter | Sentences starting with "Look," | regex | J17 |  |
| structures/three-item-lists | Three-item lists | judgment | J17 |  |
| structures/questions-answered-immediately | Questions answered immediately | judgment | J17 |  |
| structures/punchy-paragraph-endings | Every paragraph ends punchily | judgment | J04 |  |
| structures/connecting-dashes | Dashes joining clauses (em-dash, en-dash, hyphen-as-dash) | regex | lexicon + patterns | 0 of 3 words kept in lexicon, 2 covered by patterns |
| structures/staccato-fragmentation | Staccato fragmentation | judgment | J17 |  |
| structures/hedging-as-reassurance | "Not always. Not perfectly." (hedging disguised as reassurance) | regex | W06, S08 | 1/1 source examples caught |
| skill/prose-5-sentence-length-uniformity | Uniform consecutive sentence lengths | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| structures/lazy-extremes | Lazy extremes | wordlist | lexicon + patterns | 0 of 6 words kept in lexicon, 5 covered by patterns |
| skill/prose-6-decorative-horizontal-rules | Decorative horizontal rules | regex | lexicon + patterns | 0 of 1 words kept in lexicon, 1 covered by patterns |
| slop-words/tier1/hype-verbs | Tier 1: Hype Verbs | wordlist | lexicon + patterns | 26 of 40 words kept in lexicon, 1 covered by patterns |
| slop-words/tier1/grand-metaphors-and-abstract-nouns | Tier 1: Grand Metaphors and Abstract Nouns | wordlist | J09 | and layer 4 (diagnose.py content questions) |
| slop-words/tier1/inflated-adjectives | Tier 1: Inflated Adjectives | wordlist | lexicon + patterns | 11 of 27 words kept in lexicon, 7 covered by patterns |
| slop-words/tier1/template-intros-and-outros | Tier 1: Template Intros and Outros | wordlist | lexicon + patterns | 3 of 50 words kept in lexicon, 23 covered by patterns |
| slop-words/tier1/marketing-and-business-cliches | Tier 1: Marketing and Business Clichés | wordlist | lexicon + patterns | 4 of 54 words kept in lexicon, 23 covered by patterns |
| slop-words/tier1/ai-and-saas-buzzwords | Tier 1: AI and SaaS Buzzwords | wordlist | partly | 2 of 35 words kept, 5 covered; the rest named by one list only |
| slop-words/tier1/collocations | Tier 1: Collocations | wordlist | partly | 0 of 47 words kept, 19 covered; the rest named by one list only |
| slop-words/tier1/poetic-metaphors-and-image-filler | Tier 1: Poetic Metaphors and Image Filler | wordlist | J14 |  |
| slop-words/tier1/urgency-and-importance-padding | Tier 1: Urgency and Importance Padding | wordlist | partly | 4 of 28 words kept, 4 covered; the rest named by one list only |
| slop-words/tier1/formulaic-headline-phrases | Tier 1: Formulaic Headline Phrases | wordlist | S21 |  |
| slop-words/tier1/setup-sentences | Tier 1: Setup Sentences | wordlist | partly | 1 of 26 words kept, 6 covered; the rest named by one list only |
| slop-words/tier1/generic-audience-phrases | Tier 1: Generic Audience Phrases | wordlist | J09 | and layer 4 (diagnose.py content questions) |
| slop-words/tier2/verbs-that-can-be-real-work | Tier 2: Verbs That Can Be Real Work | wordlist | partly | 8 of 40 words kept, 0 covered; the rest named by one list only |
| slop-words/tier2/adjectives-that-need-a-number-or-scope | Tier 2: Adjectives That Need a Number or Scope | wordlist | L:comprehensive, L:scalable, L:robust | 1/2 source examples caught |
| slop-words/tier2/transitions-and-hedges | Tier 2: Transitions and Hedges | wordlist | H01 | stacked hedges; guard.py keeps hedge counts |
| slop-words/tier2/helper-and-instruction-verbs | Tier 2: Helper and Instruction Verbs | wordlist | partly | 2 of 46 words kept, 2 covered; the rest named by one list only |
| slop-words/tier2/abstract-nouns | Tier 2: Abstract Nouns | wordlist | J09 | and layer 4 (diagnose.py content questions) |
| slop-words/tier2/comparative-filler-and-vague-benefits | Tier 2: Comparative Filler and Vague Benefits | wordlist | partly | 0 of 48 words kept, 7 covered; the rest named by one list only |
| code/1-syntax-restating-comments | Syntax-restating comments (Unacceptable Code Slop) | judgment | dropped | about code, not prose |
| code/2-lazy-stub | The Lazy Stub | regex | dropped | about code, not prose |
| code/2-mock-disguised-as-real | The Mock Disguised as Real | judgment | dropped | about code, not prose |
| code/2-truncated-code-outputs | Truncated Code Outputs | regex | dropped | about code, not prose |
| code/2-fabricated-tests | Fabricated Tests (tautological assertions) | judgment | dropped | about code, not prose |
| code/3-premature-generalization | No Premature Generalization | judgment | dropped | about code, not prose |
| code/3-flat-over-nested | Flat Over Nested | judgment | dropped | about code, not prose |
| code/3-trivial-third-party-packages | Single-purpose third-party packages for trivial operations | judgment | dropped | about code, not prose |
| code/4-hardcoded-secrets | No Hardcoded Secrets | judgment | dropped | about code, not prose |
| code/4-bypassed-security-gates | Bypassed authentication, TLS verification, or permission checks | judgment | dropped | about code, not prose |
| code/4-unverified-success-claims | Claiming success without verified execution | judgment | dropped | about code, not prose |
| artifacts/2-form-does-not-match-job | Generic dashboard for every request (form does not match the reader's  | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/1-unnecessary-artifact | Unnecessary artifact where a short message fits | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.2-missing-header-metadata | Missing header metadata | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.8-first-screen-not-standalone | Initial view does not function independently | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.1-decorative-visuals | Decorative visual elements (fake window controls, bars without values, | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.4-unanchored-metric-deltas | Deltas without comparative baselines | judgment | J18 | 0/1 examples caught by regex |
| artifacts/3.3-artificial-headings | Artificial headings and dramatic slogans | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.5-subtitles-and-captions | Secondary subtitles beneath headings or explanatory captions under met | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/4-intro-narrative-before-data | Introductory narrative paragraphs between titles and primary data | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.7-density-limits | Exceeding structural density limits | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/emoji-badges | Emoji badges | regex | dropped | about UI and dashboard design, not prose |
| artifacts/4-cluttered-visual-styling | Gradients, neon accents, floating badge tags | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.6-non-semantic-color | Color used for decoration rather than state | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/4-text-overflow | Text overflow and layout clipping across breakpoints | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.10-duplicate-representations | Repetitive representations of the same data | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.2-request-repeated | Request repeated in banners, boxes, and buttons | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.9-hidden-bloat | Hiding excess copy in accordions or tabs | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/4-prose-where-structure-fits | Bullet lists and paragraphs where tables, charts, or metrics fit bette | judgment | dropped | about UI and dashboard design, not prose |
| artifacts/3.10-figures-do-not-sum | Component figures that do not sum to reported totals | judgment | J19 |  |

## KJ kjmagnan1s/anti-slop (MIT (LICENSE: 'Copyright (c) 2026 Kevin Magnan'); CREDITS.md notes Wikipedia-lineage material is CC BY-SA 4.0)

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| tier-1 | Tier 1 vocabulary (always replace) | wordlist | L:tapestry, L:landscape, S18 | 1/1 source examples caught |
| tier-2 | Tier 2 vocabulary (flag in clusters) | wordlist | lexicon + patterns | 41 of 42 words kept in lexicon, 1 covered by patterns |
| tier-3 | Tier 3 vocabulary (flag by density) | wordlist | lexicon + patterns | 11 of 19 words kept in lexicon, 4 covered by patterns |
| template-phrases | Template / slot-fill phrases | regex | S28 | 1/3 source examples caught |
| c1 | Significance / legacy inflation | judgment | I01, L:pivotal | 1/1 source examples caught |
| c2 | Notability name-dropping | judgment | A03 | 0/1 examples caught by regex |
| c3 | Superficial -ing analyses | regex | L:resonate | 1/1 source examples caught |
| c4 | Promotional / tourism-brochure prose | judgment | L:vibrant, I03, L:nestled | 1/1 source examples caught |
| c5 | Vague attributions / weasel words | regex | A01 | 3/3 source examples caught |
| c6 | Formulaic challenges sections | regex | S21 | 1/1 source examples caught |
| c7 | Copula avoidance | regex | W01 | 1/1 source examples caught |
| binary-contrast | Binary contrasts (the fatal family) / negative parallelism | regex | S01, S05, S04 | 3/3 source examples caught |
| tailing-negation | Tailing negation | regex | S09 | 1/1 source examples caught |
| c9 | Rule-of-three overuse | judgment | R03 | and measure.py triad_1000 |
| c10 | Synonym cycling (elegant variation) | judgment | J01 | 0/1 examples caught by regex |
| c11 | False ranges | judgment | J02 | 0/2 examples caught by regex |
| c12 | Novelty inflation | judgment | W06, W08 | 1/2 source examples caught |
| c13 | Emotional flatline (claiming the feeling) | judgment | V01 | 2/2 source examples caught |
| false-agency | False agency (inanimate things doing human verbs) | regex | V04 | 2/3 source examples caught |
| negative-listing | Negative listing | regex | S08 | 1/1 source examples caught |
| dramatic-fragmentation | Dramatic fragmentation | regex | R01 | 1/1 source examples caught |
| rhetorical-setups | Rhetorical setups | regex | S16 | 2/3 source examples caught |
| faux-insight | Faux-insight setups | regex | S12, W06, A02 | 3/3 source examples caught |
| colon-reveal | Colon reveal | regex | S14 | 2/2 source examples caught |
| narrator-distance | Narrator-from-a-distance | judgment | W06 | 1/2 source examples caught |
| passive-subjectless | Passive voice / subjectless fragments | judgment | V04 | 1/2 source examples caught |
| wh-openers | Wh- openers as a crutch | regex | S29 | 1/1 source examples caught |
| length-uniformity | Sentence- and paragraph-length uniformity (the metronome) | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| dense-prose | Dense prose | judgment | J17 |  |
| mannered-prose | Mannered prose (metaphor standing in for a statement) | judgment | J14 | 0/2 examples caught by regex |
| chatbot-artifacts | Chatbot artifacts | regex | C08, C01, W05 | 3/3 source examples caught |
| cutoff-disclaimers | Cutoff disclaimers | regex | C03 | 2/2 source examples caught |
| sycophancy | Sycophancy | regex | C02 | 2/2 source examples caught |
| validation-tails | Validation tails | regex | I11 | 3/3 source examples caught |
| acknowledgment-loops | Acknowledgment loops | regex | C09 | 1/2 source examples caught |
| confidence-adverbs | Confidence-calibration adverbs | wordlist | R04, W05 | 2/2 source examples caught |
| filler-phrases | Filler phrases | regex | X01, X02, L:the reality is | 3/3 source examples caught |
| excessive-hedging | Excessive hedging | regex | H01 | 1/1 source examples caught |
| generic-conclusions | Generic positive conclusions | regex | S23 | 3/3 source examples caught |
| fake-profound-kicker | Fake-profound kicker | judgment | W06 | 1/1 source examples caught |
| reasoning-chain | Reasoning-chain artifacts | regex | C07 | 3/3 source examples caught |
| signposting | Signposting and 'let's' openers | regex | S26, C01 | 3/3 source examples caught |
| em-dash | Em dashes | regex | P01 | kept as a note only: em dashes leaned human (fp 38/8) |
| bold-overuse | Boldface overuse | regex | F01 |  |
| inline-header-lists | Inline-header vertical lists | regex | J17 | 0/1 examples caught by regex |
| title-case-headings | Title case in headings | regex | F03 |  |
| emoji-headers | Emoji in headers | regex | J17 |  |
| curly-quotes | Curly quotes | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| excessive-bullets | Excessive bullet lists | judgment | J17 |  |
| fragmented-headers | Fragmented headers | judgment | J06 |  |
| portability | Portability test | judgment | J09 | and layer 4 (diagnose.py content questions) |
| sterile-prose | Sterile is also slop (voiceless, stanceless prose) | judgment | J12 |  |
| seam-monotony | Seam monotony / bolted-on transitions | judgment | J17 |  |
| anti-em-dash-displacement | Anti-em-dash displacement | judgment | P01 | kept as a note only: em dashes leaned human (fp 38/8); 0/1 examples caught by regex |
| concession-reflex | Concession reflex | regex | S30 | 1/1 source examples caught |
| second-order-uniformity | Second-order uniformity (consolidation: terminal beats, entry points,  | judgment | J04 | 0/1 examples caught by regex |
| closed-loop-narrative-economy | Closed-loop narrative / zero-residue argument | judgment | J10 | 0/1 examples caught by regex |
| rhetorical-figure-flourish | Performed literary figures (zeugma, chiasmus, withheld-name reveals) | judgment | J14 | 0/1 examples caught by regex |
| quietly-becoming | 'Quietly' as stealth-hype adverb | wordlist | lexicon + patterns | 0 of 4 words kept in lexicon, 2 covered by patterns |
| subtext-vacuum | Subtext vacuum (making the implicit explicit) | judgment | J07 |  |
| machine-reference-artifacts | Machine citation residue | regex | C05 | 2/2 source examples caught |
| markdown-residue | Markdown residue on non-markdown surfaces | regex | F07 |  |
| placeholder-residue | Placeholder residue | regex | C04 | 3/3 source examples caught |
| ai-native-pitch-vocab | AI-native pitch vocabulary | wordlist | partly | 0 of 4 words kept, 0 covered; the rest named by one list only |
| treadmill-paragraphs | Treadmill paragraphs | judgment | J09 | and layer 4 (diagnose.py content questions) |
| actorless-scene | Actorless scene (attendance asserted, not remembered) | judgment | J10 | 0/1 examples caught by regex |
| canonical-detail | Canonical detail (retrieved, not observed) | judgment | J10 | 0/3 examples caught by regex |
| scheduled-humility-beat | Scheduled humility beat (incl. self-verdict tag) | judgment | J16 | 0/3 examples caught by regex |
| contraction-register-mismatch | Contraction rate mismatched to register | judgment | J22 |  |
| anglo-weight-words | Anglo weight words and importance flags | wordlist | I07 | 3/3 source examples caught |
| register-discontinuity | Register discontinuity between sections | judgment | J22 |  |
| flat-syntactic-spine | Flat syntactic spine | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| named-entity-vacuum | Named-entity vacuum (numerically dense, nominally empty) | judgment | J10 | 0/1 examples caught by regex |
| performed-refusal | Performed refusal | regex | V05 | 1/1 source examples caught |
| one-job-per-paragraph | One job per paragraph (reconstructible outline) | judgment | J17 |  |
| discourse-vocabulary-bleed | AI-discourse vocabulary bleed | wordlist | W08 | 1/2 source examples caught |
| citation-integrity | Citation integrity (links and sources that do not resolve) | judgment | J20 |  |
| uniform-hedge-per-number | Uniform hedge per number | regex | H03 | 3/3 source examples caught |
| monotonic-recall-order | Monotonic recall order | judgment | J10 |  |
| reply-shaped-registers | Self-contained arc on a reply-shaped surface | judgment | J17 |  |
| forced-parable | Forced parable | judgment | J10 | 0/1 examples caught by regex |
| isolated-turn-paragraph | Isolated turn paragraph | judgment | J17 | 0/1 examples caught by regex |
| unsolicited-validation | Unsolicited validation | regex | I11 | 3/3 source examples caught |
| single-use-character | Single-use character | judgment | J10 | 0/1 examples caught by regex |
| de-bulleted-list | De-bulleted list (list with the bullets filed off) | judgment | J17 | 0/1 examples caught by regex |
| chimera-proper-noun | Chimera proper noun | judgment | J10 | 0/1 examples caught by regex |
| weight-assignment-phrases | Weight-assignment phrases | regex | I06, I08 | 3/3 source examples caught |
| sourcing-apparatus-in-copy | Sourcing apparatus in copy | judgment | J20 | 0/1 examples caught by regex |
| second-person-conditional-premise | Second-person conditional premise | regex | S32 | 2/3 source examples caught |
| stance-discharged-at-hook | Stance discharged at the hook | judgment | J12 | 0/1 examples caught by regex |
| quantity-means-implication | Quantity-means-implication frame | regex | not covered | judgment item with no regex form; see lessons.md |
| affect-vacuum | Affect vacuum | judgment | J12 |  |
| instrumentless-precision | Instrumentless precision | judgment | W06 | 1/1 source examples caught |
| on-page-derivation | On-page derivation of figures | regex | H03, W06 | 2/3 source examples caught |
| single-axis-humanization | Single-axis humanization (consolidation) | judgment | J21 | 0/2 examples caught by regex |

## MS misbahsy/anti-ai-slop (MIT (LICENSE: 'Copyright (c) 2026 anti-ai-slop contributors'; SKILL.md frontmatter also says MIT))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| W1 | Slop vocabulary | wordlist | L:robust, L:unlock, L:leverage | 1/1 source examples caught |
| W2 | Slop phrases | wordlist | L:at its core, S18, X01 | 3/3 source examples caught |
| W3 | Canned sentence opener | wordlist | R04, L:moreover | 3/3 source examples caught |
| W4 | Assistant voice | wordlist | C08, C02 | 3/3 source examples caught |
| W5 | Filler intensifier | wordlist | partly | 3 of 27 words kept, 4 covered; the rest named by one list only |
| W6 | Weasel attribution | wordlist | A01 | 1/1 source examples caught |
| W7 | Lazy extreme | wordlist | lexicon + patterns | 0 of 7 words kept in lexicon, 7 covered by patterns |
| S1 | Negative parallelism | regex | S01, S04, S03 | 3/3 source examples caught |
| S2 | Throat-clearing opener | regex | S13 | 3/3 source examples caught |
| S3 | Faux-insight setup | regex | W06, S12 | 3/3 source examples caught |
| S4 | Rhetorical setup | regex | S16 | 3/3 source examples caught |
| S5 | Colon reveal | regex | S14 | 2/2 source examples caught |
| S6 | Trailing -ing analysis | regex | I02, L:commitment to | 1/1 source examples caught |
| S7 | Importance puffery | regex | I01, L:pivotal | 1/1 source examples caught |
| S8 | Interpretive metadiscourse | regex | S27 | 3/3 source examples caught |
| S9 | Fake-strong verb | regex | W01 | 1/1 source examples caught |
| S10 | False agency | regex | V04 | 3/3 source examples caught |
| S11 | Dramatic fragmentation | regex | R01 | 1/1 source examples caught |
| S12 | Fake-profound kicker | regex | S24, I08 | 3/3 source examples caught |
| S13 | Summary-recap ending | regex | S22 | 3/3 source examples caught |
| S14 | Vague declarative | regex | I10 | 2/2 source examples caught |
| S15 | Hedge stacking | regex | H01 | 3/3 source examples caught |
| F1 | Em dash or en dash | regex | P01 | kept as a note only: em dashes leaned human (fp 38/8) |
| F2 | Emoji as structure | regex | J17 |  |
| F3 | Rule of three | regex | R03 | and measure.py triad_1000 |
| F4 | Promotional adjective stack | regex | I04, L:comprehensive | 2/2 source examples caught |
| W8 | Vague population | wordlist | A02, W06 | 3/3 source examples caught |
| S16 | Partition template | regex | S25 | 2/2 source examples caught |
| S17 | Stilted register | regex | W11 | 1/1 source examples caught |
| D1 | Contrastive tail | regex | R05 | 1/1 source examples caught |
| D2 | Rhetorical question density | regex | S17 |  |
| U1 | Invisible character | regex | C10 |  |
| SAN-TYPO | Typographic substitutions (sanitizer) | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| R1 | Metronomic rhythm | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| R2 | Stacked fragments | judgment | R02 | 0/1 examples caught by regex |
| F5 | Decorative bold | regex | F01 |  |
| F6 | Heading over a stub | judgment | J17 |  |
| F7 | Title Case heading | regex | F03 |  |
| synonym-cycling | Synonym cycling | judgment | J01 | 0/1 examples caught by regex |
| abstraction | Abstraction (portability test) | judgment | J09 | and layer 4 (diagnose.py content questions); 0/3 examples caught by regex |
| fabrication | Confident fabrication (invented specifics and connective tissue) | judgment | J10 | 0/3 examples caught by regex |
| meaning-drift | Meaning drift (dropped hedge, reversed or strengthened claim) | judgment | guard | guard.py checks hedges, negations, numbers, names; 0/1 examples caught by regex |
| hollowing | Hollowing out | judgment | J09 | and layer 4 (diagnose.py content questions) |
| framing-damage | Framing damage (stripping the diplomacy) | judgment | A02, S12 | 1/1 source examples caught |
| terminology-damage | Terminology damage | judgment | guard | guard.py checks hedges, negations, numbers, names |
| scrubbed-slop | Scrubbed slop (over-correction into flat uniform prose) | judgment | J21 | 0/1 examples caught by regex |
| paragraph-shape | Uniform paragraph shape | judgment | measure | paragraph uniformity (measure.py) and J05; 0/1 examples caught by regex |
| device-count | Repeated rhetorical device (template by count) | judgment | J04 |  |
| passive-dodge | Passive voice that dodges a known actor | judgment | J13 | and V04 for the surface forms |
| format-follows-content | Format does not follow content | judgment | J17 |  |
| no-contractions | Missing contractions | judgment | guard | guard.py warns when contractions disappear or appear in formal text |

## PG petergyang/no-ai-slop (MIT (Copyright (c) 2026 Peter Yang))

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| words/banned-outright | Words to cut: banned outright | wordlist | lexicon + patterns | 21 of 26 words kept in lexicon, 3 covered by patterns |
| words/often-empty-adverbs | Words to cut: often-empty adverbs | wordlist | lexicon + patterns | 4 of 11 words kept in lexicon, 2 covered by patterns |
| words/often-empty-phrases | Words to cut: often-empty phrases | wordlist | lexicon + patterns | 4 of 16 words kept in lexicon, 10 covered by patterns |
| patterns/binary-contrasts | Binary contrasts | regex | S04, S01, S02 | 3/3 source examples caught |
| patterns/throat-clearing-openers | Throat-clearing openers | wordlist | lexicon + patterns | 0 of 5 words kept in lexicon, 4 covered by patterns |
| patterns/faux-insight-setups | Faux-insight setups | wordlist | W06, S12 | 1/1 source examples caught |
| patterns/colon-reveals | Colon reveals | regex | S14 | 2/2 source examples caught |
| patterns/colon-sentence-case | Sentence case after a colon | regex | S14 |  |
| patterns/superficial-analysis | Superficial analysis (trailing -ing clauses) | regex | I02, L:commitment to | 1/1 source examples caught |
| patterns/importance-puffery | Importance puffery | wordlist | I01, L:pivotal | 1/1 source examples caught |
| patterns/interpretive-metadiscourse | Interpretive metadiscourse | wordlist | lexicon + patterns | 0 of 5 words kept in lexicon, 4 covered by patterns |
| patterns/weasel-attribution | Weasel attribution | wordlist | lexicon + patterns | 0 of 5 words kept in lexicon, 5 covered by patterns |
| patterns/fake-strong-verbs | Fake-strong verbs | judgment | W01 | 1/1 source examples caught |
| patterns/synonym-cycling | Synonym cycling | judgment | J01 | 0/1 examples caught by regex |
| patterns/negative-listing | Negative listing | regex | S08 | 1/1 source examples caught |
| patterns/dramatic-fragmentation | Dramatic fragmentation | regex | R01, R02, S24 | 2/2 source examples caught |
| patterns/robotic-rhythm | Robotic rhythm | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03 |
| patterns/rhetorical-setups | Rhetorical setups | regex | lexicon + patterns | 0 of 4 words kept in lexicon, 4 covered by patterns |
| patterns/fake-profound-kickers | Fake-profound kickers | judgment | S24 | 1/1 source examples caught |
| patterns/summary-recap-endings | Summary-recap endings | regex | partly | 0 of 3 words kept, 1 covered; the rest named by one list only |
| patterns/formatting-slop-emoji-headings | Formatting slop: emoji in headings | regex | J17 |  |
| patterns/formatting-slop-mid-sentence-bold | Formatting slop: bold sprinkled mid-sentence for emphasis | regex | F01 |  |
| patterns/formatting-slop-bullets-for-prose | Formatting slop: bullet lists where two sentences of prose would read  | judgment | J17 |  |
| patterns/formatting-slop-headers-over-tiny-sections | Formatting slop: headers over two-sentence sections | judgment | J17 |  |
| patterns/em-dashes | Em dashes | regex | lexicon + patterns | 0 of 1 words kept in lexicon, 1 covered by patterns |
| principles/portability-test | Portability test | judgment | J09 | and layer 4 (diagnose.py content questions) |
| principles/show-dont-tell | Telling the reader what to think (labeling a point important, surprisi | judgment | I01 | surface forms; the rest is judgment |
| principles/be-concrete-and-specific | Abstraction instead of concrete detail | judgment | J09 | and layer 4 (diagnose.py content questions); 0/1 examples caught by regex |
| principles/protect-the-specific-fact | Smoothing a useful detail into generic importance | judgment | W05 | 1/1 source examples caught |
| principles/make-verbs-do-the-work | Weak verb phrases | judgment | W02 | 2/2 source examples caught |
| principles/active-voice | Passive voice and inanimate subjects doing human verbs | judgment | V04 | 1/1 source examples caught |
| principles/empty-qualifiers | Empty qualifiers | judgment | H01 | stacked hedges; guard.py keeps hedge counts |
| principles/tangled-sentences | Hard-to-read prose: jargon, long sentences, abstract nouns, tangled st | judgment | J09 | and layer 4 (diagnose.py content questions) |

## SP sam-paech/slop-forensics (MIT)

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| essay-words | Over-represented words in LLM essays | wordlist | lexicon + patterns | 66 of 105 words kept in lexicon, 0 covered by patterns |
| essay-phrases | Repeated stock phrases in LLM essays | wordlist | I01, L:crucial, L:make informed decisions | 2/2 source examples caught |

## TS tseltze/ai_humanizer (MIT License, Copyright (c) 2025 Siqi Chen (LICENSE file, identical to blader's; no fork copyright line). SKILL.md frontmatter and README say MIT.)

| 번호 | 이름 | 종류 | 어디로 | 메모 |
|---|---|---|---|---|
| 1 | Undue Emphasis on Significance, Legacy, and Broader Trends | wordlist | I01, L:pivotal, I02 | 1/1 source examples caught |
| 2 | Undue Emphasis on Notability and Media Coverage | wordlist | A03 | 2/2 source examples caught |
| 3 | Superficial Analyses with -ing Endings | regex | I02, L:landscape | 1/1 source examples caught |
| 4 | Promotional and Advertisement-like Language | wordlist | W01, L:natural beauty, L:nestled | 1/1 source examples caught |
| 5 | Vague Attributions and Weasel Words | wordlist | I01, L:crucial, L:ecosystem | 1/1 source examples caught |
| 6 | Outline-like "Challenges and Future Prospects" Sections | wordlist | S21 | 1/1 source examples caught |
| 7 | Overused "AI Vocabulary" Words | wordlist | L:additionally, R04, L:testament | 2/2 source examples caught |
| 8 | Avoidance of "is"/"are" (Copula Avoidance) | wordlist | W01 | 1/1 source examples caught |
| 9 | Negative Parallelisms and Tailing Negations | regex | S01, S09 | 2/2 source examples caught |
| 10 | Rule of Three Overuse | judgment | L:innovation | 1/1 source examples caught |
| 11 | Elegant Variation (Synonym Cycling) | judgment | J01 | 0/1 examples caught by regex |
| 12 | False Ranges | judgment | L:journey | 1/1 source examples caught |
| 13 | Passive Voice and Subjectless Fragments | judgment | J13 | and V04 for the surface forms; 0/1 examples caught by regex |
| 14 | Em Dash Overuse | regex | P01 | 1/1 source examples caught |
| 15 | Overuse of Boldface | regex | F07, F01 | 1/1 source examples caught |
| 16 | Inline-Header Vertical Lists | regex | F02, F07, F01 | 2/2 source examples caught |
| 17 | Title Case in Headings | regex | F07, F03 | 1/1 source examples caught |
| 18 | Emojis | regex | F07, F01 | 2/2 source examples caught |
| 19 | Curly Quotation Marks | regex | dropped | not an AI sign: smart punctuation leans human (fp 13/1) |
| 20 | Collaborative Communication Artifacts | wordlist | C08, C01 | 1/1 source examples caught |
| 21 | Knowledge-Cutoff Disclaimers | wordlist | C03 | 1/1 source examples caught |
| 22 | Sycophantic/Servile Tone | wordlist | C02, C08, C01 | 1/1 source examples caught |
| 23 | Filler Phrases | wordlist | W02, X01 | 3/3 source examples caught |
| 24 | Excessive Hedging | judgment | H01 | 1/1 source examples caught |
| 25 | Generic Positive Conclusions | wordlist | S23, L:journey | 1/1 source examples caught |
| 26 | Hyphenated Word Pair Overuse | wordlist | W10 | 1/1 source examples caught |
| 27 | Persuasive Authority Tropes | wordlist | L:at its core, L:the real question is | 1/1 source examples caught |
| 28 | Signposting and Announcements | wordlist | S26 | 1/1 source examples caught |
| 29 | Fragmented Headers | judgment | F07 | 1/1 source examples caught |
| soul-1 | Every sentence is the same length and structure | judgment | measure | sentence-length uniformity (measure.py, fp 8/137) and J03; 0/1 examples caught by regex |
| soul-2 | No opinions, just neutral reporting | judgment | J12 | 0/1 examples caught by regex |
| soul-3 | No acknowledgment of uncertainty or mixed feelings | judgment | J12 | 0/1 examples caught by regex |
| soul-4 | No first-person perspective when appropriate | judgment | guard | guard.py warns when first person drops; restore it from the source only |
| soul-5 | No humor, no edge, no personality | judgment | J12 |  |
| soul-6 | Reads like a Wikipedia article or press release | judgment | J12 | 0/1 examples caught by regex |
