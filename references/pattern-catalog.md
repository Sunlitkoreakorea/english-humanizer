# 패턴 목록 (2층, 영어)

`scripts/catalog.py`에서 자동으로 만든 문서다. 고칠 때는 그 파일을 고치고 `python catalog.py --dump`를 돌린다.

출처 약자는 catalog.py 머리말과 NOTICE.md 에 있다. 약자 뒤의 번호는 그 목록 안의 번호다.
근거 칸의 'fp a/b'는 avoid-ai-writing 오탐 평가에서 사람 글 377편 중 a편, 기계 글 517편 중 b편에 걸렸다는 뜻이다.

기준 칸의 '문서 3, 문단 2'는 문서 전체에 3번 이상이거나 한 문단에 2번 이상이면 몰린 것으로 본다는 뜻이다.


## S Structure (contrast and setup frames)

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| S01 | "Not just X, it's Y" reveal | S1 | 바로 고침 | 1 | State Y directly. Drop the X you set up only to knock down. e.g. It isn't just a tool, it's a way of thinking. → The tool changed how we plan the week. 주의: Don't swap it for another frame ("rather than", a colon reveal) | named by 11 of 12 sources; fp unobserved | BL:1 AD:9 TS:9 HP KH KJ MS:S1 PG HD:4 JP CB W |
| S02 | "Isn't X. It's Y" plain contrast | S2 | 몰리면 고침 | 문서 2 | Keep one only if the contrast is real and someone actually holds X. Otherwise say Y | CB reports it only when a second frame is present | CB KJ MS:S1 HP KH |
| S03 | "not only X but (also) Y" | S3 | 몰리면 고침 | 문서 2 | Normal English once. When it repeats, write "X and Y" | the writer's own rule (style_check not_only, LOW) | AD:9 MS:S1 U |
| S04 | "The problem isn't X" / "It's not about X, it's about Y" | S2 | 바로 고침 | 1 | Name the real problem in the first sentence. e.g. The problem isn't the budget. It's trust. → The team doesn't trust the forecast. | observed | MS:S1 HP KH KJ |
| S05 | "Not because X. Because Y" | S1 | 바로 고침 | 1 | Give the reason once | observed | KJ MS:S1 HP |
| S06 | Minimizer contrast ("rather than merely", "isn't simply") | S2 | 몰리면 고침 | 문서 2 | Drop the minimizer and the strawman | observed | CB |
| S07 | Negation chain ("No X. No Y. No Z.") | S1 | 바로 고침 | 1 | Say what it does have. One plain sentence. e.g. No setup. No config. No waiting. → It runs as soon as you install it. | fp unobserved | CB HP KH MS PG |
| S08 | Negative listing ("Not a X. Not a Y.", "Not always. Not perfectly.") | S1 | 바로 고침 | 1 | Say what it is, or give the one real limit | observed | KJ HP KH PG |
| S09 | Tailing negation (", no guessing.") | S2 | 몰리면 고침 | 문서 2 | Fold into the sentence or cut | observed | KJ AD:9 BL:1 |
| S10 | False concession ("While X is impressive, Y remains a challenge") | S2 | 바로 고침 | 1 | Name the actual strength and the actual problem | fp unobserved | CB KJ |
| S11 | "Less like X, more like Y" reframe | S2 | 바로 고침 | 1 | Say what it is like | observed | CB |
| S12 | Faux insight ("what most people miss", "nobody talks about") | S1 | 바로 고침 | 1 | Cut the setup and state the point. Don't claim others missed it | observed | MS:S3 KJ PG CB HP KH |
| S13 | Staged run-up ("Here's the thing", "The truth is", "Let me be clear") | S2 | 바로 고침 | 1 | Delete the run-up; start with the point. e.g. Here's the thing: most plans fail in week two. → Most plans fail in week two. 주의: "Look," and "So" openers are not flagged: jpeggdev recommends them, stop-slop bans them | observed | BL:4 MS:S2 HP KH PG JP |
| S14 | Colon reveal ("The catch: ...") | S2 | 몰리면 고침 | 문서 2 | Write it as a normal sentence | observed | MS:S5 KJ PG |
| S15 | Question answered at once ("The result? ...") | S1 | 바로 고침 | 1 | State the answer as a sentence. e.g. The result? A 40% drop. → Errors dropped 40%. | observed | HP KH JP |
| S16 | Rhetorical setup ("Think about it.", "Sound familiar?", "But what does this mean for") | S1 | 바로 고침 | 1 | Cut it and say the point (제외 장르: docs) | observed | MS:S4 CB HP KH KJ PG BL:5 |
| S17 | Many rhetorical questions | S3 | 몰리면 고침 | 문서 4, 문단 3 | Turn most questions into statements (제외 장르: speech, social) | observed | MS:D2 CB |
| S18 | Formulaic opener ("In today's fast-paced world", "In an era where") | S1 | 바로 고침 | 1 | Start with the subject itself. e.g. In today's fast-paced digital world, teams need clear notes. → Teams need clear notes. | observed | CB JP KH MS:W2 AD BL:4 |
| S19 | Speculative opener ("Imagine a world where") | S1 | 바로 고침 | 1 | Describe the real case | observed | CB |
| S20 | Launch-copy intro ("Meet X, your new", "Enter X.") | S2 | 바로 고침 | 1 | Say what it is and what it does | observed | CB |
| S21 | "Despite challenges ... continues to thrive" / Challenges-and-prospects formula | S2 | 바로 고침 | 1 | Name the specific problem and what was done about it (제외 장르: paper, report) | observed | AD:6 TS:6 CB HD:10 JP KJ:c6 W |
| S22 | Summary-recap ending ("In conclusion", "To sum up") | S2 | 바로 고침 | 1 | End on the last real point. Don't restate (제외 장르: paper, report, docs, speech) | observed | MS:S13 PG CB JP |
| S23 | Generic upbeat closer ("The future looks bright", "only time will tell") | S1 | 바로 고침 | 1 | Cut it, or end with a concrete next step the text already contains | generic-conclusion fp 0/1 | CB KJ AD:25 TS:25 JP HD:10 BL:13 |
| S24 | Fake-profound kicker ("That's the whole point.", "The rest is details.") | S1 | 바로 고침 | 1 | Cut the kicker; the paragraph already made the point | observed | MS:S12 KJ PG BL:2 |
| S25 | Partition template ("That's only half the story") | S2 | 바로 고침 | 1 | Give both halves plainly | observed | MS:S16 |
| S26 | Signposting ("Let's dive in", "Let's break this down", "without further ado") | S2 | 바로 고침 | 1 | Cut the announcement and start (제외 장르: docs, speech, paper) | observed | CB KJ AD:28 TS:28 HP KH |
| S27 | Interpretive metadiscourse ("The key takeaway here is", "As you can see") | S2 | 몰리면 고침 | 문서 2 | Delete the frame, keep the content (제외 장르: report, paper, docs) | observed | MS:S8 PG HP KH |
| S28 | Template phrase ("a crucial step towards", "whether you're X or Y") | S2 | 바로 고침 | 1 | Replace the slot-fill with what actually happened | fp 0/2 | CB KJ |
| S29 | Wh- opener crutch ("What makes X special is") | S3 | 몰리면 고침 | 문서 2 | Start with the subject | observed | KJ HP KH |
| S30 | Concession reflex ("To be fair ... That said") | S2 | 바로 고침 | 1 | Keep one only when there is a real tradeoff | observed | KJ |
| S31 | Crowd contrast ("While everyone else was still debating") | S2 | 바로 고침 | 1 | Drop the invented crowd | observed | CB |
| S32 | Second-person premise ("If X is your thing") | S3 | 몰리면 고침 | 문서 2 | Address the reader directly or cut | observed | KJ |
| S33 | Analogy opener ("Think of X as a bouncer at a nightclub") | S3 | 몰리면 고침 | 문서 2 | Explain the thing itself; keep an analogy only if the reader needs it (제외 장르: speech) | observed | KH CB KJ |

## R Rhythm

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| R01 | Dramatic fragment ("Period.", "Full stop.", "That's it. That's the whole thing.") | S1 | 바로 고침 | 1 | Join it to the sentence before or cut it | observed | MS:S11 BL:2 HP KH KJ PG |
| R02 | Staccato run (three very short sentences in a row) | S2 | 바로 고침 | 1 | Join into one sentence. e.g. Fast. Cheap. Reliable. → It is fast and cheap, and it is reliable. 주의: Don't replace it with an "X, Y, and Z" triad | observed | HP KH MS:R2 BL:2 PG |
| R03 | "X, Y, and Z" triads | S3 | 몰리면 고침 | 문서 4, 문단 2 | Keep the item that matters, or use two | observed | BL:6 AD:10 HP KH MS:F3 JP HD:5 CB |
| R04 | Sentence-initial transitions (Moreover, Furthermore, Additionally) | S2 | 몰리면 고침 | 문서 3, 문단 2 | Delete when the next sentence follows anyway; use "so" or "because" when it is a reason | transition fp 23/29: no separation alone; flag only pile-ups | CB JP KH MS:W3 U |
| R05 | Contrastive tails ("rather than", "instead of") piling up | S3 | 몰리면 고침 | 문서 4, 문단 2 | Say what it is; drop most of the contrasts | observed | MS:D1 |

## W Word choice

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| W01 | Copula avoidance ("serves as", "stands as", "boasts") | S2 | 몰리면 고침 | 문서 2 | Use is, are, has. e.g. The library serves as a hub for the town. → The library is the town's hub. (제외 장르: docs) | tier1-clarity fp 25/40 | BL:18 AD:8 TS:8 CB KJ:c7 MS:S9 HD:8 JP |
| W02 | Wordy phrase ("due to the fact that", "in order to", "has the ability to") | S3 | 몰리면 고침 | 문서 3 | because, to, can, if, about, many, decided | observed | CB MS:S9 HP KH U |
| W03 | "Real/actual" inflation ("real impact", "actual value") | S2 | 몰리면 고침 | 문서 2 | Drop real/actual, or give the number | observed | CB |
| W04 | Hollow intensifiers (genuinely, truly, quite frankly) | S3 | 심하게 몰릴 때만 | 문서 3 | Cut most of them | fp 12/13: no separation; only a pile-up matters | CB MS:W5 HP KH PG |
| W05 | Confidence adverbs (interestingly, importantly, undoubtedly) | S3 | 심하게 몰릴 때만 | 문서 3 | Let the content show it is interesting | fp 5/0: leans human; only 3+ matter | CB KJ |
| W06 | Lazy extremes (everyone, nobody, always, never) | S3 | 심하게 몰릴 때만 | 문단 3 | Keep the true ones; scope the rest ("most of my classmates") 주의: Narrowing "always" to "often" is fine; don't flip a claim | observed | MS:W7 HP KH |
| W07 | "deeply" collocations (deeply rooted, deeply personal) | S2 | 몰리면 고침 | 문서 2 | Cut "deeply" or show why | observed | CB |
| W08 | AI-discourse words (load-bearing, failure mode, guardrails, surface area) | S2 | 몰리면 고침 | 문서 2 | Use the plain word the reader's field uses (제외 장르: docs, paper) | KJ: 'would a plumber say it?' test | KJ CB |
| W09 | "Quietly" as hype ("quietly reshaping") | S2 | 바로 고침 | 1 | Say what changed and for whom | observed | KJ |
| W10 | Stock hyphenated compounds (data-driven, cross-functional, end-to-end) | S3 | 몰리면 고침 | 문서 3 | Keep the ones that carry meaning; cut the decorative ones | observed | BL:10 AD:26 TS:26 CB |
| W11 | Stilted register ("proves insufficient", "leaves much to be desired") | S3 | 몰리면 고침 | 문서 2 | Say it plainly ("didn't work") | observed | MS:S17 |

## I Inflation and puffery

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| I01 | Significance inflation ("pivotal moment", "plays a crucial role", "testament to") | S1 | 바로 고침 | 1 | Say what it did, with a number or example if the text has one. e.g. The festival plays a pivotal role in the town's identity. → The festival brings in most of the town's summer visitors. 주의: Do not invent the missing fact. If the sentence only works with a detail you don't have, ask | observed | BL:13 AD:1 TS:1 CB MS:S7 HD:2 JP KH PG W |
| I02 | Trailing -ing significance (", highlighting its commitment to") | S1 | 몰리면 고침 | 문서 2 | Cut the tail, or make it its own sentence with a real claim. e.g. The city added bike lanes, highlighting its commitment to sustainability. → The city added 12 km of bike lanes. | observed | BL:15 AD:3 TS:3 CB MS:S6 KJ:c3 PG HD:3 JP W |
| I03 | Brochure language ("nestled in", "in the heart of", "breathtaking") | S2 | 바로 고침 | 1 | Describe one concrete thing instead | observed | AD:4 TS:4 BL:16 HD:7 JP KJ:c4 W |
| I04 | Promotional adjective stack ("powerful and intuitive") | S2 | 바로 고침 | 1 | Keep one adjective, or show the feature | observed | MS:F4 KH |
| I05 | Tradeoff-free promise ("without sacrificing quality") | S2 | 바로 고침 | 1 | Name the real cost or cut the promise | observed | CB |
| I06 | Weight assignment ("Let that sink in", "Read that again", "That's not nothing") | S1 | 바로 고침 | 1 | Cut it; the reader decides what matters | KJ's wider list ("you already know", "do the work") left out: ordinary English | KJ CB PG |
| I07 | "This matters" / "Why X matters" | S2 | 몰리면 고침 | 문서 2 | Show the consequence instead of announcing importance | observed | KJ CB PG HP KH |
| I08 | Performed insight ("sit with that", "the real story here is") | S2 | 바로 고침 | 1 | State the insight | observed | CB |
| I09 | Social call-to-action closer ("This one's worth your time", "Thoughts?") | S1 | 바로 고침 | 1 | End on the content | observed | CB |
| I10 | Vague declarative ("The implications are significant", "The results speak for themselves") | S1 | 바로 고침 | 1 | Say what the implication or result is 주의: Do not invent the missing fact. If the sentence only works with a detail you don't have, ask | observed | MS:S14 HP KH |
| I11 | Validation lines ("you're not alone", "this one hits") | S2 | 바로 고침 | 1 | Cut, unless the reader asked for reassurance | observed | KJ |
| I12 | Dev-blog boilerplate ("it just works", "zero-config", "sane defaults") | S3 | 몰리면 고침 | 문서 2 | Say what the default is (제외 장르: docs) | observed | CB |
| I13 | "Poised to" future hype | S2 | 바로 고침 | 1 | State what is planned and when | observed | CB KJ KH |

## H Hedging

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| H01 | Stacked hedges ("could potentially", "may possibly") | S1 | 바로 고침 | 1 | Keep exactly one hedge. e.g. This could potentially reduce costs. → This could reduce costs. 주의: Keep one hedge. Deleting both makes the claim stronger, and guard.py will fail | hedge-stack fp 3/4 | BL:9 CB MS:S15 KJ JP AD:24 |
| H02 | Parenthetical hedge ("(and increasingly, ...)", "(or more precisely ...)") | S2 | 몰리면 고침 | 문서 2 | Fold into the sentence or cut | observed | CB |
| H03 | Same approximator on every number (about, roughly, around) | S3 | 몰리면 고침 | 문서 4 | Use exact numbers where you have them; leave one approximator where it is true 주의: Never replace an approximate number with an exact one you don't have | observed | KJ |

## A Authority

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| A01 | Vague attribution ("experts say", "studies show") | S1 | 질문 | 1 | Ask for the real source, or cut the claim 주의: Never invent a source, author, year or statistic | fp 1/0 | BL:17 AD:5 TS:5 CB MS:W6 KJ:c5 HD:9 JP PG W |
| A02 | Vague population ("most people", "we all know") | S2 | 몰리면 고침 | 문서 2 | Name who, or cut | observed | MS:W8 |
| A03 | Notability padding ("independent coverage", "active social media presence") | S2 | 바로 고침 | 1 | Cite one real outlet or cut | observed | AD:2 TS:2 HD:9 W |

## C Chatbot residue

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| C01 | Chatbot artifact ("I hope this helps", "Certainly!", "Great question!") | S1 | 바로 고침 | 1 | Delete | chatbot fp 0/6 (machine only). 'feel free to reach out' and 'let me know if' moved to C08 (normal in email) | BL:22 AD:20 TS:20 CB KJ MS:W4 JP W |
| C02 | Sycophancy ("Great question", "You're absolutely right") | S1 | 바로 고침 | 1 | Delete | observed | AD:22 TS:22 BL:22 CB KJ JP |
| C03 | Knowledge-cutoff or source-availability disclaimer ("As of my last update", "not widely documented") | S1 | 바로 고침 | 1 | Delete; if a date or a gap in the record matters, ask the writer | observed | BL:23 AD:21 TS:21 CB KJ JP |
| C04 | Unfilled placeholder ("[Your Name]", "[Insert ...]") | S1 | 질문 | 1 | Ask the writer for the value | observed | CB KJ |
| C05 | Citation markup leak (oaicite, turn0search1, [attached_file:1]) | S1 | 바로 고침 | 1 | Delete; ask for the real citation | observed | CB KJ HD |
| C06 | AI tool URL parameter (utm_source=chatgpt.com) | S1 | 바로 고침 | 1 | Remove the parameter, keep the link | observed | CB KJ |
| C07 | Reasoning-chain residue ("Let me think step by step", "Breaking this down") | S1 | 바로 고침 | 1 | Delete | observed | CB KJ |
| C08 | Assistant voice ("I hope this email finds you well", "Feel free to reach out") | S2 | 바로 고침 | 1 | Cut, or write the greeting you would actually use (제외 장르: email, cover-letter) | normal courtesy in real emails and letters, so those genres are exempt | MS:W4 CB AD HD |
| C09 | Acknowledgment loop ("To answer your question", "You're asking about") | S2 | 바로 고침 | 1 | Delete and answer | observed | KJ CB |
| C10 | Invisible characters (zero-width space, soft hyphen, direction marks) | S1 | 바로 고침 | 1 | Remove | normalization-flag fp 4/0; harmless to remove either way | CB MS:U1 |

## F Formatting

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| F01 | Bold everywhere | S2 | 서식 정리 | 문서 4 | Keep at most one bold phrase per section, or none | CB: more than 3 per text | BL:19 AD:15 TS:15 CB HD MS:F5 JP KJ PG |
| F02 | Inline-header list ("- **Label:** text") | S2 | 서식 정리 | 문서 3 | Write the items as sentences, or a plain list | observed | AD:16 TS:16 CB HD JP KJ |
| F03 | Title Case Headings | S3 | 서식 정리 | 문서 2 | Sentence case for headings (제외 장르: paper) | fp 0/3 | AD:17 TS:17 CB HD JP KJ MS:F7 |
| F04 | Emoji in headings or as bullets | S2 | 서식 정리 | 문서 1 | Remove (제외 장르: social) | observed | AD:18 TS:18 CB HD MS:F2 KH JP KJ PG |
| F05 | Horizontal rules between sections | S3 | 서식 정리 | 문서 3 | Remove; headings already separate sections | observed | HD KH |
| F06 | Hashtag stuffing (6 or more) | S2 | 서식 정리 | 문서 6 | Keep two or three | observed | CB |
| F07 | Markdown in a plain-text message (email, letter, post) | S2 | 서식 정리 | 문서 1 | Remove the markup; it shows as literal symbols (제외 장르: essay, blog, report, paper, docs) | observed | KJ CB |
| F08 | Stock section headings ("Key Takeaways", "Final Thoughts", "Why It Matters") | S3 | 서식 정리 | 문서 2 | Use headings that name this text's content (제외 장르: report, paper, docs) | observed | CB JP |

## P Punctuation

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| P01 | Em dash (any one) | S1 | 바로 고침 | 1 | Remove it. Rewrite the sentence with a comma, a period or parentheses, or split it in two 주의: Don't turn every dash into a colon. A colon in each spot is its own tell (KJ anti-em-dash displacement) | Writer's rule (2026-12-03): every em dash counts as an AI sign and is removed. This overrides the fp study (38/8, more em dashes in human docs). Dashes inside quotations stay | BL:8 AD:14 TS:14 CB HP KH MS:F1 PG HD JP KJ U |

## V Voice

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| V01 | Stock reaction ("What surprised me most", "What struck me was") | S2 | 몰리면 고침 | 문서 2 | Say the surprising thing; let it carry the feeling 주의: Don't invent a feeling the writer didn't report | observed | CB KJ:c13 |
| V02 | Lingering attention ("I keep coming back to", "I can't stop thinking about") | S2 | 바로 고침 | 1 | Say what the point is | fp 0/1 | CB |
| V03 | Fake-casual props (*checks notes*, chef's kiss, *nods*) | S1 | 바로 고침 | 1 | Remove 주의: Never add these to make text sound human | observed | CB HD |
| V04 | False agency ("the data tells us", "the market rewards", "mistakes were made") | S2 | 몰리면 고침 | 문서 2 | Name who decided or did it, if the text says 주의: Do not invent the missing fact. If the sentence only works with a detail you don't have, ask | observed | MS:S10 KJ HP KH PG |
| V05 | Performed refusal or candor ("I could tell you X, but", "this is where I'm supposed to say") | S2 | 바로 고침 | 1 | Just say it | observed | KJ CB |
| V06 | "hits different" | S2 | 바로 고침 | 1 | Say how it affected you | observed | CB KJ |

## X Filler

| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |
|---|---|---|---|---|---|---|---|
| X01 | Filler ("It is important to note that", "It's worth noting") | S1 | 바로 고침 | 1 | Delete the frame and keep what follows. e.g. It is important to note that the survey was voluntary. → The survey was voluntary. | filler fp 9/44: separates (doc lift 3.57) | AD:23 TS:23 CB HP KH JP KJ MS:W2 U |
| X02 | Soft filler ("in terms of", "when it comes to", "at the end of the day") | S3 | 몰리면 고침 | 문서 2 | Cut or say it directly | observed | CB HP KH JP MS:W3 U |
| X03 | Reader steering ("Here's what's interesting", "What's fascinating is") | S2 | 바로 고침 | 1 | Delete the frame | observed | CB HP KH PG |
| X04 | Vague endorsement ("worth exploring", "worth a look") | S3 | 몰리면 고침 | 문서 2 | Say why | observed | CB |
| X05 | Boilerplate phrases ("the intersection of", "long-term success") | S3 | 몰리면 고침 | 문서 3 | Name the specific thing | observed | CB KH |

## J 읽어야 아는 것 (정규식 없음)

진단 스크립트가 못 찾는다. 2층 결과를 본 뒤 글을 한 번 읽으며 이 목록으로 확인한다.

| 번호 | 이름 | 확인 방법 | 출처 |
|---|---|---|---|
| J01 | Synonym cycling | The same thing gets a new name each time (the city, the metropolis, the urban center). Pick one name. | AD:11 TS:11 CB HD JP KJ MS PG |
| J02 | False range | "From X to Y" where X and Y are not on one scale (from small startups to global brands). | AD:12 TS:12 CB JP KJ |
| J03 | Every sentence the same length and shape | Read three sentences aloud. If they share one cadence, vary them. | AD TS HP KH JP MS PG CB |
| J04 | Every paragraph ends on a punchline | Closing kicker in each paragraph. Keep at most one. | HP KH KJ |
| J05 | Uniform paragraph shape | Every paragraph is topic sentence, three supports, takeaway. Break the mold where content allows. | MS JP KJ AD |
| J06 | Heading repeated in the first sentence | The first line restates the heading. Start with new information. | BL:24 AD:29 TS:29 CB KJ |
| J07 | Re-explaining what the reader knows | Background the reader already has. Cut. | BL:26 |
| J08 | Writing about the document | "This essay will explore". Talk about the subject, not the essay. | BL:25 MS:S8 |
| J09 | Portability test | Could this paragraph appear unchanged in a different essay on a different topic? Then it says nothing specific. Ask the writer. | PG KJ MS |
| J10 | Canonical or chimera detail | A detail that sounds retrieved, not seen (the smell of old books), or a proper noun that blends two real ones. Ask whether it is true. | KJ |
| J11 | Instrumentless precision | Exact figures nobody could have measured (exactly 47 minutes of focus). Ask for the source. | KJ MS |
| J12 | Too balanced, too positive | Every point gets a counterpoint and everything ends well. Let the writer's real opinion stand. | JP AD:soul TS:soul |
| J13 | Passive voice hiding a known actor | "The decision was made" when the text knows who made it. Name them. | BL:11 AD:13 HP KH MS PG |
| J14 | Mannered prose | A metaphor stands in for a plain claim. Say the claim. | CB KJ KH |
| J15 | Invented labels | A coined term ("the clarity gap") that is never defined. Define it or drop it. | CB |
| J16 | Scheduled humility beat | A dutiful "I'm still learning" in every section. Keep one if true. | KJ |
| J17 | Format does not follow content | Bullets for an argument, headers over two-sentence sections, a list with the bullets filed off. | MS PG KJ CB |
| J18 | Deltas without a baseline | "Up 40%" with no from-what. Ask for the baseline. | KH KJ |
| J19 | Numbers that don't add up | Parts that do not sum to the stated total. Check, don't fix silently. | KH |
| J20 | Citation integrity | Links that don't resolve, invalid DOIs, a pile of sources for one plain claim. | HD KJ |
| J21 | Over-correction | After editing, prose that is flat, voiceless and evenly paced (scrubbed slop). Restore the writer's quirks. | MS KJ CB |
| J22 | Register drift | One section casual, the next formal. Keep the writer's register throughout. | KJ |
