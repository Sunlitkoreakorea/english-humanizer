# 패턴 목록 (2층, 영어)

`scripts/catalog.py`에서 자동으로 만든 문서다. 고칠 때는 그 파일을 고치고 `python catalog.py --dump`를 돌린다.

출처 약자는 catalog.py 머리말과 NOTICE.md 에 있다. 약자 뒤의 번호는 그 목록 안의 번호다.
근거 칸의 'fp a/b'는 avoid-ai-writing 오탐 평가에서 사람 글 377편 중 a편, 기계 글 517편 중 b편에 걸렸다는 뜻이다.

기준 칸의 '문서 3, 문단 2'는 문서 전체에 3번 이상이거나 한 문단에 2번 이상이면 몰린 것으로 본다는 뜻이다. 800단어보다 긴 글에서는 '문서' 기준을 길이에 비례해 늘린다 (diagnose.py 길이 보정). '길이 보정 없음'이 붙은 패턴은 이미 긴 사람 글로 문턱을 정해서 늘리지 않는다.


## S Structure (contrast and setup frames)

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| S01 | "Not just X, it's Y" reveal | S1 | 바로 고침 | 1 | State Y directly. Drop the X you set up only to knock down. e.g. It isn't just a tool, it's a way of thinking. → The tool changed how we plan the week. 주의: Don't swap it for another frame ("rather than", a colon reveal) | named by 11 of 12 sources; fp unobserved | BL:1 AD:9 TS:9 HP KH KJ MS:S1 PG HD:4 JP CB W JP:pass4/negative-parallelisms(u) (some branches -> S49) GR(26) |
| S02 | "Isn't X. It's Y" plain contrast | S2 | 몰리면 고침 | 문서 2 | Keep one only if the contrast is real and someone actually holds X. Otherwise say Y | CB reports it only when a second frame is present | CB KJ MS:S1 HP KH |
| S03 | "not only X but (also) Y" | S3 | 몰리면 고침 | 문서 2 | Normal English once. When it repeats, write "X and Y" | the writer's own rule (style_check not_only, LOW) | AD:9 MS:S1 U |
| S04 | "The problem isn't X" / "It's not about X, it's about Y" | S2 | 바로 고침 | 1 | Name the real problem in the first sentence. e.g. The problem isn't the budget. It's trust. → The team doesn't trust the forecast. | observed | MS:S1 HP KH KJ HD:rule4/negative-parallelism(u) HP:structures/binary-contrasts(u) KH:structures/binary-contrasts(u) KJ:binary-contrast(u) MS:S1(u) (some branches -> S49) |
| S05 | "Not because X. Because Y" | S1 | 바로 고침 | 1 | Give the reason once | observed | KJ MS:S1 HP |
| S06 | Minimizer contrast ("rather than merely", "isn't simply") | S2 | 몰리면 고침 | 문서 2 | Drop the minimizer and the strawman | observed | CB GR W(26) |
| S07 | Negation chain ("No X. No Y. No Z.") | S1 | 바로 고침 | 1 | Say what it does have. One plain sentence. e.g. No setup. No config. No waiting. → It runs as soon as you install it. | fp unobserved | CB HP KH MS PG |
| S08 | Negative listing ("Not a X. Not a Y.", "Not always. Not perfectly.") | S1 | 바로 고침 | 1 | Say what it is, or give the one real limit | observed | KJ HP KH PG HD:rule4/negative-parallelism(u) HP:structures/hedging-as-reassurance(u) HP:structures/negative-listing(u) KH:structures/hedging-as-reassurance(u) KH:structures/negative-listing(u) |
| S09 | Tailing negation (", no guessing.") | S2 | 몰리면 고침 | 문서 2 | Fold into the sentence or cut | observed | KJ AD:9 BL:1 AD:9(u) BL:1(u) TS:9(u) |
| S10 | False concession ("While X is impressive, Y remains a challenge") | S2 | 바로 고침 | 1 | Name the actual strength and the actual problem | fp unobserved | CB KJ |
| S11 | "Less like X, more like Y" reframe | S2 | 바로 고침 | 1 | Say what it is like | observed | CB |
| S12 | Faux insight ("what most people miss", "nobody talks about") | S1 | 바로 고침 | 1 | Cut the setup and state the point. Don't claim others missed it | observed | MS:S3 KJ PG CB HP KH |
| S13 | Staged run-up ("Here's the thing", "The truth is", "Let me be clear") | S2 | 바로 고침 | 1 | Delete the run-up; start with the point. e.g. Here's the thing: most plans fail in week two. → Most plans fail in week two. 주의: "Look," and "So" openers are not flagged: jpeggdev recommends them, stop-slop bans them | observed | BL:4 MS:S2 HP KH PG JP BL:4(+) MS:S2(u) |
| S14 | Colon reveal ("The catch: ...") | S2 | 몰리면 고침 | 문서 2 | Write it as a normal sentence | observed | MS:S5 KJ PG PG:patterns/colon-reveals(u) |
| S15 | Question answered at once ("The result? ...") | S1 | 바로 고침 | 1 | State the answer as a sentence. e.g. The result? A 40% drop. → Errors dropped 40%. | observed | HP KH JP |
| S16 | Rhetorical setup ("Think about it.", "Sound familiar?", "But what does this mean for") | S1 | 바로 고침 | 1 | Cut it and say the point (제외 장르: docs) | observed | MS:S4 CB HP KH KJ PG BL:5 |
| S17 | Many rhetorical questions | S3 | 몰리면 고침 | 문서 4, 문단 3 | Turn most questions into statements (제외 장르: speech, social) | observed | MS:D2 CB |
| S18 | Formulaic opener ("In today's fast-paced world", "In an era where") | S1 | 바로 고침 | 1 | Start with the subject itself. e.g. In today's fast-paced digital world, teams need clear notes. → Teams need clear notes. | observed | CB JP KH MS:W2 AD BL:4 |
| S19 | Speculative opener ("Imagine a world where") | S1 | 바로 고침 | 1 | Describe the real case | observed | CB |
| S20 | Launch-copy intro ("Meet X, your new", "Enter X.") | S2 | 바로 고침 | 1 | Say what it is and what it does | observed | CB |
| S21 | "Despite challenges ... continues to thrive" / Challenges-and-prospects formula | S2 | 바로 고침 | 1 | Name the specific problem and what was done about it (제외 장르: paper, report) | observed | AD:6 TS:6 CB HD:10 JP KJ:c6 W CB:tier1:despite-challenges-thrive(u) HD:rule10/challenges-formula(u) JP:pass1/challenges-future-outlook-formula(u) |
| S22 | Summary-recap ending ("In conclusion", "To sum up") | S2 | 바로 고침 | 1 | End on the last real point. Don't restate (제외 장르: paper, report, docs, speech) | observed | MS:S13 PG CB JP |
| S23 | Generic upbeat closer ("The future looks bright", "only time will tell") | S1 | 바로 고침 | 1 | Cut it, or end with a concrete next step the text already contains | generic-conclusion fp 0/1 | CB KJ AD:25 TS:25 JP HD:10 BL:13 AD:25(u) TS:25(u) |
| S24 | Fake-profound kicker ("That's the whole point.", "The rest is details.") | S1 | 바로 고침 | 1 | Cut the kicker; the paragraph already made the point | observed | MS:S12 KJ PG BL:2 |
| S25 | Partition template ("That's only half the story") | S2 | 바로 고침 | 1 | Give both halves plainly | observed | MS:S16 |
| S26 | Signposting ("Let's dive in", "Let's break this down", "without further ado") | S2 | 바로 고침 | 1 | Cut the announcement and start (제외 장르: docs, speech, paper) | observed | CB KJ AD:28 TS:28 HP KH |
| S27 | Interpretive metadiscourse ("The key takeaway here is", "As you can see") | S2 | 몰리면 고침 | 문서 2 | Delete the frame, keep the content (제외 장르: report, paper, docs) | observed | MS:S8 PG HP KH |
| S28 | Template phrase ("a crucial step towards", "whether you're X or Y") | S2 | 바로 고침 | 1 | Replace the slot-fill with what actually happened | fp 0/2 | CB KJ CB KJ(+) KJ:template-phrases(u) |
| S29 | Wh- opener crutch ("What makes X special is") | S3 | 몰리면 고침 | 문서 2 | Start with the subject | observed | KJ HP KH |
| S30 | Concession reflex ("To be fair ... That said") | S2 | 바로 고침 | 1 | Keep one only when there is a real tradeoff | observed | KJ |
| S31 | Crowd contrast ("While everyone else was still debating") | S2 | 바로 고침 | 1 | Drop the invented crowd | observed | CB |
| S32 | Second-person premise ("If X is your thing") | S3 | 몰리면 고침 | 문서 2 | Address the reader directly or cut | observed | KJ KJ(+) |
| S33 | Analogy opener ("Think of X as a bouncer at a nightclub") | S3 | 몰리면 고침 | 문서 2 | Explain the thing itself; keep an analogy only if the reader needs it (제외 장르: speech) | observed | KH CB KJ KH:phrases/metaphorical-and-analogical-openers(u) |
| S34 | Aphorism formula ("X is the language of Y", "becomes a trap", "not a tool but a mirror") | S1 | 바로 고침 | 1 | Replace the saying with the specific claim it gestures at. Keep quotations and established idioms (time is money) | observed | BL:3 CB |
| S35 | Arguing with no one ("I'm not saying", "This isn't mainly about", "A tempting approach would be") | S2 | 바로 고침 | 1 | Remove the defense. If it holds a real claim, state the claim. Keep an objection the text attributes or answers in full | observed | BL:5 |
| S36 | Two-beat negation ("It didn't ask. It didn't wait.") | S2 | 몰리면 고침 | 문서 2 | Merge into one sentence that says what happened | CB negation-chain with two beats. Three or more beats are S07 | CB |
| S37 | "By the time X, I was Y" formula | S3 | 몰리면 고침 | 문서 2 | Say what happened in order | observed | HP KH HP:structures/formulaic-by-the-time(u) KH:structures/formulaic-by-the-time(u) |
| S38 | "X that isn't X" formula ("an apology that isn't an apology") | S2 | 바로 고침 | 1 | Say what it actually is | observed | HP KH |
| S39 | "What if ...?" opener | S3 | 몰리면 고침 | 문서 2 | State the idea instead of posing it | KJ rhetorical setups; ordinary English once | KJ |
| S40 | Standalone opener ("Honestly?", "Look,") | S2 | 바로 고침 | 1 | Remove the run-up and state the point. 'Honestly' or 'look' inside a casual sentence is ordinary 주의: Never add these openers to sound human (jpeggdev says to; this skill does not) | observed | BL:4 |
| S41 | Quantity-means-implication ("Nine hours means you can ...") | S3 | 몰리면 고침 | 문서 2 | Strip the 'means' clause if it only tells the reader how to feel about a number | KJ: per-document frequency tell; a single instance is ordinary prose | KJ |
| S42 | On-page arithmetic ("That's $110 each") | S3 | 몰리면 고침 | 문서 2 | Check the numbers, then show only the result. Keep the derivation when the reader must act on it (a cost split, a dose) | observed | KJ |
| S43 | Indirect negative description ("a fix that isn't working") | S3 | 심하게 몰릴 때만 | 문서 3 | Say it directly: "the fix is broken". Leave real restrictive clauses alone ("the door that isn't locked"). e.g. It was an apology that isn't an apology. → It was not an apology. | HP: any occurrence; kept to 3+ here because the bare form is everyday English | HP KH |
| S44 | Sentences opening with a Wh- word (What, When, Where, Which, Who, Why, How) | S3 | 심하게 몰릴 때만 | 문서 4, 문단 3 | Restructure the pile-up of Wh- openers. Real questions stay. e.g. What makes this hard is the timing. → The timing makes this hard. | HP: restructure any; shown only when 4+ per text (3 in a paragraph) since questions are normal | HP KH |
| S45 | Paragraph opening with "So" | S3 | 몰리면 고침 | 문서 2 | Start with the point instead of "So". e.g. So we tried again. → We tried again. | observed | HP KH |
| S46 | Loose contrast frame ("goes beyond", "less X, more Y", "more than just") | S3 | 몰리면 고침 | 문서 2 | State what it is. KJ allows at most one contrast frame per piece. e.g. This goes beyond a simple fix. → This fixes the root cause. | observed | KJ HD |
| S47 | Number followed by its own gloss ("The coverage of 61% describes how often...", "... This means") | S3 | 몰리면 고침 | 문서 3, 문단 2, 길이 보정 없음 | Give the number and its consequence in one sentence, or trust the reader. Keep a gloss only where the reader could not work it out. Leave figure and table call-outs alone. e.g. Recall rose to 0.84. This means the model missed fewer cases. → Recall rose to 0.84, so the model missed 30 fewer pedestrians. | UG (GPTZero reason); CY 'This means' tick; TY 'This shows/This means' openers. Not measured: human results sections also gloss, so only when 3+ per text (2 in a paragraph) | UG CY TY |
| S48 | Limitation paired with a remedy ("a larger sample would...", "future work could...") | S3 | 몰리면 고침 | 문서 3, 문단 2, 길이 보정 없음 | List only the limits that change how to read the result, most important first. Drop the stock remedy unless the writer plans it or it is not obvious. e.g. The sample is small; a larger sample would make the estimate more stable. Weather was dry; future work could test rain. → We tested 40 dry-weather frames. Rain is untested. | UG (GPTZero reason); W 'outline-like conclusions about challenges and future prospects'; CH: GPT-6.1 added 4.7 defensive propositions per 1,000 words vs 0.7 in the source drafts. Human limitation sections pair too, so only when 3+ per text (2 in a paragraph) | UG W CH:D2,D5 |
| S49 | Correlative contrast ("not only X but also Y", "not X, but Y") | S3 | 심하게 몰릴 때만 | 문서 4, 문단 3 | One of these is normal English. When they pile up, state the point directly. e.g. The tool not only saves time but also cuts cost, and it is not a toy, but a real product. → The tool saves time and cuts cost. People use it at work. | W 3.3.1-3.3.2 lists them as negative parallelisms; TY cites a Washington Post count of 'not just X, but Y' in 6% of ChatGPT chats. Moved from S01 (fix) on 2026-12-06: 8 of 10 human essays and 5 of 118 human abstracts used one | JP:pass4(u) W TY |

## R Rhythm

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| R01 | Dramatic fragment ("Period.", "Full stop.", "That's it. That's the whole thing.") | S1 | 바로 고침 | 1 | Join it to the sentence before or cut it | observed | MS:S11 BL:2 HP KH KJ PG |
| R02 | Staccato run (three very short sentences in a row) | S2 | 바로 고침 | 1 | Join into one sentence. e.g. Fast. Cheap. Reliable. → It is fast and cheap, and it is reliable. 주의: Don't replace it with an "X, Y, and Z" triad | observed | HP KH MS:R2 BL:2 PG HP:structures/dramatic-fragmentation(u) KH:structures/dramatic-fragmentation(u) PG:patterns/dramatic-fragmentation(u) |
| R03 | "X, Y, and Z" triads | S3 | 몰리면 고침 | 문서 4, 문단 2 | Keep the item that matters, or use two | observed | BL:6 AD:10 HP KH MS:F3 JP HD:5 CB |
| R04 | Sentence-initial transitions (Moreover, Furthermore, Additionally) | S2 | 몰리면 고침 | 문서 4, 문단 3 | Delete when the next sentence follows anyway; use "so" or "because" when it is a reason | transition fp 23/29: no separation alone; flag only pile-ups; W (2026): transition words in isolation are 'not a strong tell'. At 3/2 the pattern marked 12 of 39 human medical discussions and 7 of 118 abstracts; at 4/3, 6 and 1. The AI sample is still caught | CB JP KH MS:W3 U GR(26) |
| R05 | Contrastive tails ("rather than", "instead of") piling up | S3 | 몰리면 고침 | 문서 4, 문단 2 | Say what it is; drop most of the contrasts | observed | MS:D1 |

## W Word choice

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| W01 | Copula avoidance ("serves as", "stands as", "boasts") | S2 | 몰리면 고침 | 문서 2 | Use is, are, has. e.g. The library serves as a hub for the town. → The library is the town's hub. (제외 장르: docs) | tier1-clarity fp 25/40 | BL:18 AD:8 TS:8 CB KJ:c7 MS:S9 HD:8 JP JP:pass2/significance-inflation(u) KJ:c7(u) |
| W02 | Wordy phrase ("due to the fact that", "in order to", "has the ability to") | S3 | 몰리면 고침 | 문서 3 | because, to, can, if, about, many, decided | observed | CB MS:S9 HP KH U |
| W03 | "Real/actual" inflation ("real impact", "actual value") | S2 | 몰리면 고침 | 문서 2 | Drop real/actual, or give the number | observed | CB CB(+) |
| W04 | Hollow intensifiers (genuinely, truly, quite frankly) | S3 | 심하게 몰릴 때만 | 문서 3 | Cut most of them | fp 12/13: no separation; only a pile-up matters | CB MS:W5 HP KH PG MS:W5(u) |
| W05 | Confidence adverbs (interestingly, importantly, undoubtedly) | S3 | 심하게 몰릴 때만 | 문서 3 | Let the content show it is interesting | fp 5/0: leans human; only 3+ matter | CB KJ JP:pass6/hedging(u) |
| W06 | Lazy extremes (everyone, nobody, always, never) | S3 | 심하게 몰릴 때만 | 문단 3 | Keep the true ones; scope the rest ("most of my classmates") 주의: Narrowing "always" to "often" is fine; don't flip a claim | observed | MS:W7 HP KH |
| W07 | "deeply" collocations (deeply rooted, deeply personal) | S2 | 몰리면 고침 | 문서 2 | Cut "deeply" or show why | observed | CB |
| W08 | AI-discourse words (load-bearing, failure mode, guardrails, surface area) | S2 | 몰리면 고침 | 문서 2 | Use the plain word the reader's field uses (제외 장르: docs, paper) | KJ: 'would a plumber say it?' test | KJ CB KJ(+) |
| W09 | "Quietly" as hype ("quietly reshaping") | S2 | 바로 고침 | 1 | Say what changed and for whom | observed | KJ KJ(+) |
| W10 | Stock hyphenated compounds (data-driven, cross-functional, best-in-class) | S3 | 몰리면 고침 | 문서 3 | Keep the ones that carry meaning; cut the decorative ones | observed | BL:10 AD:26 TS:26 CB |
| W11 | Stilted register ("proves insufficient", "leaves much to be desired") | S3 | 몰리면 고침 | 문서 2 | Say it plainly ("didn't work") | observed | MS:S17 |
| W12 | Unnecessary hyphen ("code-base", "in real-time", "works out-of-the-box") | S3 | 바로 고침 | 1 | Remove the hyphen or close the compound (codebase, in real time). Keep it before a noun: real-time analytics | CB: zero authorship weight; a spelling fix | CB CB:unnecessary-hyphenation:attributive(u) CB:unnecessary-hyphenation:open(u) |

## I Inflation and puffery

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| I01 | Significance inflation ("pivotal moment", "plays a crucial role", "testament to") | S1 | 바로 고침 | 1 | Say what it did, with a number or example if the text has one. e.g. The festival plays a pivotal role in the town's identity. → The festival brings in most of the town's summer visitors. 주의: Do not invent the missing fact. If the sentence only works with a detail you don't have, ask | observed | BL:13 AD:1 TS:1 CB MS:S7 HD:2 JP KH PG W AD:1(u) BL:13(u) HD:rule2/fake-significance(u) TS:1(u) |
| I02 | Trailing -ing significance (", highlighting its commitment to") | S1 | 몰리면 고침 | 문서 2 | Cut the tail, or make it its own sentence with a real claim. e.g. The city added bike lanes, highlighting its commitment to sustainability. → The city added 12 km of bike lanes. | observed | BL:15 AD:3 TS:3 CB MS:S6 KJ:c3 PG HD:3 JP W JP(+) AD:3(u) BL:15(u) CB:trailing-significance-participle(u) JP:pass2/significance-inflation(u) TS:3(u) |
| I03 | Brochure language ("nestled in", "in the heart of", "breathtaking") | S2 | 바로 고침 | 1 | Describe one concrete thing instead | observed | AD:4 TS:4 BL:16 HD:7 JP KJ:c4 W |
| I04 | Promotional adjective stack ("powerful and intuitive") | S2 | 바로 고침 | 1 | Keep one adjective, or show the feature | observed | MS:F4 KH |
| I05 | Tradeoff-free promise ("without sacrificing quality") | S2 | 바로 고침 | 1 | Name the real cost or cut the promise | observed | CB |
| I06 | Weight assignment ("Let that sink in", "Read that again", "That's not nothing") | S1 | 바로 고침 | 1 | Cut it; the reader decides what matters | KJ's wider list ("you already know", "do the work") left out: ordinary English | KJ CB PG CZ SL(26) |
| I07 | "This matters" / "Why X matters" | S2 | 몰리면 고침 | 문서 2 | Show the consequence instead of announcing importance | observed | KJ CB PG HP KH GR(26) |
| I08 | Performed insight ("sit with that", "the real story here is") | S2 | 바로 고침 | 1 | State the insight | observed | CB CB(+) |
| I09 | Social call-to-action closer ("This one's worth your time", "Thoughts?") | S1 | 바로 고침 | 1 | End on the content | observed | CB |
| I10 | Vague declarative ("The implications are significant", "The results speak for themselves") | S1 | 바로 고침 | 1 | Say what the implication or result is 주의: Do not invent the missing fact. If the sentence only works with a detail you don't have, ask | observed | MS:S14 HP KH |
| I11 | Validation lines ("you're not alone", "this one hits") | S2 | 바로 고침 | 1 | Cut, unless the reader asked for reassurance | observed | KJ |
| I12 | Dev-blog boilerplate ("it just works", "zero-config", "sane defaults") | S3 | 몰리면 고침 | 문서 2 | Say what the default is (제외 장르: docs) | observed | CB |
| I13 | "Poised to" future hype | S2 | 바로 고침 | 1 | State what is planned and when | observed | CB KJ KH |
| I14 | Vague association ("associated with", "in connection with") | S2 | 질문 | 1 | Name the relationship (founded, conducts, was part of). If the writer does not know it, keep the vague wording (제외 장르: report, paper, docs) | BL. Science and reports use 'associated with' for correlation, so formal genres are exempt | BL:14 BL:14(u) |
| I15 | Vague benefit with no number ("reduced friction", "improved efficiency") | S3 | 몰리면 고침 | 문서 2 | Give the measured change (load time, minutes, error rate) or cut (제외 장르: report, paper, docs) | observed | KH |
| I16 | Trade-off denial ("without sacrificing", "without losing", "without requiring") | S3 | 몰리면 고침 | 문서 2, 길이 보정 없음 | Say what the cost is, or cut the claim. e.g. The tool runs fast without sacrificing detail. → The tool runs fast; small text gets blurry. | GR: 'without requiring' 70x (GPT-6 Astra), 'without losing' 5-22x, 'without sacrificing' 4-8x, 'without compromising' 2.6-5x | GR |

## H Hedging

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| H01 | Stacked hedges ("could potentially", "may possibly") | S1 | 바로 고침 | 1 | Keep exactly one hedge. e.g. This could potentially reduce costs. → This could reduce costs. 주의: Keep one hedge. Deleting both makes the claim stronger, and guard.py will fail | hedge-stack fp 3/4 | BL:9 CB MS:S15 KJ JP AD:24 KJ:excessive-hedging(u) |
| H02 | Parenthetical hedge ("(and increasingly, ...)", "(or more precisely ...)") | S2 | 몰리면 고침 | 문서 2 | Fold into the sentence or cut | observed | CB CB(+) |
| H03 | Same approximator on every number (about, roughly, around) | S3 | 몰리면 고침 | 문서 4 | Use exact numbers where you have them; leave one approximator where it is true 주의: Never replace an approximate number with an exact one you don't have | observed | KJ |
| H04 | Corrective disclaimer ("should be treated as X rather than Y", "does not establish") | S2 | 몰리면 고침 | 문서 2, 문단 2, 길이 보정 없음 | Cut the disclaimer if the evidence never suggested the stronger claim. If a limit is real, state the scope once, as a plain fact ("We tested two rooms."), not as a warning about how to read the result. e.g. The survey does not establish that the policy caused the drop. The figure should be treated as an estimate rather than a measurement. → The survey shows the drop, not its cause. The figure is an estimate. | W: these phrasings were rare before mid-2026 (around GPT-5.6); GR: GPT-6 Astra 'does not establish' 275x vs Opus 5.5, corrective framing 12x human; LI: GPT-5.4+ add not-shown statements, Claude near 0 | W GR LI CH:D1 |
| H05 | Defensive scope and doubt qualifiers ("a possible source of", "would also need to") | S3 | 몰리면 고침 | 문서 4, 문단 3, 길이 보정 없음 | Keep a qualifier only where the data really are uncertain. Say the limit once where it applies; do not attach a condition to every claim. e.g. Because we tested only one site, the result may not hold elsewhere, and weather was a possible source of error. → We tested one site, in dry weather. | LI: GPT-6 Astra adds ungrounded qualifications to 40-60%+ of result paragraphs, authors' originals 0-0.38 per 100 words; human papers hedge too, so only when 4+ per text (3 in a paragraph) | LI CH:D2-D4 UG |

## A Authority

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| A01 | Vague attribution ("experts say", "studies show") | S1 | 질문 | 1 | Ask for the real source, or cut the claim 주의: Never invent a source, author, year or statistic | fp 1/0 | BL:17 AD:5 TS:5 CB MS:W6 KJ:c5 HD:9 JP PG W AD:5(u) BL:17(u) HD:rule9/weasel-attribution(u) JP:pass6/vague-attributions(u) KJ:c5(u) TS:5(u) |
| A02 | Vague population ("most people", "we all know") | S2 | 몰리면 고침 | 문서 2 | Name who, or cut | observed | MS:W8 |
| A03 | Notability padding ("independent coverage", "active social media presence") | S2 | 바로 고침 | 1 | Cite one real outlet or cut | observed | AD:2 TS:2 HD:9 W HD:rule9/active-social-media-presence(u) |

## C Chatbot residue

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| C01 | Chatbot artifact ("I hope this helps", "Certainly!", "Great question!") | S1 | 바로 고침 | 1 | Delete | chatbot fp 0/6 (machine only). 'feel free to reach out' and 'let me know if' moved to C08 (normal in email) | BL:22 AD:20 TS:20 CB KJ MS:W4 JP W |
| C02 | Sycophancy ("Great question", "You're absolutely right") | S1 | 바로 고침 | 1 | Delete | observed | AD:22 TS:22 BL:22 CB KJ JP |
| C03 | Knowledge-cutoff or source-availability disclaimer ("As of my last update", "not widely documented") | S1 | 바로 고침 | 1 | Delete; if a date or a gap in the record matters, ask the writer | observed | BL:23 AD:21 TS:21 CB KJ JP BL:23(+) AD:21(u) BL:23(u) TS:21(u) |
| C04 | Unfilled placeholder ("[Your Name]", "[Insert ...]") | S1 | 질문 | 1 | Ask the writer for the value | observed | CB KJ |
| C05 | Citation markup leak (oaicite, turn0search1, [attached_file:1]) | S1 | 바로 고침 | 1 | Delete; ask for the real citation | observed | CB KJ HD HD:rule12/copy-paste-artifacts(u) |
| C06 | AI tool URL parameter (utm_source=chatgpt.com) | S1 | 바로 고침 | 1 | Remove the parameter, keep the link | observed | CB KJ CB(+) |
| C07 | Reasoning-chain residue ("Let me think step by step", "Breaking this down") | S1 | 바로 고침 | 1 | Delete | observed | CB KJ |
| C08 | Assistant voice ("I hope this email finds you well", "Feel free to reach out") | S2 | 바로 고침 | 1 | Cut, or write the greeting you would actually use (제외 장르: email, cover-letter) | normal courtesy in real emails and letters, so those genres are exempt | MS:W4 CB AD HD |
| C09 | Acknowledgment loop ("To answer your question", "You're asking about") | S2 | 바로 고침 | 1 | Delete and answer | observed | KJ CB |
| C10 | Invisible characters (zero-width space, soft hyphen, direction marks) | S1 | 바로 고침 | 1 | Remove | normalization-flag fp 4/0; harmless to remove either way | CB MS:U1 |
| C11 | Look-alike letters (Greek or Cyrillic inside a Latin word) | S1 | 바로 고침 | 1 | Retype the word in plain Latin letters | CB normalization flag: a bypass trick, not a writing habit; flagged so it gets fixed | CB |
| C12 | Chat offer or hand-off ("Would you like...", "Let me know", "Here is a...") | S2 | 몰리면 고침 | 문서 2 | Cut offers and hand-offs that belong to a chat window. A real email may keep one "let me know". e.g. Would you like me to draft the email? → The draft is attached. (제외 장르: email) | AD: counted toward a per-100-words density score; here 2+ per text | AD:20 TS:20 BL:22 |
| C13 | Numbered reasoning steps as monologue ("Step 1:", "Let me think step by step") | S2 | 질문 | 1 | State the conclusion, then the evidence. Real instructions keep their steps. e.g. Step 1: identify the problem. → The problem is the login flow. (제외 장르: docs, report, paper) | observed | KJ |

## F Formatting

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| F01 | Bold everywhere | S2 | 서식 정리 | 문서 4 | Keep at most one bold phrase per section, or none | CB: more than 3 per text | BL:19 AD:15 TS:15 CB HD MS:F5 JP KJ PG |
| F02 | Inline-header list ("- **Label:** text") | S2 | 서식 정리 | 문서 3 | Write the items as sentences, or a plain list | observed | AD:16 TS:16 CB HD JP KJ |
| F03 | Title Case Headings | S3 | 서식 정리 | 문서 2 | Sentence case for headings (제외 장르: paper) | fp 0/3 | AD:17 TS:17 CB HD JP KJ MS:F7 |
| F04 | Emoji in headings or as bullets | S2 | 서식 정리 | 문서 1 | Remove (제외 장르: social) | observed | AD:18 TS:18 CB HD MS:F2 KH JP KJ PG AD:18(u) BL:20(u) TS:18(u) |
| F05 | Horizontal rules between sections | S3 | 서식 정리 | 문서 3 | Remove; headings already separate sections | observed | HD KH |
| F06 | Hashtag stuffing (6 or more) | S2 | 서식 정리 | 문서 6 | Keep two or three | observed | CB |
| F07 | Markdown in a plain-text message (email, letter, post) | S2 | 서식 정리 | 문서 1 | Remove the markup; it shows as literal symbols (제외 장르: essay, blog, report, paper, docs) | observed | KJ CB KJ:markdown-residue(u) |
| F08 | Stock section headings ("Key Takeaways", "Final Thoughts", "Why It Matters") | S3 | 서식 정리 | 문서 2 | Use headings that name this text's content (제외 장르: report, paper, docs) | observed | CB JP |
| F09 | Heading written for effect ("The decision, on one screen") | S3 | 서식 정리 | 문서 1 | Name what the section holds (How the six options compare) | observed | BL:20 |
| F10 | List label repeated in its text ("Performance: performance improved") | S2 | 서식 정리 | 문서 1 | Drop the label or write the item as a sentence | observed | KJ CB |
| F11 | Hard-wrapped prose (line breaks inside sentences) | S3 | 서식 정리 | 문서 1 | Join the lines; let the reader's screen wrap them (제외 장르: report, paper, docs) | CB: only where newlines show literally (email, chat, social) | CB |
| F12 | Lowercase after a colon | S3 | 심하게 몰릴 때만 | 문서 4 | PG prefers sentence case after a colon. Style choice, not an AI sign alone. e.g. The answer: we wait. → The answer is to wait. | PG: style preference; shown only when 4+ per text | PG |

## P Punctuation

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| P01 | Em dash (any one) | S1 | 바로 고침 | 1 | Remove it. Rewrite the sentence with a comma, a period or parentheses, or split it in two 주의: Don't turn every dash into a colon. A colon in each spot is its own tell (KJ anti-em-dash displacement) | Writer's rule (2026-12-03): every em dash counts as an AI sign and is removed. This overrides the fp study (38/8, more em dashes in human docs). Dashes inside quotations stay | BL:8 AD:14 TS:14 CB HP KH MS:F1 PG HD JP KJ U KH:structures/connecting-dashes(u) |
| P02 | Curly quotation marks | S3 | 서식 정리 | 문서 1 | Use straight quotes if the destination expects them. Curly apostrophes inside words are left alone | fp 13/1: smart punctuation leaned HUMAN in the false-positive study. Merged at the user's request; treat as formatting only | BL:21 AD:19 TS:19 HD JP KJ MS CB |

## V Voice

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| V01 | Stock reaction ("What surprised me most", "What struck me was") | S2 | 몰리면 고침 | 문서 2 | Say the surprising thing; let it carry the feeling 주의: Don't invent a feeling the writer didn't report | observed | CB KJ:c13 |
| V02 | Lingering attention ("I keep coming back to", "I can't stop thinking about") | S2 | 바로 고침 | 1 | Say what the point is | fp 0/1 | CB |
| V03 | Fake-casual props (*checks notes*, chef's kiss, *nods*) | S1 | 바로 고침 | 1 | Remove 주의: Never add these to make text sound human | observed | CB HD |
| V04 | False agency ("the data tells us", "the market rewards", "mistakes were made") | S2 | 몰리면 고침 | 문서 2 | Name who decided or did it, if the text says 주의: Do not invent the missing fact. If the sentence only works with a detail you don't have, ask | observed | MS:S10 KJ HP KH PG KJ(+) KJ:false-agency(u) MS:S10(u) |
| V05 | Performed refusal or candor ("I could tell you X, but", "this is where I'm supposed to say") | S2 | 바로 고침 | 1 | Just say it | observed | KJ CB |
| V06 | "hits different" | S2 | 바로 고침 | 1 | Say how it affected you | observed | CB KJ |

## X Filler

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| X01 | Filler ("It is important to note that", "It's worth noting") | S1 | 바로 고침 | 1 | Delete the frame and keep what follows. e.g. It is important to note that the survey was voluntary. → The survey was voluntary. | filler fp 9/44: separates (doc lift 3.57) | AD:23 TS:23 CB HP KH JP KJ MS:W2 U AD:23(u) JP:pass6/filler-phrases(u) TS:23(u) |
| X02 | Soft filler ("in terms of", "when it comes to", "at the end of the day") | S3 | 몰리면 고침 | 문서 2 | Cut or say it directly | observed | CB HP KH JP MS:W3 U |
| X03 | Reader steering ("Here's what's interesting", "What's fascinating is") | S2 | 바로 고침 | 1 | Delete the frame | observed | CB HP KH PG |
| X04 | Vague endorsement ("worth exploring", "worth a look") | S3 | 몰리면 고침 | 문서 2 | Say why | observed | CB |
| X05 | Boilerplate phrases ("the intersection of", "long-term success") | S3 | 몰리면 고침 | 문서 3 | Name the specific thing | observed | CB KH CB:tier3-phrase(u) CB:tier3-phrase-cluster(u) HD:rule2/fake-significance(u) |
| X06 | "The question of whether" | S3 | 몰리면 고침 | 문서 2 | Ask the question or answer it | KJ acknowledgment loops; ordinary English once | KJ |

## J 읽어야 아는 것 (정규식 없음, 먼저 훑는 요약)

진단 스크립트가 못 찾는다. 아래 26개는 자주 나오는 것만 줄인 요약이다. 원본 규칙 전체(JR 번호)는 `references/judgment-rules.md`에 있고, 진단 뒤에 그 파일을 처음부터 끝까지 읽는다.

| 번호 | 이름 | 확인 방법 | 전체 규칙 | 출처 |
|---|---|---|---|---|
| J01 | Synonym cycling | The same thing gets a new name each time (the city, the metropolis, the urban center). Pick one name. | JR107 | AD:11 TS:11 CB HD JP KJ MS PG |
| J02 | False range | "From X to Y" where X and Y are not on one scale (from small startups to global brands). | JR049 | AD:12 TS:12 CB JP KJ |
| J03 | Every sentence the same length and shape | Read three sentences aloud. If they share one cadence, vary them. | JR027 | AD TS HP KH JP MS PG CB |
| J04 | Every paragraph ends on a punchline | Closing kicker in each paragraph. Keep at most one. | JR026, JR014 | HP KH KJ |
| J05 | Uniform paragraph shape | Every paragraph is topic sentence, three supports, takeaway. Break the mold where content allows. | JR039, JR013 | MS JP KJ AD |
| J06 | Heading repeated in the first sentence | The first line restates the heading. Start with new information. | JR005 | BL:24 AD:29 TS:29 CB KJ |
| J07 | Re-explaining what the reader knows | Background the reader already has. Cut. | JR056 | BL:26 |
| J08 | Writing about the document | "This essay will explore". Talk about the subject, not the essay. | JR064 | BL:25 MS:S8 |
| J09 | Portability test | Could this paragraph appear unchanged in a different essay on a different topic? Then it says nothing specific. Ask the writer. | JR055 | PG KJ MS |
| J10 | Canonical or chimera detail | A detail that sounds retrieved, not seen (the smell of old books), or a proper noun that blends two real ones. Ask whether it is true. | JR042, JR043 | KJ |
| J11 | Instrumentless precision | Exact figures nobody could have measured (exactly 47 minutes of focus). Ask for the source. | JR052 | KJ MS |
| J12 | Too balanced, too positive | Every point gets a counterpoint and everything ends well. Let the writer's real opinion stand. | JR096, JR097 | JP AD:soul TS:soul |
| J13 | Passive voice hiding a known actor | "The decision was made" when the text knows who made it. Name them. | JR016 | BL:11 AD:13 HP KH MS PG |
| J14 | Mannered prose | A metaphor stands in for a plain claim. Say the claim. | JR105 | CB KJ KH |
| J15 | Invented labels | A coined term ("the clarity gap") that is never defined. Define it or drop it. | JR103 | CB |
| J16 | Scheduled humility beat | A dutiful "I'm still learning" in every section. Keep one if true. | JR019 | KJ |
| J17 | Format does not follow content | Bullets for an argument, headers over two-sentence sections, a list with the bullets filed off. | JR118, JR120, JR002 | MS PG KJ CB |
| J18 | Deltas without a baseline | "Up 40%" with no from-what. Ask for the baseline. | JR047 | KH KJ |
| J19 | Numbers that don't add up | Parts that do not sum to the stated total. Check, don't fix silently. | JR045 | KH |
| J20 | Citation integrity | Links that don't resolve, invalid DOIs, a pile of sources for one plain claim. | JR074 | HD KJ |
| J21 | Over-correction | After editing, prose that is flat, voiceless and evenly paced (scrubbed slop). Restore the writer's quirks. | JR035 | MS KJ CB |
| J22 | Register drift | One section casual, the next formal. Keep the writer's register throughout. | JR090 | KJ |
| J23 | Every claim qualified | Most claims carry a condition, doubt or 'should be treated as' disclaimer the data do not call for. Keep real limits, once. | JR136, JR137 | UG LI CH W GR |
| J24 | Number then its gloss | Each number is followed by a sentence saying what it means. Join them or trust the reader. | JR138 | UG CY TY |
| J25 | A remedy for every limitation | Limits listed evenly, each with 'a larger sample would' or 'future work could'. Keep the ones that matter, most important first. | JR139 | UG W CH |
| J26 | No rough edges | No aside, contraction, question, fragment or writer-only detail anywhere. Ask for a real detail; never add errors. | JR140 | UG GR R CY |
