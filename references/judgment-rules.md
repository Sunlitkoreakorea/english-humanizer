# 읽어야 아는 규칙 (영어, 전체)

공개 humanizer 12개가 든 '읽고 판단하는' 규칙 226개를 모두 옮겼다. 같은 규칙을 말하는 항목만 하나로 합쳐 135개가 됐다. 2026-12-06 갱신에서 2026년 자료(Graphite, Wikipedia, Liao, Chang 등)로 10개(JR136~JR145)를 더해 145개가 됐다. 2026-12-04 다시 합치기에서 만들었다 (처음 합칠 때는 이 규칙들을 한 줄짜리 점검표 22개로 줄였다).

진단 뒤에 이 파일을 **처음부터 끝까지** 읽고, 글에 해당하는 규칙을 찾는다. 규칙마다 원본의 설명, 예문, 고치는 법, 예외를 원문(영어) 그대로 짧게 옮겼다. 'Scripts' 줄이 있으면 진단 스크립트가 그 규칙이나 겉모양 일부를 이미 잰다는 뜻이다. 그 줄이 없는 규칙은 스크립트가 보지 않으니 읽어서 찾아야 한다.

예문과 문구는 각 저장소(MIT)에서 왔다. 출처 약자는 NOTICE.md. Wikipedia 'Signs of AI writing'에서 온 예문은 CC BY-SA 4.0 이다.


## 짜임 (structure)

### JR001 Colon into a triple
- Sources: CB:skill:colon-into-triple
- Scripts: pattern R03 and measure.py triad_1000
- Bad: "separate ports, processes, and local state."
- Fix: Audit the list: write two or four if that is the truth, or cut to the one that matters.
- Leave it when: Three-item lists are often simply true in technical writing; weigh by genre.

### JR002 De-bulleted list (list with the bullets filed off)
- Sources: KJ:de-bulleted-list
- When it counts: test: can you re-bullet the paragraph without moving a word?
- Bad: "Two things let this happen."
- Fix: Cut the count announcement, order by importance, let one item carry more weight.
- Leave it when: Displacement tell caused by the excessive-bullets rule.

### JR003 Forced parable
- Sources: KJ:forced-parable
- When it counts: suggested Tier 2, linkedin hardest
- Bad: "Short line. Then another. Building to a lesson."
- Fix: Strip the takeaway and ask whether the anecdote was worth telling; if not, cut the vehicle.

### JR004 Hard-to-read prose: jargon, long sentences, abstract nouns, tangled structure
- Sources: PG:principles/tangled-sentences
- Fix: Strip out only what makes it hard to read. Split sentences and paragraphs when they are genuinely hard to follow.
- Leave it when: Keep longer spoken sentences, fragments, and changes in pace when they are clear and characteristic of the writer.

### JR005 Heading restated in the first line
- Also called: A heading repeated in the first sentence; Fragmented Headers; Fragmented headers; Fragmented headers (warm-up line restating the heading)
- Sources: BL:24, AD:29, TS:29, CB:skill:fragmented-headers, KJ:fragmented-headers, HD:voice/restating-topic
- When it counts: A heading followed by a one-line paragraph that restates it before the real content begins.
- Bad: "## Performance Speed matters."
- Bad: ""## Performance", then "Speed matters.""
- Better: "## Performance When users hit a slow page, they leave."
- Fix: Remove the repeated sentence.
- Fix: README: 'Let the heading do the work' (delete the restating line).
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR006 Invented contrast-pair mirroring
- Sources: CB:skill:invented-contrast-pair
- Bad: "False precision rather than genuine accuracy"
- Better: "May create a misleadingly exact number rather than a more accurate one"
- Fix: Use a real opposite, or drop the contrast and state the positive claim.

### JR007 Isolated turn paragraph
- Sources: KJ:isolated-turn-paragraph
- When it counts: test: the piece has exactly one one-sentence paragraph and it is the turn
- Bad: "Somewhere in week seven I noticed I had drifted past the painted line without deciding to"
- Fix: Put the realization inside the paragraph that earns it.

### JR008 Launch-copy intros left to judgment ("Enter X.", "Say hello to X")
- Sources: CB:skill:launch-intro-judgment
- Scripts: pattern S20
- Bad: "Enter Flowdesk."
- Bad: "Say hello to Flowdesk"
- Fix: State only what the source establishes.
- Leave it when: UI instructions ("Enter Password."), stage directions ("Enter Hamlet."), introducing people ("Meet Sarah, your new account manager").

### JR009 Missing bridge sentences
- Sources: CB:skill:missing-bridge-sentences
- Fix: Report the missing through-line; add connective tissue only when the relationship exists in the source.

### JR010 Monotonic recall order
- Sources: KJ:monotonic-recall-order
- When it counts: suggested Tier 2, narrative and incident registers; test: is there anything in the piece that arrives later than it happened?
- Fix: Let something arrive later than it happened: a late memory, an aside, an out-of-order fact.

### JR011 Negation forms left to judgment (split-sentence, countdown, tailing negation, bare "rather than" / "X, not Y")
- Sources: CB:skill:negation-judgment-forms
- Scripts: patterns S01, S02 (surface forms)
- Bad: "The headline isn't the speed. The real story is Y."
- Bad: "It's not the price. It's not the features. It's the trust."
- Better: "without forcing the user to guess"
- Fix: Cut straight to the positive claim; write a tailing constraint as a real clause.
- Leave it when: Spec constraints in a list ("no dependencies, no telemetry"); a contrast naming a real alternative ("Use a queue rather than polling, because polling misses events under load.").

### JR012 Numbered list inflation
- Sources: CB:skill:numbered-list-inflation
- Bad: "Three key takeaways"
- Bad: "Five things to know"
- Fix: Report padding; rebuild only when structural editing is authorized.
- Leave it when: Justified when the source has that many discrete parallel items; skip in docs and casual.

### JR013 One job per paragraph (reconstructible outline)
- Sources: KJ:one-job-per-paragraph
- When it counts: suggested Tier 2, blog and linkedin hardest; test: the outline comes back cleanly from the text in one pass
- Fix: Make one paragraph do two jobs, split one job across a break, or remember something late.
- Leave it when: Tension with ordinary good structure is acknowledged by the source.

### JR014 One-line closers and fake-profound kickers
- Also called: Cut quotables; Fake-profound kicker; Fake-profound kickers; One-line closers and dramatic fragments
- Sources: BL:2, PG:patterns/fake-profound-kickers, KJ:fake-profound-kicker, HP:skill/rule-8-cut-quotables
- Scripts: patterns S24, I06 (surface forms)
- When it counts: one sighting justifies an edit; also fires on the same closer after several sections, a row of fragments, one word in ALL CAPS, or a closing 'Overall'/'Ultimately' sentence that restates the verdict. In informal text (chat, comments, rants, reviews) a lone te…
- Bad: "It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste. The old rules were gone."
- Bad: "That is the real win."
- Better: "AlphaEvolve had no preference for symmetry or for designs that look human-made, so the old rules stopped applying."
- Fix: Cut a closer that repeats, including one that explains an example the reader just saw. Keep it when it adds a fact or consequence the example does not show. Merge a row of fragments into a sentence with a specific claim.
- Fix: Delete it, then end on the clearest concrete sentence already in the draft. Do not rewrite it into a better metaphor. If the ending needs more closure, add a plain takeaway or next action.
- Leave it when: One short sentence can carry emphasis when it carries a new fact. Informal registers keep emphatic stops ('Worst. Service. Ever.').

### JR015 Paragraph-reshuffle immunity (structure test)
- Sources: CB:skill:paragraph-reshuffle-immunity
- Fix: Report it; build a through-line only with structural scope.
- Leave it when: Writer-side test; does not show who wrote it.

### JR016 Passive voice and subjectless fragments
- Also called: Passive Voice; Passive Voice (strict active-voice mandate); Passive Voice and Subjectless Fragments; Passive voice / subjectless fragments
- Sources: BL:11, AD:13, TS:13, HP:structures/passive-voice, KH:structures/passive-voice, KJ:passive-subjectless, PG:principles/active-voice, MS:passive-dodge, CB:skill:subjectless-fragments
- When it counts: needs other tells in the same passage before acting
- Bad: "No configuration file needed. The results are preserved automatically."
- Bad: "X was created"
- Better: "You do not need a configuration file. The system preserves the results automatically."
- Fix: Use active voice when it makes the actor and action clearer.
- Fix: Rewrite these when active voice makes the sentence clearer and more direct.
- Leave it when: Reserve passive construction exclusively for cases where the actor is genuinely unknown, structurally irrelevant, or where active voice creates syntactic nonsense.

### JR017 Performed literary figures (zeugma, chiasmus, withheld-name reveals)
- Sources: KJ:rhetorical-figure-flourish
- When it counts: suggested Tier 2; more than about one per piece
- Bad: "Total cost came to $912 and one Saturday."
- Fix: Cap performed literary figures at roughly one per piece in plain-prose registers.

### JR018 Repeated rhetorical device (template by count)
- Sources: MS:device-count
- When it counts: count the device across the whole piece: 'One is voice. Three or more of the same device is a template.'
- Fix: Break the repeated device (negation-reversals, tricolons, rhetorical questions, fragment stacks, label: conclusion constructions, paragraphs ending on a punchline).
- Leave it when: One instance is not a pattern (patterns.md judgment calls).

### JR019 Scheduled humility beat (incl. self-verdict tag)
- Sources: KJ:scheduled-humility-beat
- When it counts: suggested Tier 2; self-implicating humility placed right after the strongest claim and right before the close; self-verdict tags flag on a byline when they appear
- Bad: "On 90-day attrition I have no read yet"
- Bad: "I marked it flaky and reran it. I'm not proud of that."
- Fix: If the caveat belongs, put it where the doubt arose or earlier than the payoff; delete grading tags after an admission and let the act stand.
- Leave it when: Distinct from concession reflex (manufactured balance mid-argument); this one is about position.

### JR020 Seam monotony / bolted-on transitions
- Sources: KJ:seam-monotony
- When it counts: 'Two boundaries leaning on the same move means break one.'
- Fix: Vary the shape of the connection (fragment, question, flat statement, callback), or use no transition. Never manufacture connective tissue where the thought connects fine.
- Leave it when: Banning transitions backfires (displacement). Rare or showy transitions are their own tell. On a byline, bias toward that voice's natural transitions. On a byline with a voice spec, never strip a protected signature; surface the collision…

### JR021 The Parallel List
- Sources: JP:ai-tells/parallel-list
- Fix: Let some bullets be short. Let some be a full sentence. Break one into a sub-list if it needs it.

### JR022 The Tricolon Close
- Sources: JP:ai-tells/tricolon-close
- Scripts: pattern R03 and measure.py triad_1000
- Bad: "Start building, start learning, start growing."
- Fix: Use a single direct statement instead. Or just two items.


## 리듬 (rhythm)

### JR023 Compulsive rule of three
- Also called: Forced triads; Rule of Three Overuse; Rule of three overuse; Rule-of-three filler
- Sources: CB:skill:rule-of-three, BL:6, AD:10, TS:10, JP:pass4/rule-of-three, HD:rule5/rule-of-three, KJ:c9, HP:structures/three-item-lists, KH:structures/three-item-lists
- Scripts: pattern R03 and measure.py triad_1000
- When it counts: Also at paragraph scale: three parallel examples, or three short facts followed by a lesson.
- Bad: "Attendees can expect innovation, inspiration, and industry insights."
- Bad: "A career can look promising and fail. A relationship can feel important and end. A skill can take years and remain useless."
- Better: "The event includes talks and panels, with time for informal networking between sessions."
- Fix: Do not add or remove an item to meet a rhythm quota.
- Fix: Check that each item adds a distinct idea. Merge examples, develop the strongest one, or vary the structure when they do not.
- Leave it when: Three real items or intentional rhetoric.

### JR024 Cross-paragraph rhythm uniformity
- Sources: CB:metric:cross-para-burstiness
- Scripts: measure.py burst_cv_sd
- When it counts: Deterministic: 4+ paragraphs with >= 3 sentences; std of per-paragraph sentence-length CV < 0.08 and mean CV < 0.45.
- Fix: Vary cadence between terse and discursive paragraphs where the content allows.

### JR025 Dense prose
- Sources: KJ:dense-prose
- When it counts: paragraph past ~100 words with no break (~150 on technical-blog) AND more than half its sentences over ~30 words. Profile: linkedin/blog/investor strict, technical-blog relaxed, docs/casual skip
- Fix: Break the long sentence at its second clause; break the paragraph at its second idea.
- Leave it when: Long sentences mixed with short ones are the uniformity cure, not this tell. On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protec…

### JR026 Every paragraph or section ends on a neat takeaway
- Also called: Every paragraph ends punchily; The Formulaic Section (every section ends with a neat takeaway)
- Sources: HP:structures/punchy-paragraph-endings, KH:structures/punchy-paragraph-endings, JP:pass1/formulaic-section
- When it counts: Detection heuristic item: "Every section follows the same structure"
- Fix: Vary endings. (Quick Checks: "Paragraph ends with punchy one-liner? Vary it." SKILL rule 6: "End paragraphs differently.")
- Fix: Vary endings.

### JR027 Every sentence the same length (metronome)
- Also called: Every sentence is the same length and structure; Matching sentence lengths (metronomic rhythm); Metronomic rhythm; Metronomic sentence rhythm
- Sources: AD:soul-1, TS:soul-1, HP:skill/sentence-length-uniformity, MS:R1, JP:pass5/metronomic-rhythm, CB:metric:uniformity-sentence, KH:skill/prose-5-sentence-length-uniformity, HD:rule11/uniform-rhythm, PG:patterns/robotic-rhythm, KJ:length-uniformity
- Scripts: measure.py sent_len_cv (strong)
- When it counts: Also listed as a signal of AI-first writing ('No fragments, perfect sentence uniformity') in the pre-flight density check that picks the pass strength.
- Bad: "The experiment produced interesting results. The agents generated 3 million lines of code. Some developers were impressed while others were skeptical. The implications remain unclear."
- Better: "I genuinely don't know how to feel about this one. 3 million lines of code, generated while the humans presumably slept."
- Fix: Vary your rhythm. Short punchy sentences. Then longer ones that take their time getting where they're going. Mix it up.
- Fix: Break one. (SKILL rule 6: "Vary rhythm. Mix sentence lengths.")
- Leave it when: Do not enforce a length quota or chase a readability target; uniformity in either direction is the problem (SKILL.md). Linter masks YAML frontmatter, fenced/indented/inline code, HTML comments, blockquotes, link targets, bare URLs, and dou…

### JR028 Flat syntactic spine
- Sources: KJ:flat-syntactic-spine
- When it counts: coordination carried almost entirely by 'and'; no adversative ('but', 'though', 'except') or causal ('because', 'since', 'so') conjunction in a piece that argues a reversal; or period-and-comma only across 15+ sentences
- Fix: Count the joins; vary sentence architecture, not just length.

### JR029 Infomercial engagement hooks and fake-candid openers
- Sources: CB:skill:infomercial-hooks
- Scripts: pattern S16
- Bad: "The catch? It only works on weekends."
- Bad: "Plot twist:"
- Better: "It only works on weekends."
- Fix: Delete the hook and state the thing.
- Leave it when: "honestly" or "look" mid-sentence is ordinary English; the tell is the staged setup-and-reveal.

### JR030 Low function-word trigram entropy (grammar repetition)
- Sources: CB:metric:fnword-trigram-entropy
- Scripts: measure.py fnword_tri_entropy (shown only)
- When it counts: Deterministic: >= 150 words; tokens mapped to a 70-word function-word set (others collapsed to one placeholder); normalized Shannon entropy of trigrams < 0.82 with >= 50 trigrams; a single repeated trigram flags at high severity.
- Fix: Vary clause structure.

### JR031 Questions answered immediately
- Sources: HP:structures/questions-answered-immediately, KH:structures/questions-answered-immediately
- Scripts: pattern S15
- Fix: Let questions breathe or cut them.

### JR032 Repeated empty concessions
- Sources: CB:skill:repeated-empty-concessions
- When it counts: Repeated across a passage
- Bad: "Not always. Not perfectly."
- Fix: Fold into a limitation already stated, or cut; never invent a failure case.
- Leave it when: Meaningful concessions ("Not during failover. Not for expired tokens.") and an isolated intentional pair.

### JR033 Repeated sentence openings
- Also called: Every sentence starting with a noun or "The"; Same-opener sentence runs
- Sources: BL:7, CB:skill:same-opener-runs, JP:pass5/monotonous-sentence-openings
- Scripts: pattern R04 and measure.py starter_pct
- When it counts: Several sentences in a row start with the same subject, often she or he.
- Bad: "She noted the door. She noted the lock on it. She filed both away."
- Bad: "Maybe nobody needed it. Maybe it solved the wrong problem. Maybe the timing was off."
- Better: "She noted the door and its lock, then filed both away."
- Fix: Merge the sentences, change the subject, or begin with the action. Do not ban the repeated word.
- Fix: Keep the first, vary or merge the rest.
- Leave it when: Writers also repeat an opening on purpose for rhythm, as in "She came. She saw. She conquered."

### JR034 Repeated setup/reversal punchlines
- Sources: CB:skill:repeated-setup-reversal
- When it counts: Two or more reversals in one piece that replace concrete claims
- Bad: "We planned for every failure mode. Except the one that happened."
- Bad: "The migration went smoothly, which is how we knew something was wrong."
- Better: "We planned for every failure mode except the one that happened."
- Fix: Keep the supported claim and remove the empty twist.
- Leave it when: One supported reversal; intentional comedy, fiction, speeches, quotations.

### JR035 Scrubbed slop (over-correction into flat uniform prose)
- Sources: MS:scrubbed-slop
- Bad: "The migration was hard. Teams span time zones. The schema was a mess. Things broke."
- Better: "The migration was hard for two reasons. Teams span eleven time zones, so a schema change took a full day to agree on."
- Fix: Trade rhythm for directness only where directness wins; do not replace long uniform sentences with short uniform ones.

### JR036 Staccato fragments and manufactured punchlines
- Also called: Manufactured punchlines and staccato drama; Staccato fragmentation; Stacked fragments
- Sources: HP:structures/staccato-fragmentation, KH:structures/staccato-fragmentation, MS:R2, CB:skill:staccato-drama
- Scripts: pattern R02
- When it counts: computed in slopcheck.py: 4 consecutive sentences of 6 words or fewer
- Bad: "The migration was hard. Teams span time zones. The schema was a mess. Things broke."
- Bad: "It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste. The old rules were gone."
- Better: "The migration was hard for two reasons. Teams span eleven time zones, so a schema change took a full day to agree on."
- Fix: Don't stack short punchy sentences.
- Fix: Four short sentences in a row reads as manufactured punch. Join some.
- Leave it when: In a human draft, keep fragments 'when they are how this person writes' (voice.md). Linter masks YAML frontmatter, fenced/indented/inline code, HTML comments, blockquotes, link targets, bare URLs, and double-quoted spans (straight or curly…

### JR037 Stacked rhetorical questions
- Sources: CB:skill:stacked-rhetorical-questions
- Scripts: pattern S17
- Bad: "Do I know how it works? Where it breaks? Which corners it cut?"
- Fix: Keep at most one question; do not invent answers.
- Leave it when: Interviews, FAQs, dialogue.

### JR038 Stranded auxiliary contrast
- Sources: CB:skill:stranded-auxiliary-contrast
- Scripts: patterns S01, S02 (surface forms)
- Bad: "The tool died; the data didn't."
- Bad: "Reading mostly passed. Writing didn't."
- Fix: Ration it; write the next contrast out in full.
- Leave it when: A single instance is legitimate style; only density matters.

### JR039 Uniform paragraph length and shape
- Also called: Paragraph-length uniformity; Uniform paragraph lengths; Uniform paragraph shape
- Sources: CB:metric:uniformity-paragraph, AD:density-paragraphs, MS:paragraph-shape
- Scripts: measure.py para_len_cv
- When it counts: Deterministic: 4+ paragraphs, every paragraph within +/-1 sentence of the mean, mean >= 3 sentences.
- Bad: "Claim, explanation, punchline, repeated ten times"
- Fix: Adjust boundaries around source-supported ideas; do not create one-sentence paragraphs for variety.
- Fix: Not stated beyond choosing a full pass; the Process asks for 'specific details over vague claims'.
- Leave it when: Keep regular structure when the genre or content calls for it; skip on linkedin and casual.

### JR040 Uniform section and list sizes
- Also called: Identical paragraph counts per section / every list the same length; Second-order uniformity (consolidation: terminal beats, entry points, sentence cycle, par…
- Sources: KJ:second-order-uniformity, JP:pass1/uniform-section-and-list-sizes
- Scripts: measure.py sent_len_cv (strong)
- When it counts: suggested Tier 2; e.g. 3+ consecutive paragraphs landing a crafted closer; nearly every unit opening subject-first with a definite article; countable form: three or more consecutive sentences starting with the same word
- Bad: "Every paragraph ends on a crafted zinger"
- Fix: One end-to-end pass after the seam pass: let some paragraphs end on a plain fact, vary entry points (subordinate clause, conjunction, fragment, mid-thought), break fixed short/long cycles, and vary paragraph-internal contour.
- Fix: Vary section lengths. Some sections get two paragraphs. Some get five. If three sections have lists, make the fourth a narrative paragraph.
- Leave it when: 'One button is voice; a button per paragraph is a generation pattern.'


## 내용 (content)

### JR041 Actorless scene (attendance asserted, not remembered)
- Sources: KJ:actorless-scene
- When it counts: suggested Tier 2, narrative and incident registers
- Bad: "I went to the July meeting. About ninety people were there, most of them angry about the sinkhole."
- Fix: If the prose claims presence at an event, include one thing only a present person could supply: a named person, a quoted line, an observed particular, or a dead end the writer hit.

### JR042 Canonical detail (retrieved, not observed)
- Sources: KJ:canonical-detail
- When it counts: suggested Tier 2
- Bad: "our setup script had been broken on Apple silicon"
- Bad: "on a Tuesday"
- Fix: Test details for retrieved-vs-observed; prefer the slightly wrong, slightly useless particular over the category's most canonical example.

### JR043 Chimera proper noun
- Sources: KJ:chimera-proper-noun
- When it counts: suggested Tier 2, escalating where the text claims first-hand knowledge
- Bad: "the retention pond behind Fastrac Tire"
- Fix: For every proper noun, check the entity does what the sentence says; otherwise name the category ('the tire place').

### JR044 Closed-loop narrative / zero-residue argument
- Sources: KJ:closed-loop-narrative-economy
- When it counts: flag when every introduced detail pays off and the ending bow-ties a planted callback, or every objection gets answered; test: name the objection a hostile reader would raise that the piece does not answer
- Bad: "Four objections, four answers, zero residue."
- Fix: Leave one thing unexplained, the thing you actually never worked out, not a manufactured mystery; do not cash in every planted detail.
- Leave it when: Context-dependent: fine in a short hook, a tell in essay and anecdote registers.

### JR045 Component figures that do not sum to reported totals
- Sources: KH:artifacts/3.10-figures-do-not-sum
- Fix: Ensure all component figures sum accurately to reported totals.

### JR046 Confident fabrication (invented specifics and connective tissue)
- Sources: MS:fabrication
- When it counts: any specific in the rewrite (number, date, name, source, quote, version, benchmark, first-hand claim) not traceable to the original
- Bad: "A 2023 UC Irvine study found developers lose 23 minutes per interruption."
- Bad: "over several quarters"
- Better: "Developers lose time to context switching. [Source needed: the draft cites "studies" without naming one.]"
- Fix: Cut the claim or leave a bracketed placeholder such as [number needed]. Before writing any connector, check that the original asserts the relationship.
- Leave it when: Bracketed placeholders are correct and must never be flagged as defects (reviewer.md).

### JR047 Deltas without comparative baselines
- Sources: KH:artifacts/3.4-unanchored-metric-deltas
- Bad: "▲ +1.2%!!"
- Bad: "+15%"
- Better: "+$1,043 versus September"
- Fix: State comparative baselines for every metric delta.

### JR048 Diff-anchored writing
- Sources: CB:skill:diff-anchored-writing
- Bad: "This function was added to replace the previous approach of iterating through all items."
- Fix: Describe current behavior; history belongs in the changelog.
- Leave it when: Changelogs, release notes, migration guides, decision records.

### JR049 False ranges
- Also called: False Ranges
- Sources: CB:skill:false-ranges, JP:pass4/false-ranges, KJ:c11, AD:12, TS:12
- When it counts: 'from X to Y' constructions where X and Y aren't on a meaningful scale. Skipped in light pass; 'only if stacked' in mixed pass; full strength in full pass.
- Bad: "from the Big Bang to dark matter"
- Bad: "from ancient civilizations to modern startups"
- Better: "The book covers the Big Bang, star formation, and current theories about dark matter."
- Fix: List the actual topics or pick the one that matters.
- Fix: Just list the topics.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR050 Future/potential speculation
- Sources: HD:rule10/future-speculation
- Bad: "future investments could"
- Bad: "potential expansions might"
- Fix: Don't speculate about "the future" or "broader implications" unless asked.

### JR051 Hollowing out
- Sources: MS:hollowing
- When it counts: word-count drop past roughly 60 percent 'usually means content went with the slop'; SKILL.md: a 900-word draft usually comes back around 600 words, not 200
- Fix: Keep the reasons a claim was true and the links between points; length is not the target, density is.

### JR052 Instrumentless precision
- Sources: KJ:instrumentless-precision
- When it counts: a precise figure nothing in the piece could have measured
- Bad: "In April and May the post-hole digger never sat on the shelf for more than two days"
- Fix: For each precise claim, name the instrument in the text that produced it; otherwise drop the precision.

### JR053 Named-entity vacuum (numerically dense, nominally empty)
- Sources: KJ:named-entity-vacuum
- When it counts: flag a piece full of quantities with no proper nouns or physical properties
- Bad: "a local-time constructor"
- Fix: Count the proper nouns and physical properties; name the real thing where the source supplies it.

### JR054 Ontological slop on assumptions and gratuitous universal quantifiers
- Sources: CB:skill:ontological-slop-universal-quantifiers
- Bad: "The assumption stops being true."
- Bad: "Taught in every first-year biochemistry course"
- Better: "taught in introductory biochemistry"
- Fix: Write "the assumption breaks down"; replace "every" with the actual scope.

### JR055 Portability test (abstract, could fit any essay)
- Also called: Abstraction (portability test); Abstraction instead of concrete detail; Demand concrete facts; Portability test
- Sources: MS:abstraction, PG:principles/be-concrete-and-specific, KJ:portability, PG:principles/portability-test, KH:skill/prose-4-demand-concrete-facts
- Scripts: diagnose.py layer 4 content questions
- When it counts: If a sentence could move to another company, product, country, or year unchanged, it is filler.
- Bad: "The integration improved efficiency."
- Bad: "Adoption has been strong."
- Better: "The integration cut deploy time from 40 minutes to 4."
- Fix: Replace it with a specific the draft already contains, cut it, or bracket what is missing ('[which quarter?]'). Never invent the specific.
- Fix: Names, numbers, dates, mechanisms, and examples beat abstractions.
- Leave it when: When the whole draft has no specifics, report that as the finding instead of editing.

### JR056 Re-explaining what the reader knows
- Sources: BL:26
- When it counts: Act only when you can see the surrounding conversation or the text is clearly a reply; otherwise ask or leave it alone.
- Bad: "Yeah, you're right, this works around the issue rather than fixing it. The real fix is in `MergeService`"
- Better: "Agreed, this is a workaround. I'd rather keep this PR account-specific and open a separate ticket for the `MergeService` fix and the backfill."
- Fix: Lead with the decision and keep only the reasoning that would change whether the reader agrees: usually one fact they lack and any link they need to act.
- Leave it when: Standalone writing; the pattern acts on replies only. Each sentence can read fine on its own, so this survives sentence-level cleanup.

### JR057 Single-use character
- Sources: KJ:single-use-character
- When it counts: test: for each person, ask what they do besides the one job
- Bad: "Dee has dispatched our Ohio lanes for nineteen years"
- Fix: Give the person a second appearance, an irrelevant property, or a friction with the narrator, or cut them and state the point directly.

### JR058 Smoothing a useful detail into generic importance
- Sources: PG:principles/protect-the-specific-fact
- Bad: "The tool significantly improves engineering productivity"
- Better: "The tool cut review time from 30 minutes to 8."
- Fix: Don't smooth a useful detail into generic importance.

### JR059 Speculative gap-filling
- Sources: CB:skill:speculative-gap-filling
- Bad: "maintains a relatively low public profile"
- Bad: "is believed to have"
- Fix: Cut the speculation or use a supplied fact.
- Leave it when: Hedges are correct when the source itself is uncertain; keep a hypothesis the writer actually makes.

### JR060 Subtext vacuum (making the implicit explicit)
- Sources: KJ:subtext-vacuum
- When it counts: suggested content pattern, Tier 2
- Fix: Trust the reader: do not announce the goal of each paragraph, explain the joke, or name the theme after showing it.

### JR061 Superficial -ing analysis
- Also called: Superficial -ing analysis strings and meaning-telling glosses; Superficial depth
- Sources: CB:skill:superficial-ing-strings, HD:tells/3-superficial-depth
- Bad: "symbolizing the region's commitment to progress, reflecting decades of investment, and showcasing a new era of collaboration"
- Bad: "this represents a broader shift"
- Fix: Replace with supplied facts, or cut.
- Fix: None given beyond listing it as a tell; rule 10 bars "broader implications" unless asked.

### JR062 Transformation crutch (unexplained relabeling)
- Sources: CB:skill:transformation-crutch
- When it counts: Repeated across a passage
- Bad: "the concern turns into panic"
- Bad: "a feature turns into a strategy"
- Fix: Ask what changed; use supplied action, threshold or consequence; never invent a mechanism.
- Leave it when: Literal transformations ("water turns into ice"), supported metaphors, changes explained anywhere in the passage, deliberate summaries.

### JR063 Treadmill paragraphs (low information)
- Also called: Treadmill effect / low information density; Treadmill paragraphs
- Sources: CB:skill:treadmill-effect, KJ:treadmill-paragraphs
- When it counts: suggested Tier 2; consecutive paragraphs restating one idea without a new fact, example, or consequence
- Fix: Identify each paragraph's new fact or turn; cut local throat-clearing.
- Fix: Delete-test: if a paragraph can go with nothing lost, it goes.

### JR064 Writing about the document instead of its subject
- Sources: BL:25
- When it counts: Fires on what the text replaced, how it was assembled or sourced, or a legend/layout/order the reader can already see.
- Bad: "This function was added to replace the previous approach of iterating through all items, which caused O(n²) performance."
- Bad: "The figures below are drawn from each vendor's published pricing; anything we could not confirm is flagged rather than guessed."
- Better: "This function uses a hash map for O(1) lookups, avoiding the O(n²) cost of iterating through every item."
- Fix: Describe the subject. Keep a source credit the reader can follow; cut the account of how you worked. State a convention only when the reader cannot infer it, and state it once.
- Leave it when: Mention a previous version only in change logs, release notes, migration guides, and other documents about change. Keep a caveat that changes what the reader should do.


## 부풀리기 (inflation)

### JR065 "batteries included" (dev-blog slogan, judgment)
- Sources: CB:skill:batteries-included
- Scripts: pattern I12
- Bad: "batteries included"
- Fix: Name a concrete behavior or cut.
- Leave it when: Literal package contents share the wording.

### JR066 Aphorism formulas
- Sources: CB:skill:aphorism-formulas
- Bad: "X is the language of Y"
- Bad: "the architecture of trust"
- Fix: Replace the formula with the source-supported claim it gestures at.
- Leave it when: Quotations and established idioms ("time is money").

### JR067 Crowd teaser form (invented lagging crowd without "while")
- Sources: CB:skill:crowd-teaser
- Scripts: pattern S31
- Bad: "the call most leaders still won't make"
- Bad: "the move most founders are too scared to make"
- Fix: State the call itself; name who has not made it only if supplied.

### JR068 Novelty claims
- Also called: Novelty claims ("coined the phrase", "introduced a term"); Novelty inflation
- Sources: CB:skill:novelty-coined-claims, KJ:c12
- Bad: "He introduced a term"
- Bad: "She coined the phrase"
- Fix: Remove the unsupported novelty claim; keep supported actions.
- Fix: Describe what the person did with the concept, not that they invented it.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR069 Performed-insight forms left to judgment
- Sources: CB:skill:performed-insight-judgment
- Bad: "the punchline is"
- Bad: "worth naming"
- Fix: Remove the announcement without inventing a new point.
- Leave it when: Essay titles, supported contrasts, literal succession announcements, comedy.

### JR070 Promotional prose
- Also called: Promotional / tourism-brochure prose; Promotional language (beyond the Tier 1 words)
- Sources: KJ:c4, CB:skill:promotional-language
- When it counts: Profile 'Promotional': linkedin relaxed, blog/technical-blog/docs strict, investor-email extra strict, casual skip
- Bad: "Nestled in the breathtaking foothills, a vibrant hub of culture."
- Bad: "nestled within the breathtaking foothills"
- Better: "A town in the Gonder region with a weekly market."
- Fix: Replace with plain, checkable description.
- Fix: Use a plain description grounded in the source, or cut the modifier.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR071 Significance / legacy inflation
- Sources: KJ:c1
- Bad: "Founded in 1989, it marked a pivotal moment in the evolution of regional governance."
- Better: "Founded in 1989 to publish regional statistics."
- Fix: State the routine fact plainly.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR072 Telling the reader what is significant
- Also called: Self-labeling significance; Telling the reader what to think (labeling a point important, surprising, subtle, or obvi…
- Sources: CB:skill:self-labeling-significance, PG:principles/show-dont-tell
- Bad: "That last move is the contrarian one"
- Bad: "This is the interesting part"
- Fix: Cut the labeling sentence and let the explanation do the work.
- Fix: Make facts, actions, examples, and consequences carry the emphasis. If the surrounding prose already shows the point, trust the reader and delete the commentary.

### JR073 Tradeoff-free promises with "without losing / without requiring"
- Sources: CB:skill:tradeoff-free-judgment
- Scripts: pattern I05
- Fix: Name the avoided cost and mechanism, or cut.
- Leave it when: Concrete objects ("Restart the service without losing data: the queue is persisted to disk first."); named cost and mechanism nearby.


## 출처와 권위 (authority)

### JR074 Citation defects
- Also called: Citation defects (search-query links, invalid DOI/ISBN, no page numbers, unused named ref…; Citation integrity (links and sources that do not resolve)
- Sources: HD:tells/7-citation-defects, KJ:citation-integrity
- When it counts: suggested P0 on outbound work; detect-mode addition
- Fix: None given beyond listing them as tells.
- Fix: Resolve links, DOIs and cited studies before shipping; a study without author or year, or a statistic with no traceable source, is a defect.
- Leave it when: Source says it is 'a verification check wearing a slop-detector coat' and may belong in a different skill.

### JR075 Exaggerated source quantity
- Sources: HD:tells/5-exaggerated-source-quantity
- Bad: "such as X and Y"
- Fix: None given beyond listing it as a tell (rule 9: name the source).

### JR076 Notability name-dropping
- Also called: Notability name-dropping and historical analogy stacking; Notability padding: lists of media the subject appeared in
- Sources: KJ:c2, CB:skill:notability-name-dropping, HD:rule9/media-coverage-lists
- Scripts: pattern A03 (surface forms)
- Bad: "Her work has appeared in the Times, the BBC, and the FT."
- Bad: "cited in The New York Times, BBC, Financial Times, and The Hindu"
- Better: "In a 2024 Times interview she argued that regulation should target outcomes."
- Fix: Replace stacked prestige citations with one specific, sourced claim.
- Fix: Use one supported reference with its context; name the one parallel that does analytical work.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR077 Vague third-party validation
- Sources: CB:skill:vague-third-party-validation
- Bad: "independent testing confirms"
- Bad: "third-party benchmarks show we lead"
- Fix: Name the source, test and result only when supplied; otherwise flag or cut.
- Leave it when: Specifically attributed, checkable validation ("SOC 2 Type II, audited by Prescient Assurance").


## 말투 (voice)

### JR078 Affect vacuum
- Sources: KJ:affect-vacuum
- When it counts: test: events that cost money, time, a prediction or a tool arrive with no reaction
- Fix: For each event that cost the narrator something, find the sentence that reports how they took it; add the reaction from the source, never invent it.

### JR079 Bare "I keep coming back to X"
- Sources: CB:skill:lingering-attention-bare
- Bad: "I keep coming back to X"
- Fix: Delete the attention claim unless a reason follows.
- Leave it when: A following reason clause makes it legitimate.

### JR080 Contractions missing or wrong for the register
- Also called: Absence of contractions, colloquialisms, slang; Contraction rate mismatched to register; Missing contractions
- Sources: AD:density-contractions, MS:no-contractions, KJ:contraction-register-mismatch
- Scripts: guard.py contraction checks
- When it counts: Listed among 'Signals of AI-first writing (full pass mode)' in pre-flight step 8 (AI-iness density check).
- Fix: Not stated beyond choosing a full pass; the Process asks for 'specific details over vague claims'.
- Fix: Keep contractions. Formal prose without contractions reads synthetic.
- Leave it when: Human-first counter-signal: 'Colloquialisms, contractions, slang'.

### JR081 Emotional flatline (claiming the feeling)
- Sources: KJ:c13
- Bad: "what surprised me most"
- Bad: "I was fascinated to discover"
- Fix: If it is surprising, the content should show it. Otherwise cut the claim.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR082 Fake-casual register
- Also called: Fake-casual register devices left to judgment; Hype or fake slang added to sound human
- Sources: CB:skill:fake-casual-judgment, HD:voice/fake-casualness
- Bad: "wild."
- Bad: "Is it fast? Yes. Is it cheap? Also yes."
- Fix: Delete the device and keep the observation; do not invent a reaction.
- Fix: Don't add hype to fix flatness, and don't add fake slang to "sound human"; both are their own tells. Plain is the goal.
- Leave it when: An established playful voice; "The build failed because of course it did." is an ordinary grumble.

### JR083 False agency (things doing what people did)
- Also called: False Agency; False agency (obscured decision-maker)
- Sources: HP:structures/false-agency, KH:structures/false-agency, CB:skill:false-agency
- Scripts: pattern V04 (surface forms)
- When it counts: any occurrence (SKILL rule 3: "No inanimate objects performing human actions")
- Bad: "a complaint becomes a fix"
- Bad: "the decision emerges"
- Better: "The team fixed it that week"
- Fix: Name the human. "The team fixed it that week" beats "the complaint becomes a fix." If no specific person fits, use "you" to put the reader in the seat.
- Fix: Name the actor only when the source identifies them; otherwise ask who decided.
- Leave it when: Conventional personification ("the data shows adoption is early"), collective shorthand ("the market rewards shipping"), emergent change, causal dependence.

### JR084 Narrated candor
- Sources: CB:skill:narrated-candor
- Bad: "I want to be upfront:"
- Bad: "To be fully transparent:"
- Better: "Two caveats: X and Y"
- Fix: Cut the frame (deletion test) and keep the disclosure itself.
- Leave it when: Substantive admissions; conflict-of-interest disclosures ("In the interest of full disclosure, I own shares in..."); the ordinary comparative ("I'd rather fix it than let you inherit the mess").

### JR085 Narrator from a distance
- Also called: Narrator-from-a-Distance; Narrator-from-a-distance
- Sources: HP:structures/narrator-from-a-distance, KH:structures/narrator-from-a-distance, KJ:narrator-distance
- Bad: "Nobody designed this."
- Bad: "This happens because..."
- Better: "You don't sit down one day and decide to..."
- Fix: Put the reader in the room. "You" beats "People." Specifics beat abstractions.
- Fix: Put the reader in the room.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR086 No acknowledgment of uncertainty or mixed feelings
- Sources: AD:soul-3, TS:soul-3
- Bad: "This is impressive."
- Better: "This is impressive but also kind of unsettling"
- Fix: Acknowledge complexity. Real humans have mixed feelings.

### JR087 No first-person perspective when appropriate
- Sources: AD:soul-4, TS:soul-4
- When it counts: Also listed as a signal of AI-first writing ('Third-person, impersonal, detached') in the pre-flight density check that picks the pass strength.
- Better: "I keep coming back to..."
- Fix: Use "I" when it fits. First person isn't unprofessional - it's honest.
- Leave it when: Only 'when appropriate' / 'when it fits'.

### JR088 No opinions, just neutral reporting
- Sources: AD:soul-2, TS:soul-2
- When it counts: Also listed as a signal of AI-first writing ('No opinions, just neutral reporting') in the pre-flight density check that picks the pass strength.
- Bad: "The experiment produced interesting results. The agents generated 3 million lines of code. Some developers were impressed while others were skeptical. The implications remain unclear."
- Better: "I genuinely don't know how to feel about this"
- Fix: Have opinions. Don't just report facts - react to them.

### JR089 Reads like a Wikipedia article or press release
- Sources: AD:soul-6, TS:soul-6
- Bad: "this is concerning"
- Better: "there's something unsettling about agents churning away at 3am while nobody's watching."
- Fix: Be specific about feelings.

### JR090 Register discontinuity between sections
- Sources: KJ:register-discontinuity
- When it counts: suggested P1, documents only (not short posts)
- Fix: In detect mode on a document, check for one stretch markedly more polished, more hedged, or more Latinate than its neighbors.

### JR091 Self-contained arc on a reply-shaped surface
- Sources: KJ:reply-shaped-registers
- When it counts: suggested Tier 2 in the casual profile; proposed as a context-profile line
- Fix: On forums, replies and chats, answer something, address someone, ask back, or stop without resolving.

### JR092 Single-axis humanization (consolidation)
- Sources: KJ:single-axis-humanization
- When it counts: suggested Tier 2, casual and linkedin hardest
- Bad: "Our pricing endpoint fell over"
- Bad: "Under 900 copies of itself it takes a great deal longer."
- Fix: Name the axis the piece is informal on, then check the other axes; informality on exactly one axis with every other axis clean is a filter.
- Leave it when: Do not manufacture typos (counterculture-signature); Wikipedia lists mixed register as such as an ineffective indicator.

### JR093 Soulless, voiceless prose
- Also called: No humor, no edge, no personality; Soulless writing / no personality; Sterile is also slop (voiceless, stanceless prose)
- Sources: AD:soul-5, TS:soul-5, JP:pass8/soulless-writing, KJ:sterile-prose
- When it counts: Detection heuristic items: "No informal or colloquial language anywhere"; "No opinions, asides, or personality"
- Bad: "The experiment produced interesting results. The agents generated 3 million lines of code."
- Better: "I genuinely don't know how to feel about this one. 3 million lines of code, generated while the humans presumably slept."
- Fix: Let some mess in. Perfect structure feels algorithmic. Tangents, asides, and half-formed thoughts are human.
- Fix: Have opinions. Acknowledge complexity. Use "I" when it fits. Let some mess in. Be specific about feelings.
- Leave it when: Don't overdo it. One or two casual asides per section, max. Don't add slang or try to be hip. Don't insert "I" unless the piece is already first-person or the context fits. Don't add humor that doesn't serve the point.

### JR094 Stance discharged at the hook
- Sources: KJ:stance-discharged-at-hook
- When it counts: test: if the only side-taking sentence is in the first two and is about the framing, flag
- Bad: "I want to write down what it did before the vendor writes it up for me"
- Fix: Take a side on the piece's central open question where it costs something, not only in the first two sentences.
- Leave it when: Displacement from spine rule 8.

### JR095 The "Read It Out Loud" Test
- Sources: JP:skill/read-it-out-loud-test
- Fix: After all passes, flag anything that sounds like a press release, no human would say in conversation, makes you cringe slightly, feels like it's trying too hard to sound smart, or could have been written about literally any topic by swapping a few nouns.

### JR096 Too balanced
- Also called: The Balanced Conclusion; Too Balanced
- Sources: JP:ai-tells/too-balanced, JP:ai-tells/balanced-conclusion
- When it counts: Detection heuristic item: "Conclusion is perfectly balanced (good news/bad news/inspiring close)"
- Bad: "The gap between X and Y is widening. The good news: [positive]. The challenge: [negative]. [Inspiring closer.]"
- Fix: Real writers with expertise pick a position and defend it.
- Fix: End with one strong statement, not a perfectly balanced assessment.

### JR097 Too Positive
- Sources: JP:ai-tells/too-positive
- Bad: "Exciting developments"
- Bad: "tremendous opportunity"
- Fix: Real writing is more measured and occasionally pessimistic.

### JR098 Too Smooth
- Sources: JP:ai-tells/too-smooth
- Fix: Real writing has slight roughness: a parenthetical aside, a sentence that starts one way and pivots, a blunt statement after a complex one.


## 낱말 (word-choice)

### JR099 Abstract nouns dominate over concrete ones
- Sources: AD:density-abstract
- When it counts: Listed among 'Signals of AI-first writing (full pass mode)' in pre-flight step 8 (AI-iness density check).
- Fix: Not stated beyond choosing a full pass; the Process asks for 'specific details over vague claims'.
- Leave it when: Human-first counter-signal: 'Specific names, numbers, places'.

### JR100 Audience-fit domain-term collision ("proof" in cryptography writing)
- Sources: CB:skill:domain-term-collision
- Bad: "The launch is our proof"
- Bad: "This demo is our proof point"
- Fix: Clarify using source facts; preserve literal cryptographic proofs.

### JR101 Fake-strong verbs
- Sources: PG:patterns/fake-strong-verbs
- Bad: "The app serves as a centralized hub for sponsor management"
- Better: "The app tracks sponsors, drafts, due dates, and approvals in one place."
- Fix: Prefer "is" and "has" when they are clearer.

### JR102 Hyphenated modifier stacking
- Sources: CB:skill:hyphenated-modifier-stacking
- Bad: "a high-quality, well-architected, future-proof solution"
- Fix: Cut to the modifier that matters.

### JR103 Invented labels and undefined compound labels
- Sources: CB:skill:invented-labels
- Bad: "the supervision paradox"
- Bad: "a coordination tax"
- Fix: Define the term on first use, or state the relationship with plain verbs and prepositions.
- Leave it when: Terms defined on first use, glossary entries, established domain compounds, terms the reader can work out, intentional coinages; relaxed in casual.

### JR104 Low vocabulary diversity (moving-average TTR)
- Sources: CB:metric:low-ttr
- Scripts: measure.py mattr200
- When it counts: Deterministic: >= 200 tokens and mean type-token ratio over 200-token windows (MATTR) < 0.40.
- Fix: Use specific things already in the source; repeat a technical term when it is the accurate term; do not thesaurus.
- Leave it when: Narrow topics, technical reference, and second-language writing compress vocabulary legitimately.

### JR105 Mannered prose (a figure instead of the claim)
- Also called: Mannered prose (figure instead of a plain statement); Mannered prose (metaphor standing in for a statement); Metaphors and Direct Analogies (zero-metaphor rule)
- Sources: CB:skill:mannered-prose, KJ:mannered-prose, KH:structures/metaphors-and-direct-analogies
- When it counts: Profile: strict everywhere except docs partial (fires only when a metaphor replaces a definable term) and casual skip
- Bad: "Temperature is a dial worth turning here"
- Bad: "the caching layer earns its keep once the corpus grows"
- Better: "try a few temperatures here"
- Fix: Use the literal phrase when it says the same thing more exactly; flag the gap if the source does not say what the figure means.
- Fix: When a literal phrase is available, use it.
- Leave it when: Literary essays, columns, sports writing, speeches, creative nonfiction, fiction, an established figurative voice, a developed metaphor, casual idioms, quotations. Skip in casual.

### JR106 Moral-adjective category errors
- Sources: CB:skill:moral-adjective-category-errors
- Bad: "An honest shape"
- Bad: "described honestly"
- Fix: State a concrete property only if supplied; cut the moral adjective or adverb.
- Leave it when: Detector hollow-intensifier only catches "genuine"; relaxed in technical-blog and docs.

### JR107 Synonym cycling (elegant variation)
- Also called: Elegant Variation (Synonym Cycling); Elegant variation (synonym cycling); Synonym cycling
- Sources: AD:11, TS:11, HD:rule11/elegant-variation, CB:skill:synonym-cycling, MS:synonym-cycling, PG:patterns/synonym-cycling, JP:pass4/synonym-cycling, KJ:c10
- When it counts: Skipped in light pass; 'on clear hits' in mixed (default) pass; full strength in full pass.
- Bad: "The protagonist faces many challenges. The main character must overcome obstacles. The central figure eventually triumphs. The hero returns home."
- Bad: "the author… the writer… the wordsmith"
- Better: "The protagonist faces many challenges but eventually triumphs and returns home."
- Fix: README: "'protagonist' (repeat when clearest)".
- Fix: Let a key word repeat instead of cycling synonyms.
- Leave it when: Keep a word repeated three times if it is the right word; keep distinct labels for distinct components.

### JR108 Terminology damage
- Sources: MS:terminology-damage
- Scripts: guard.py numbers, hedges, negations, names
- Fix: A technical term that is the subject of the sentence stays; gloss it once if the audience needs it.
- Leave it when: Jargon inside a field is precision; aimed at a general audience it is a wall. The audience decides.

### JR109 Weak verb phrases
- Sources: PG:principles/make-verbs-do-the-work
- Bad: "Made a decision"
- Bad: "Has the ability to"
- Better: "decided"
- Fix: Replace weak verb phrases with direct verbs.


## 얼버무림 (hedging)

### JR110 Excessive hedging and empty qualifiers
- Also called: Empty qualifiers; Excessive Hedging
- Sources: AD:24, TS:24, PG:principles/empty-qualifiers
- Scripts: pattern H01 and guard.py hedge counts
- When it counts: Skipped in light pass; 'only if stacked' in mixed pass; full strength in full pass.
- Bad: "It could potentially possibly be argued that the policy might have some effect on outcomes."
- Better: "The policy may affect outcomes."
- Fix: README: 'could potentially possibly' -> 'may'.
- Fix: Make every sentence earn its place. Cut empty qualifiers and throat-clearing.
- Leave it when: 'some topics require caution; don't kill thoughtful uncertainty'.

### JR111 Meaning drift (dropped hedge, reversed or strengthened claim)
- Sources: MS:meaning-drift
- Scripts: guard.py numbers, hedges, negations, names
- Bad: "this reduces latency"
- Better: "This may reduce latency in some workloads"
- Fix: Walk the original's claims in order and restore anything dropped, reversed, or strengthened, including hedges that carried real uncertainty.

### JR112 Trust readers (softening, justification, hand-holding)
- Sources: HP:skill/rule-7-trust-readers
- Fix: State facts directly. Skip softening, justification, hand-holding.


## 군말 (filler)

### JR113 Consequence-free "This matters because"
- Sources: CB:skill:consequence-free-explanation
- Scripts: pattern I07
- Bad: "This matters because it is important."
- Better: "This matters because retries can charge the customer twice."
- Fix: Cut an empty restatement; never invent stakes.

### JR114 Context-dependent hollow intensifiers ("actually", "real")
- Sources: CB:skill:hollow-actually-real
- Bad: "This actually makes the process simpler."
- Bad: "a real improvement"
- Better: "This makes the process simpler."
- Fix: Delete "actually" when it only adds emphasis.
- Leave it when: Keep it when it marks a correction or expectation gap ("We expected a cache hit. It was actually a miss."); "real" meaning factual.

### JR115 Formulaic challenges (beyond "despite challenges ... thrive")
- Sources: CB:skill:formulaic-challenges
- Bad: "While facing headwinds, the organization remains resilient."
- Fix: Name the challenge and response only if supplied; otherwise cut or flag.

### JR116 Padding to hit a length
- Sources: HD:rewrite/padding-to-length
- Scripts: guard.py --min-words / --max-words
- Fix: Don't pad to hit a length. Shorter is usually more human.


## 서식 (formatting)

### JR117 Bullet lists of bare noun phrases
- Sources: CB:metric:bullet-np-list
- Scripts: measure.py np_bullet_run
- When it counts: Deterministic: run of 5+ consecutive bullet items (-, *, +, •; numbered lists excluded; code fences skipped; 2 blank lines break a run) where >= 5 items and >= 75% are <= 6 words with no auxiliary/modal verb.
- Bad: "Stable mining efficiency / Reliable pool connectivity / Optimized RandomX performance / Low failed share rates / Effective hardware utilization"
- Fix: Convert to prose or rewrite items as full claims using supplied details, when structural editing is authorized.
- Leave it when: Genuine list content (changelogs, todo lists, parameter docs, ingredients) stays; relaxed in technical-blog and docs; skip casual.

### JR118 Bullets where prose belongs
- Also called: Excessive bullet lists; Excessive bullet lists (non-list content); Format does not follow content; Formatting slop: bullet lists where two sentences of prose would read better
- Sources: KJ:excessive-bullets, CB:skill:excessive-bullet-lists, PG:patterns/formatting-slop-bullets-for-prose, MS:format-follows-content
- When it counts: Profile: linkedin skip, blog strict, technical-blog relaxed, investor-email strict, docs skip, casual skip
- Fix: Convert bullet-heavy prose to paragraphs. Bullets only for genuinely list-like content.
- Fix: Convert to prose only when scope permits; otherwise report.
- Leave it when: Candidate 'de-bulleted-list' warns that this rule itself produces lists with the bullets filed off. On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Pattern…

### JR119 Hard-wrapped prose run (destination-gated)
- Sources: CB:metric:hard-wrap-artifact
- Scripts: pattern F11
- When it counts: Only when destination is "literal-newlines": 3+ consecutive prose lines 60-90 columns wide that end mid-clause (with code, lists, headings, tables, quotes, URI-only lines, sign-off blocks, YAML front matter and HTML blocks excluded).
- Fix: Unwrap the paragraph if the destination renders single newlines literally; keep intentional line breaks.
- Leave it when: Verse and addresses where every line ends in clause punctuation are excluded (#570). Weight 0.

### JR120 Headers over stub sections
- Also called: Excessive structure (headers and list items); Formatting slop: headers over two-sentence sections; Heading over a stub
- Sources: CB:skill:excessive-structure, PG:patterns/formatting-slop-headers-over-tiny-sections, MS:F6
- When it counts: More than 3 headings in under 300 words; 8+ bullet points in under 200 words.
- Fix: Report it; merge sections or convert to prose only with structural scope.
- Fix: Format should follow the content, not decorate it.
- Leave it when: Keep API parameter lists and ordered instructions.

### JR121 Immaculate typography in casual registers
- Sources: CB:skill:immaculate-typography
- Fix: Preserve the source's contractions and rough edges; do not add mistakes.
- Leave it when: Style choice, not authorship evidence.

### JR122 Inline-header lists (label repeats itself)
- Sources: CB:skill:inline-header-lists
- Scripts: patterns F02, F10
- Bad: "**Performance:** Performance improved by..."
- Fix: Strip the redundant label and keep the point; converting to paragraphs needs structural scope.

### JR123 Skipped heading levels
- Sources: HD:tells/6-skipped-heading-levels
- Fix: None given beyond listing it as a tell.

### JR124 Wall-of-text replies (missing line breaks)
- Sources: CB:skill:wall-of-text-replies
- When it counts: Reply-length text (roughly under 150 words) with 4+ sentences as one unbroken paragraph, in conversational registers only.
- Fix: Report the missing breaks; break at thought boundaries when restructuring is permitted.
- Leave it when: A dense paragraph is correct in formal long-form registers (blog intro, docs, tight email).


## 문장부호 (punctuation)

### JR125 Anti-em-dash displacement
- Sources: KJ:anti-em-dash-displacement
- Scripts: pattern P01 and guard.py colon check
- When it counts: 'Flag when the colon-or-appositive rhythm repeats across several sentences, not on a single clean use.'
- Bad: "The fix is simple: stop. It works, a clean little loop, every time."
- Better: "The fix is simple. Stop. It runs as a clean loop every time."
- Fix: Vary the sentence shape, not only the punctuation mark.
- Leave it when: On a byline with a voice spec, never strip a protected signature; surface the collision and do not auto-edit, unless the spec's '## Patterns to remove, not protect' section names it (protect-list.md). Quoted slop in text about slop is not…

### JR126 List-label periods
- Sources: CB:skill:list-label-periods
- Bad: "- **Intros.** Years of conferences and operator network."
- Better: "- **Intros:** years of conferences and operator network."
- Fix: Change the period to a colon and lowercase the gloss, or write a plain sentence.
- Leave it when: The period is correct when the label is a full sentence; unbolded form only when the fragment is clearly a 1-4 word noun-phrase label.

### JR127 Smart-punctuation co-occurrence signature
- Sources: CB:metric:smart-punct-signature
- Scripts: pattern P02
- When it counts: Deterministic, plain source mode only: curly quotes + a prose (non-separator) em dash + an Oxford comma + no double spaces or missing apostrophes, in a text of >= 80 words.
- Fix: Check the destination style; preserve house-style typography.
- Leave it when: Zero authorship weight; omitted in rendered-markdown mode; do not flag curly apostrophes alone; preserve locale punctuation.

### JR128 Uniform punctuation density across paragraphs
- Sources: CB:metric:punct-distribution
- Scripts: measure.py punct_para_cv
- When it counts: Deterministic: 4+ paragraphs with >= 5 words; per-paragraph density of [,;:—()] per word has CV < 0.25 and mean >= 0.04.
- Fix: Let paragraph punctuation vary with content.


## 챗봇 흔적 (chat-residue)

### JR129 Acknowledgment loops (restating the prompt)
- Sources: CB:skill:acknowledgment-loops
- Scripts: pattern C09
- Bad: "You're asking about"
- Bad: "To answer your question"
- Fix: Just answer (deletion test).
- Leave it when: Replies that orient the reader ("To answer your question from Tuesday: the invoice went out on the 3rd"); analytical "the question of whether".

### JR130 Cold-outreach flattery asks
- Sources: CB:skill:cold-outreach-flattery
- Bad: "I'd value your take on this"
- Bad: "I'd love your perspective"
- Fix: State the specific question and, if supplied, why this recipient.
- Leave it when: A colleague asking about a named draft ("I'd value your take on the retry section before Friday").

### JR131 Email: warmup phrases and sign-off sycophancy
- Sources: AD:doctype-email
- When it counts: Only when the inferred doc type is an email / cold outreach.
- Fix: Tighter tone. No literary flourishes. Strip warmup phrases and sign-off sycophancy.

### JR132 Numbered reasoning steps as internal monologue ("Step 1:")
- Sources: CB:skill:reasoning-step-monologue
- Bad: "Step 1:"
- Fix: Cut scaffolding; keep supplied reasoning.

### JR133 Recap-flattery opener
- Sources: CB:skill:recap-flattery-opener
- Bad: "Thanks for all the legwork here — the migration script and the rollback plan you worked through are what made this possible."
- Fix: Cut the recap; keep any thanks or substantive response.

### JR134 Sourcing apparatus in copy
- Sources: KJ:sourcing-apparatus-in-copy
- When it counts: test: would the reader recognize the noun as something they interact with?
- Bad: "The city's event listing doesn't post a price, so check with the temple before you plan around one."
- Better: "There is no price posted, so ask the temple before you plan around one."
- Fix: Assert the fact, drop the channel, keep the caveat.


## 기타 (other)

### JR135 Framing damage (stripping the diplomacy)
- Sources: MS:framing-damage
- Scripts: guard.py numbers, hedges, negations, names
- Bad: "Acme had the problem most companies have and few write about"
- Fix: When the text is about a real customer, partner, or person, check who looks worse after each cut. Lead with what they built, and put the problem behind it in past tense.
- Leave it when: The quoted line is the slop frame whose removal causes the damage; the fix is structure, not a cushioning phrase.


## 2026 갱신 (2026-12-06)

GPTZero가 글쓴이의 보고서를 최근 모델 문체로 본 이유 네 가지(조건이 모든 주장에 붙음, 숫자 뒤 해석 문장, 한계마다 대처법, 거친 곳 없음)와 2026년 자료에서 온 규칙이다. 출처 약자는 NOTICE.md 와 `scripts/catalog_2026.py` 머리말에 있다. 예문은 새로 썼다 (글쓴이 보고서의 문장은 옮기지 않았다).

### JR136 Ungrounded qualification on every claim (defensive writing)
- Sources: UG, LI:arXiv 2610.11355, CH:D2-D4 arXiv 2610.36717
- Scripts: patterns H04, H05; measure.py qualified_sent_pct
- When it counts: Most claim or result sentences carry a condition, doubt or scope limit that the data do not call for. LI: rises from GPT-5.4, highest in GPT-6 Astra (40-60%+ of result paragraphs); Claude Opus 5.5 adds almost none.
- Bad: "Because we tested only one site, the result may not hold elsewhere, and weather was a possible source of error."
- Better: "We tested one site, in dry weather."
- Fix: For each qualifier ask whether the data show that uncertainty. State the scope once, as a plain fact, where it applies. Cut doubts no evidence raised. Do not soften a claim the data support (LI: GPT-6 Astra softened 38% of the authors' claims).
- Leave it when: The uncertainty is real and specific (a named confound, a measured error bar). Medical and statistics writing hedges by convention; judge the pile-up, not one hedge.

### JR137 Corrective disclaimer ("should be treated as X rather than Y", "does not establish")
- Sources: W:hedging disclaimers mid-2026, GR:corrective framing, LI:not-shown statements, CH:D1
- Scripts: pattern H04
- When it counts: A sentence warns the reader off a stronger reading nobody proposed. W: rare before mid-2026 (around GPT-5.6); GR: GPT-6 Astra uses 'does not establish' 275x as often as Claude Opus 5.5.
- Bad: "The figure should be treated as an estimate rather than a measured value."
- Better: "The figure is an estimate."
- Fix: Say what the thing is. If a real misreading is likely, name the reason once.
- Leave it when: A reader would really draw the wrong conclusion and the text says why.

### JR138 Number followed by its own gloss
- Sources: UG, CY:'This means' tick, TY:'This shows' openers
- Scripts: patterns S47, S41, S27; lexicon L-this-means-opener
- When it counts: A number or a numbered case is followed, again and again, by a sentence explaining what the number measures or what the case shows.
- Bad: "Recall rose to 0.84. This means the model missed fewer cases. Frame 3318 illustrates the trade-off."
- Better: "Recall rose to 0.84, so the model missed 30 fewer pedestrians."
- Fix: Join the number and its consequence in one sentence, or trust the reader. Define a metric once, where it first appears, not after each value.
- Leave it when: The meaning is not obvious (a new metric, a direction that runs against intuition), or a figure or table needs a call-out.

### JR139 Limitations listed evenly, each with a remedy
- Sources: UG, W:outline-like conclusions about challenges and future prospects, CH:D2,D5
- Scripts: pattern S48
- When it counts: A limitations paragraph gives every limit the same weight and pins a stock fix to each ('a larger sample would', 'future work could', 'this could be addressed by'). CH: GPT-6.1 added 4.7 defensive propositions per 1,000 words against 0.7 in the source drafts.
- Bad: "The sample is small; a larger sample would make the estimate more stable. Weather was dry; future work could test rain."
- Better: "The main limit is weather: every frame was dry. With 40 frames, the error bars are also wide."
- Fix: Keep the limits that change how to read the result, most important first. Drop remedies that are obvious or not planned. Ask the writer which limit worried them most.
- Leave it when: The venue requires a future-work section; keep it short and concrete.

### JR140 No rough edges (every sentence smooth)
- Sources: UG, GR:human-side tells, R:van Nuenen 2026 (arXiv 2604.22142), R:Isley, Gaebler, Goel 2026 (arXiv 2609.22549), CY:missing mess, W:ineffective indicators
- Scripts: measure.py rough_edges_1000, band_8_20_pct, sent_len_cv
- When it counts: An essay, letter or personal piece where no sentence has an aside, a contraction, a question, a fragment or a detail only the writer would know. GR: humans use exclamation marks 100x as often as current models and brackets far more; van Nuenen: LLM rewriting cut contractions by 31% and narrowed variance on most features; Isley et al.: AI-flagged essays are mechanically cleaner.
- Bad: "Every paragraph: topic sentence, two smooth supports, a tidy close, 12-18 words a sentence."
- Fix: Never add errors or fake quirks (W: perfect grammar alone proves nothing). Ask the writer for one specific detail per flat paragraph; keep their contractions, asides and odd word choices; let one sentence run long and one stay short where the content allows.
- Leave it when: Papers and reports are smooth by convention; judge them by H04, H05, S47 and S48 instead.

### JR141 Revision written as a changelog
- Sources: SL:level 3, CZ:diff-narration
- When it counts: The new version talks to a reader who saw the old one: 'What holds up / What was wrong', 'the single most important correction', a 'What changed' table at the top.
- Fix: Write the current version for a first-time reader. Put a change log, if needed, at the end.
- Leave it when: The document is a changelog or a reply to reviewers.

### JR142 Compressed noun stacks
- Sources: SL:level 2, CZ:density mistaken for concision
- When it counts: Asked to be brief, the text drops verbs and stacks nouns into half-sentences.
- Bad: "Per-scene latency-bounded coverage deltas, two regimes."
- Better: "Coverage changed in two ways when we capped the time per scene."
- Fix: Unpack into a sentence with a verb: who did what to what.

### JR143 Helpfulness language in text that is not help
- Sources: GR:Opus 5.5 helpfulness phrases
- Scripts: lexicon weak: can help, helps you, easier, especially
- When it counts: 'is especially helpful', 'can help you', 'makes it easier', 'helps you avoid' in a report or essay (GR: higher in Opus 5.5 than Opus 5).
- Fix: Say what the reader gets, or cut the reassurance.

### JR144 Trade-off denial
- Sources: GR:avoiding tradeoffs
- Scripts: pattern I16
- When it counts: 'without sacrificing', 'without losing', 'without requiring': a benefit with its cost denied.
- Fix: Name the cost, or cut the claim.
- Leave it when: The text measures that nothing was lost.

### JR145 2026 model habits come in families
- Sources: GR, W, CZ, SL
- Scripts: patterns I07, R04, S06, H04; lexicon entries with 'added: 2026-12-06'
- When it counts: GR: 65% of tells belong to one model family. GPT-6 Astra: corrective framing and defensive qualifiers ('not simply', 'rather than relying', 'does not establish', 'may provide'). Claude Opus 5 and 5.5: 'this matters', 'matters because', 'why X matters', 'looking ahead', 'what comes next', 'rather than merely', 'deliberate', 'the single most'. Gemini 3.1 and 4: 'furthermore', 'additionally', 'incredibly', 'profound', stock idioms ('half the battle', 'crystal clear').
- Fix: Look for the cluster of one family, not single words. The newest models avoid em dashes (GR: Opus 5.5 down 99%), so a text without them proves nothing; the writer's rule still removes any that appear.
- Leave it when: One word from a list. W: transition words in isolation are not a strong tell.
