# english-humanizer

A Claude Code skill that edits AI-sounding English so it reads like the writer, without changing what it says.

It merges 12 public humanizer skills. Their 645 items (regexes, word lists and rules you can only check by reading) were compared one by one, down to every alternative branch of every source regex. Only true duplicates were merged; everything else went in except Spanish, code and UI rules. Each item's fate is recorded in [references/merge-map.md](references/merge-map.md).

The skill's instructions (`SKILL.md`) are written in Korean, and Claude explains the results in Korean. Diagnostics, pattern names and fixes are in English.

## What it checks

| Layer | What |
|---|---|
| 1 Metrics | Sentence and paragraph length uniformity, punctuation spread across paragraphs, word variety, function-word trigram variety, runs of noun-phrase bullets. Thresholds come from the avoid-ai-writing false-positive study (377 human and 517 machine documents) |
| 2 Patterns | 123 patterns ("isn't just X, it's Y", "The result?", inflated significance, trailing participles, stacked hedges, vague sources, chatbot residue, formatting) and 996 words in three tiers. Words named by only one list, or common in human writing, are shown only when one repeats 3+ times and never change the amount of work |
| 2 Reading rules | 135 rules no regex can find (synonym cycling, every paragraph ending on a neat takeaway, paragraphs that could be pasted into any other text), merged from 226 source items with their examples, fixes and exceptions. Claude reads [references/judgment-rules.md](references/judgment-rules.md) in full after the diagnosis |
| 3 Style rules | Overclaiming, plurals of uncountable nouns, Korean-style prepositions, em dashes |
| 4 Content | Paragraphs with no concrete facts are not rewritten. The writer is asked instead |

After a rewrite, `scripts/guard.py` compares the original and the edit. It fails if numbers, quotes, links or citations change, if hedges or obligation words drop by more than half, if more than 50% of the words change without consent, or if any em dash is left. It also warns when the edit drifts toward polished AI style (less first person, fewer causal links and contractions, more nominalizations).

## Coverage

| Result | Items |
|---|---|
| Caught by patterns and word lists (every regex branch, every example, every word) | 383 |
| Judgment items, written out as 135 rules (35 groups of duplicates merged) | 226 |
| Left out on purpose (Spanish, code, UI rules) | 36 |

- Every source regex was split into its top-level alternatives (1,539) and a sample sentence was generated for each. 1,502 are caught on generated samples, 35 (emoji ranges, invisible characters, look-alike letters) on hand-written ones. Two branches keep a form out on purpose: past-tense "served as" (ordinary biography) and joined spellings like "stateoftheart".
- All 520 bad examples in the sources are caught. Slot templates ("Not X. But Y.") are tested with real words filled in.
- Forms that are common in human writing (a sentence opening with What, a paragraph opening with So, "the problem isn't") are shown only when they pile up.
- Version 1.0.0 compressed the judgment items into 22 one-line checks, kept only words named by two or more lists, and missed regex branches that no example covered. Version 1.1.0 fixes that; see [references/lessons.md](references/lessons.md).

## Em dashes

Every em dash (`—`, and a spaced `–` or `--`) is treated as an AI sign and removed. Dashes inside quotations stay, and number ranges like 2019–2021 are not touched. This is the author's rule. The public false-positive study found em dashes more often in human writing (38 vs 8 documents); the skill removes them anyway. When removing them, it rewrites the sentence with a comma, a period or parentheses instead of putting a colon in every spot.

## Install

As a Claude Code plugin:

```
/plugin marketplace add Sunlitkoreakorea/english-humanizer
/plugin install english-humanizer@english-humanizer
```

Or straight into your skills folder:

```
git clone https://github.com/Sunlitkoreakorea/english-humanizer ~/.claude/skills/english-humanizer
```

Python 3 standard library only (tested on 3.12).

## Usage

In Claude Code, say "humanize this", "make it sound human" or "this reads like ChatGPT" about an English text. The scripts also run on their own:

```
python scripts/diagnose.py essay.md --genre essay
python scripts/guard.py original.md edited.md --genre essay
python tests/run_tests.py
```

Genres: `essay`, `blog`, `email`, `cover-letter`, `report`, `paper`, `docs`, `social`, `speech`.

## Principles

- It never invents experiences, feelings, sources or numbers. blader/humanizer v4 adds specifics the model knows; this skill asks the writer instead.
- It never says whether a text was written by AI. It is not a tool for beating detectors, and editing does not remove any duty to disclose AI use.
- Word lists are weak evidence. In the false-positive study they barely separated human and machine text (30 vs 39 documents), so most words only count when several cluster together.

## Limits

- The thresholds were not tuned on human English writing. They come from a public study whose machine texts are mostly from 2022-era models.
- Recent Claude habits (contrast frames, "load-bearing", "I keep coming back to") scored zero on both sides of that study, so how well they separate is unknown.
- Layer 3 rules live in `scripts/style_check.py`. If a `doc-review-cycle` skill sits next to this one, its rules are used first.

## Sources and license

MIT. The 12 merged projects, their copyright lines, and the files that were ported are listed in [NOTICE.md](NOTICE.md). Some test examples come from Wikipedia's "Signs of AI writing" page (CC BY-SA 4.0).

Merged projects: [blader/humanizer](https://github.com/blader/humanizer), [adelaidasofia/humanizer](https://github.com/adelaidasofia/humanizer), [tseltze/ai_humanizer](https://github.com/tseltze/ai_humanizer), [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop), [kenhuangus/stop-slop](https://github.com/kenhuangus/stop-slop), [misbahsy/anti-ai-slop](https://github.com/misbahsy/anti-ai-slop), [kjmagnan1s/anti-slop](https://github.com/kjmagnan1s/anti-slop), [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing), [sam-paech/slop-forensics](https://github.com/sam-paech/slop-forensics), [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop), [jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing), [haidrrrry/humanize-ai-writing](https://github.com/haidrrrry/humanize-ai-writing).
