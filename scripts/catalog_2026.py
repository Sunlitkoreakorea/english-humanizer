# -*- coding: utf-8 -*-
"""Patterns added from the 2026 sources (update of 2026-12-06).

The user ran a report through GPTZero and got four reasons it read as recent-model text: every claim carries a
condition, numbers are followed by a sentence that interprets them, limitations are listed evenly with a fix for
each, and every sentence is smooth with no rough edge. The user asked to search the web again and update the
skill with the latest information. Sources (full list and links in references/research-basis.md):

  GR  Graphite "AI Tells" (2026-09-16), "Opus 5.5 update" (2026-10-01), "Gemini 4 Argon update" (2026-10-21).
      Multiples are against pre-ChatGPT human web articles unless the note says "vs <model>".
  W   Wikipedia "Signs of AI writing" sections read 2026-12-06 (mid-2026 hedging disclaimers, GPT-6 era words,
      "Y rather than X", signs of human writing, em dashes moved to historical indicators)
  LI  Liao et al. 2026, "Defensive Writing in GPT Models" (arXiv 2610.11355): ungrounded qualifications rise from
      GPT-5.4 and peak in GPT-6 Astra; Claude Opus 5.5 adds almost none
  CH  Chang 2026, "A Harness Reducing over-Defensive Writing in Agents" (arXiv 2610.36717): D1 denying an
      unstated claim, D2 unsupported doubts, D3 repeated scope, D4 weakening, D5 pre-empting objections
  CZ  "Claudisms, 2026 field guide" (smixs/awesome-claude-output-styles), Claude Opus 4.8/5
  SL  Robitza, "The One Thing I Hate About Claude" (slhck.info, 2026-06-22)
  TY  Sheen, "The new AI writing tells: what to scrub in 2026" (2026-11-22)
  CY  Cherryleaf, "Indicators that suggest something was written by AI" (2026-02-13)
  UG  the user's GPTZero report (2026-12-06). Its sentences are not copied here; examples are written fresh.

Same shape as catalog_full.py: WIDEN adds alternatives to an existing pattern, NEW adds patterns after the last
pattern of the same group. catalog.py applies this file after catalog_full.py.
"""

S, R, W, I, H, A, C, F, PU, V, XF = ("S Structure (contrast and setup frames)", "R Rhythm", "W Word choice",
                                     "I Inflation and puffery", "H Hedging", "A Authority", "C Chatbot residue",
                                     "F Formatting", "P Punctuation", "V Voice", "X Filler")
START = r"(?:^|(?<=[.!?]\s)|(?<=[.!?][\"'”’)]\s))"
NUM = r"\d[\d.,]*\s*(?:%|percent|per\s*cent|points?|pp|ms|s|x)?"
GLOSS = r"(?:means|suggests|indicates|shows|implies|reflects|tells\s+us|confirms|demonstrates|highlights|signals|captures)"


# len_scale=False: diagnose.py 의 길이 보정(긴 글에서 min_doc 을 늘림)을 하지 않는다. 2026 패턴은 문턱을 정할 때
# 이미 2,137단어까지의 사람 글(논문 고찰)에 대 보았기 때문이다. 늘리면 1,000단어 AI 보고서의 H05 를 놓쳤다.
def P(pid, group, name, sev, regex, action, fix, src, min_doc=0, min_para=0, evidence="observed", inject="",
      exempt=(), scope="", before="", after="", len_scale=True):
    d = {"id": pid, "group": group, "name": name, "sev": sev, "regex": regex, "action": action,
            "min_doc": min_doc, "min_para": min_para, "fix": fix, "src": src, "evidence": evidence,
            "inject": inject, "exempt": list(exempt), "scope": scope, "before": before, "after": after}
    if not len_scale:
        d["len_scale"] = False
    return d


# Branches moved out of a "fix" pattern into a density pattern, because the update's human test texts (essays,
# abstracts, medical discussions written before 2022) use them often: (pattern, exact branch, new pattern).
# S01 got these from JP pass4 in the 2026-12-04 branch merge; 8 of 10 human essays and 5 of 118 abstracts hit them.
DEMOTE = [
    ("S01", r"\bnot only\b[^.!?\n]{1,80}\bbut\b", "S49"),
    ("S01", r"\bnot just\b[^.!?\n]{1,60}\bbut\b", "S49"),
    ("S01", r"\bnot [^.!?\n]{1,40},\s*but\b", "S49"),
    # S04 holds the same correlative forms from HP, KH and CB rows. Its "it isn't X. It's Y" reveals stay "fix".
    ("S04", r"(?:\bnot just\b[^.?!\n]*\bbut\b)", "S49"),
    ("S04", r"(?:\bnot only\b[^.?!\n]*\bbut\b)", "S49"),
    ("S04", r"\bnot [^.!?\n]{1,40},\s*but\b", "S49"),
    ("S04", r"(?:\bnot\s+(?:just|only|merely|simply)\s+[^.?!;]{1,60}\bbut\b)", "S49"),
]

# New thresholds for existing patterns: (pattern, min_doc, min_para, reason).
RETUNE = [
    ("R04", 4, 3, "W (2026): transition words in isolation are 'not a strong tell'. At 3/2 the pattern marked 12 of 39 "
                  "human medical discussions and 7 of 118 abstracts; at 4/3, 6 and 1. The AI sample is still caught"),
]

WIDEN = [
    # GR: "matters because" 132x (Opus 5) and 357x (GPT-6 Astra), "matters more than" 93x, "distinction matters" (0 in
    # human articles), "matters enormously" 15x (Opus 5 vs 5.5). I07 stays density: one real "matters because" is fine.
    ("I07", r"\bmatters\s+because\b|\bmatters\s+more\s+than\b|\b(?:the|this|that)\s+(?:distinction|difference)\s+matters\b|"
            r"\bmatters\s+enormously\b", "GR"),
    # GR: "is more than a _, it" 98x (Opus 5.5)
    ("S01", r"\b(?:is|are|was|were)\s+more\s+than\s+(?:just\s+)?(?:an?|the)\s+[^,.;:!?\n]{1,40},\s*(?:it|this|that|they)"
            r"(?:['’](?:s|re)|\s+(?:is|are|was|were))\b", "GR"),
    # GR: "is not just" 18x and "is not just a _ it is" 153x (Gemini 3.1 Pro), "not only about" 13x (Opus 5.5),
    # "instead it is" 29x (Gemini), "instead it" 8x; W: "Y rather than X" is common in recent output (R05 counts it)
    ("S06", r"\b(?:is|are|was|were)(?:n['’]t|\s+not)\s+just\s+(?:an?|about|the)\b|\bnot\s+only\s+about\b|"
            r"\b(?:does|do|did|is|are|was|were)(?:n['’]t|\s+not)\b[^.!?\n]{1,80}[.;]\s+Instead,?\s+(?:it|they|this|we)\b",
     "GR W"),
    # GR: "together these" 95x (GPT-6 Astra), "looking ahead the" 33x (Opus 5) and 40x (Opus 5.5)
    ("R04", START + r"(?:Together,?\s+these|Taken\s+together|Looking\s+ahead)\b,?", "GR"),
    # CZ, SL: filler before a claim ("worth stating plainly", "honest framing", "Honest caveat:")
    ("I06", r"\bworth\s+(?:stating|saying|naming|spelling\s+out|being\s+clear\s+about)\s+(?:plainly|precisely|clearly|"
            r"explicitly|directly|up\s+front)\b|\b(?:the\s+)?honest\s+(?:framing|caveat|answer\s+is|version\s+is)\b", "CZ SL"),
]

NEW = [
    P("H04", H, "Corrective disclaimer (\"should be treated as X rather than Y\", \"does not establish\")", "S2",
      r"\bshould\s+(?:be\s+)?(?:treated|read|seen|viewed|understood|interpreted|taken|regarded)\s+as\b[^.;!?\n]{1,80}?"
      r"\brather\s+than\b|"
      r"\b(?:does|do|did|would|will|can)\s+not\s+(?:by\s+itself\s+|on\s+its\s+own\s+|alone\s+)?establish\b|"
      r"\bshould\s+not\s+be\s+(?:confused|conflated|equated)\s+with\b|\bshould\s+be\s+(?:distinguished|kept\s+distinct)\s+from\b|"
      r"\b(?:does|do|did|would|will)\s+not\s+(?:by\s+(?:itself|themselves)\s+|on\s+(?:its|their)\s+own\s+|alone\s+|"
      r"necessarily\s+)?(?:mean|imply|show|prove|demonstrate|establish)\s+that\b|"
      r"\bwe\s+(?:therefore\s+|thus\s+|also\s+)?(?:do|did)\s+not\s+claim\b|"
      r"\bis\s+not\s+(?:by\s+itself\s+)?(?:evidence|proof)\s+(?:that|of)\b",
      "density",
      "Cut the disclaimer if the evidence never suggested the stronger claim. If a limit is real, state the scope once, "
      "as a plain fact (\"We tested two rooms.\"), not as a warning about how to read the result",
      "W GR LI CH:D1", min_doc=2, min_para=2,
      evidence="W: these phrasings were rare before mid-2026 (around GPT-5.6); GR: GPT-6 Astra 'does not establish' 275x "
               "vs Opus 5.5, corrective framing 12x human; LI: GPT-5.4+ add not-shown statements, Claude near 0",
      before="The survey does not establish that the policy caused the drop. The figure should be treated as an "
             "estimate rather than a measurement.",
      after="The survey shows the drop, not its cause. The figure is an estimate.", len_scale=False),
    P("H05", H, "Defensive scope and doubt qualifiers (\"a possible source of\", \"would also need to\")", "S3",
      r"\ba\s+(?:possible|potential|likely)\s+source\s+of\b|"
      r"\bmay\s+(?:also\s+)?(?:exist|have\s+(?:influenced|affected|contributed\s+to|biased))\b|"
      r"\bto\s+(?:some|a\s+certain|a\s+limited)\s+(?:extent|degree)\b|"
      r"\bcannot\s+(?:be\s+)?(?:fully\s+|entirely\s+)?rule[ds]?\s+out\b|"
      r"\bnot\s+necessarily\b|"
      r"\bwould\s+(?:also\s+|still\s+|first\s+)?(?:need|have)\s+to\b|"
      r"\b(?:only|solely)\s+(?:under|within)\s+(?:the\s+)?(?:conditions?|settings?|setup|scope|constraints)\b|"
      r"\b(?:results?|findings?|estimates?|conclusions?|effects?|patterns?)\s+(?:may|might|could)\s+not\s+"
      r"(?:hold|generali[sz]e|transfer|apply|extend)\b|"
      r"\bBecause\s+(?:we|the\s+(?:study|team|authors?)|this\s+study)\s+(?:only\s+)?\w+(?:\s+\w+)?\s+only\b",
      "density",
      "Keep a qualifier only where the data really are uncertain. Say the limit once where it applies; do not attach "
      "a condition to every claim",
      "LI CH:D2-D4 UG", min_doc=4, min_para=3,
      evidence="LI: GPT-6 Astra adds ungrounded qualifications to 40-60%+ of result paragraphs, authors' originals "
               "0-0.38 per 100 words; human papers hedge too, so only when 4+ per text (3 in a paragraph)",
      before="Because we tested only one site, the result may not hold elsewhere, and weather was a possible source "
             "of error.",
      after="We tested one site, in dry weather.", len_scale=False),
    P("S47", S, "Number followed by its own gloss (\"The coverage of 61% describes how often...\", \"... This means\")",
      "S3",
      r"\b(?:the|this|that|its|our|their)\s+(?:[\w-]+\s+){0,3}(?:of|at|=)\s+" + NUM + r"\s+" + GLOSS[:-1] +
      r"|describes|illustrates|represents)\b|"
      r"\b(?:Scene|Trial|Case|Run|Sample|Participant|Respondent|Subject|Image|Frame|Episode|Item|Clip|Video|Patient|Site|"
      r"Cluster|Query|Example|Instance|Seed|Batch|Student|Interview)\s+#?\d+\s+(?:illustrates|shows|demonstrates|captures|"
      r"exemplifies|highlights|reveals|makes\s+(?:this|the\s+\w+)\s+concrete)\b|"
      r"\d[\d.,]*\s*(?:%|percent|points?|ms|seconds?|x|times)?[^.!?\n]{0,80}[.!?]\s+(?:This|That|These)\s+(?:(?:number|"
      r"figure|value|result|gap|difference|drop|rise|increase|decrease|rate|score|ratio|pattern|finding)\s+)?" + GLOSS + r"\b|"
      r"\d[\d.,]*\s*(?:%|percent|points?)?[^.!?;\n]{0,60},\s+which\s+" + GLOSS + r"\b",
      "density",
      "Give the number and its consequence in one sentence, or trust the reader. Keep a gloss only where the reader "
      "could not work it out. Leave figure and table call-outs alone",
      "UG CY TY", min_doc=3, min_para=2,
      evidence="UG (GPTZero reason); CY 'This means' tick; TY 'This shows/This means' openers. Not measured: human "
               "results sections also gloss, so only when 3+ per text (2 in a paragraph)",
      before="Recall rose to 0.84. This means the model missed fewer cases.",
      after="Recall rose to 0.84, so the model missed 30 fewer pedestrians.", len_scale=False),
    P("S48", S, "Limitation paired with a remedy (\"a larger sample would...\", \"future work could...\")", "S3",
      r"\bfuture\s+(?:work|studies|research|versions?|iterations?|rounds?)\s+(?:could|should|would|might|will|can|may)\b|"
      r"\ba\s+(?:larger|longer|bigger|broader|wider|more\s+diverse|more\s+varied|follow-up|future|dedicated|controlled|"
      r"fuller|second|tuned)\s+(?:[\w-]+\s+){0,2}(?:would|could|might|will)\s+(?:help|allow|make|show|tell|clarify|confirm|"
      r"reduce|address|test|reveal|give|capture|place)\b|"
      r"\b(?:could|can|would|might|will)\s+be\s+(?:addressed|mitigated|reduced|resolved|overcome|offset|corrected)\s+"
      r"(?:by|with|in|through|using)\b|"
      r"\bto\s+(?:address|mitigate|offset|counter|correct\s+for)\s+(?:this|that|these|it|possible|potential)\b|"
      r"\b(?:we|this\s+study|the\s+study|the\s+team)\s+(?:partly\s+|partially\s+)?(?:mitigated|addressed|offset)\s+"
      r"(?:this|that|these|it)\b",
      "density",
      "List only the limits that change how to read the result, most important first. Drop the stock remedy unless "
      "the writer plans it or it is not obvious",
      "UG W CH:D2,D5", min_doc=3, min_para=2,
      evidence="UG (GPTZero reason); W 'outline-like conclusions about challenges and future prospects'; CH: GPT-6.1 "
               "added 4.7 defensive propositions per 1,000 words vs 0.7 in the source drafts. Human limitation "
               "sections pair too, so only when 3+ per text (2 in a paragraph)",
      before="The sample is small; a larger sample would make the estimate more stable. Weather was dry; future work "
             "could test rain.",
      after="We tested 40 dry-weather frames. Rain is untested.", len_scale=False),
    P("S49", S, "Correlative contrast (\"not only X but also Y\", \"not X, but Y\")", "S3",
      "|".join(dict.fromkeys(b for _, b, t in DEMOTE if t == "S49")), "keep",
      "One of these is normal English. When they pile up, state the point directly",
      "JP:pass4(u) W TY", min_doc=4, min_para=3,
      evidence="W 3.3.1-3.3.2 lists them as negative parallelisms; TY cites a Washington Post count of 'not just X, "
               "but Y' in 6% of ChatGPT chats. Moved from S01 (fix) on 2026-12-06: 8 of 10 human essays and 5 of 118 "
               "human abstracts used one",
      before="The tool not only saves time but also cuts cost, and it is not a toy, but a real product.",
      after="The tool saves time and cuts cost. People use it at work."),
    P("I16", I, "Trade-off denial (\"without sacrificing\", \"without losing\", \"without requiring\")", "S3",
      r"\bwithout\s+(?:sacrificing|losing|compromising|requiring|giving\s+up|trading\s+off|the\s+need\s+(?:for|to))\b",
      "density",
      "Say what the cost is, or cut the claim", "GR", min_doc=2,
      evidence="GR: 'without requiring' 70x (GPT-6 Astra), 'without losing' 5-22x, 'without sacrificing' 4-8x, "
               "'without compromising' 2.6-5x",
      before="The tool runs fast without sacrificing detail.", after="The tool runs fast; small text gets blurry.",
      len_scale=False),
]
