# -*- coding: utf-8 -*-
"""Patterns added in the full re-merge (2026-12-04).

The first merge (2026-12-03) mapped every source item to some pattern but did not check that the
pattern caught the source's own bad examples. The user asked to merge all the logic, leaving out only
duplicates. This file holds what that second pass added:

  WIDEN  extra alternatives appended to an existing pattern (id, regex, sources)
  NEW    new patterns, inserted after the last pattern of the same group

catalog.py applies both. Regexes marked with a source key come from that source's own regex in the
extraction (scratchpad en_extract), adjusted only where noted.
"""

S, R, W, I, H, A, C, F, PU, V, XF = ("S Structure (contrast and setup frames)", "R Rhythm", "W Word choice",
                                     "I Inflation and puffery", "H Hedging", "A Authority", "C Chatbot residue",
                                     "F Formatting", "P Punctuation", "V Voice", "X Filler")
FORMAL = ("report", "paper", "docs")
START = r"(?:^|(?<=[.!?]\s)|(?<=[.!?][\"'”’)]\s))"
NEG = r"(?:didn['’]t|did\s+not|doesn['’]t|does\s+not|won['’]t|can['’]t|wasn['’]t|isn['’]t)"
# Greek and Cyrillic letters (built from code points so no escape sequence sits in the source)
GREEK_CYR = "[" + chr(0x0370) + "-" + chr(0x03FF) + chr(0x0400) + "-" + chr(0x04FF) + "]"


def _own(*keys):
    """Alternation of whole source regexes kept in source_regex.OWN."""
    from source_regex import OWN
    return "|".join("(?:%s)" % OWN[k] for k in keys)


def _s46():
    """Alternation of the UNION rows aimed at S46 (loose contrast frames, density)."""
    from source_regex import UNION
    return "|".join("(?:%s)" % rx for t, k, rx in UNION if t == "S46")


def P(pid, group, name, sev, regex, action, fix, src, min_doc=0, min_para=0, evidence="observed", inject="",
      exempt=(), scope="", before="", after=""):
    return {"id": pid, "group": group, "name": name, "sev": sev, "regex": regex, "action": action,
            "min_doc": min_doc, "min_para": min_para, "fix": fix, "src": src, "evidence": evidence,
            "inject": inject, "exempt": list(exempt), "scope": scope, "before": before, "after": after}


WIDEN = [
    # BL:4 staged run-up: "This post is about ...", "the hard part is", "the part that matters"
    ("S13", r"\bthis\s+(?:post|essay|article|piece|thread|newsletter|talk)\s+is\s+(?:about|for)\b|"
            r"\bthe\s+(?:hard|new)\s+part\s+is\b|\bthe\s+part\s+(?:that\s+matters|worth)\b|\bthe\s+thing\s+is\b|"
            r"\breal\s+talk\b|\bquick\s+note\b|\bheads\s+up\b", "BL:4"),
    # CB, KJ template phrases
    ("S28", r"\ban?\s+(?:major|significant|crucial|important|huge|giant|key|bold|meaningful|monumental|critical|vital|pivotal|"
            r"transformative)\s+step\s+(?:forward\s+(?:for|in)\b|toward|towards)|"
            r"\bwhether\s+you['’]re\s+(?:an?\s+)?[\w-]+(?:\s+[\w-]+){0,3}\s+or\s+(?:an?\s+)?[\w-]+", "CB KJ"),
    # KJ second-person conditional
    ("S32", r"\bif\b[^.?!\n]{2,50}\b(?:is|are)\s+the\s+real\s+draw\b|\bthe\s+real\s+draw\s+for\s+your\b", "KJ"),
    # CB real/actual inflation
    ("W03", r"\b(?:real|actual)\s+(?:reward|sustainability|impact|value|results?|outcomes?|difference|progress|leverage|insight)\b",
     "CB"),
    # KJ AI-discourse bleed
    ("W08", r"\bfor\s+whoever\s+comes\s+next\b", "KJ"),
    # KJ quietly, also inside markdown emphasis
    ("W09", r"\bquietly\*{0,2}\s+becom\w*", "KJ"),
    # JP superficial -ing without the leading comma
    ("I02", r"\bhighlighting\s+the\s+(?:importance|need|value|role|significance)\s+of\b", "JP"),
    # CB staged discovery
    ("I08", r"\bthe\s+real\s+story\s+(?:here\s+)?(?:is|was)\b", "CB"),
    # CB parenthetical hedge with commas
    ("H02", r"\((?:and|or|but),?\s+(?:increasingly|more\s+precisely|arguably|perhaps|more\s+importantly|crucially|"
            r"more\s+accurately|more\s+likely),?\s", "CB"),
    # BL:23 guesses about a life
    ("C03", r"\b(?:likely|probably|presumably)\s+(?:grew\s+up|studied|began|was\s+raised|came\s+from)\b|\bit\s+is\s+believed\s+that\b|"
            r"\bmaintains?\s+a\s+low\s+profile\b|\bkeeps?\s+(?:her\s+|his\s+|their\s+)?personal\s+details\s+private\b|"
            r"\bnot\s+widely\s+(?:documented|disclosed)\b|\bin\s+the\s+(?:provided|available)\s+sources\b", "BL:23"),
    # CB AI tool URL parameters
    ("C06", r"\butm_source=(?:claude|anthropic|perplexity|gemini|bard|copilot|grok|openai|chatgpt)[\w.]*|"
            r"\breferrer=(?:grok|chatgpt|claude|perplexity|gemini|copilot)[\w.]*", "CB"),
    # KJ false agency
    ("V04", r"\bthe\s+(?:complaint|feedback|problem|bug|question|idea|mistake|failure|frustration)\s+becomes?\s+(?:an?|the)\s+\w+", "KJ"),
]

NEW = [
    P("S34", S, "Aphorism formula (\"X is the language of Y\", \"becomes a trap\", \"not a tool but a mirror\")", "S1",
      r"\b(?:is|are)\s+(?:the\s+)?(?:language|currency|grammar|architecture)\s+of\s+(?:trust|love|power|belief|attention|care|"
      r"leadership|success|change|connection|belonging|memory|loss|grief|hope|growth|innovation)\b|\bbecomes?\s+a\s+trap\b|"
      r"\bnot\s+an?\s+\w+\s+but\s+an?\s+(?:mirror|lens|window|map)\b|\bthe\s+deeper\s+issue\b|\bthe\s+heart\s+of\s+the\s+matter\b|"
      r"\bthe\s+real\s+question\s+is\b", "fix",
      "Replace the saying with the specific claim it gestures at. Keep quotations and established idioms (time is money)",
      "BL:3 CB"),
    P("S35", S, "Arguing with no one (\"I'm not saying\", \"This isn't mainly about\", \"A tempting approach would be\")", "S2",
      r"\b(?:this\s+isn['’]t\s+(?:mainly\s+|really\s+|just\s+)?about|i['’]m\s+not\s+(?:saying|arguing|suggesting)|"
      r"don['’]t\s+get\s+me\s+wrong|this\s+is\s+not\s+to\s+say|some\s+might\s+say|a\s+tempting\s+approach\s+would\s+be|"
      r"one\s+might\s+be\s+tempted\s+to|an\s+obvious\s+approach\s+would\s+be|you\s+might\s+think|it\s+would\s+be\s+easy\s+to\s+just)\b",
      "fix", "Remove the defense. If it holds a real claim, state the claim. Keep an objection the text attributes or answers in full",
      "BL:5"),
    P("S36", S, "Two-beat negation (\"It didn't ask. It didn't wait.\")", "S2",
      r"\b(\w+)\s+" + NEG + r"\s+\w+\.\s+\1\s+" + NEG + r"\s+\w+\.", "density",
      "Merge into one sentence that says what happened", "CB", min_doc=2,
      evidence="CB negation-chain with two beats. Three or more beats are S07"),
    P("S37", S, "\"By the time X, I was Y\" formula", "S3",
      r"\bby\s+the\s+time\s+[^,.!?\n]{3,60},\s+(?:I|we|he|she|they|it)\s+(?:was|were|had|['’]d)\b", "density",
      "Say what happened in order", "HP KH", min_doc=2),
    P("S38", S, "\"X that isn't X\" formula (\"an apology that isn't an apology\")", "S2",
      r"\b(\w{3,})\s+that\s+(?:isn['’]t|is\s+not|wasn['’]t|was\s+not)\s+(?:really\s+)?(?:an?\s+|the\s+)?\1\b", "fix",
      "Say what it actually is", "HP KH"),
    P("S39", S, "\"What if ...?\" opener", "S3", START + r"What\s+if\b.{0,140}?\?", "density",
      "State the idea instead of posing it", "KJ", min_doc=2, evidence="KJ rhetorical setups; ordinary English once"),
    P("S40", S, "Standalone opener (\"Honestly?\", \"Look,\")", "S2",
      START + r"(?:Honestly\?|Look,|Real\s+talk[,:.])", "fix",
      "Remove the run-up and state the point. 'Honestly' or 'look' inside a casual sentence is ordinary", "BL:4",
      inject="Never add these openers to sound human (jpeggdev says to; this skill does not)"),
    P("S41", S, "Quantity-means-implication (\"Nine hours means you can ...\")", "S3",
      r"\b(?:\d[\d,.]*|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s+\w+\s+means\b", "density",
      "Strip the 'means' clause if it only tells the reader how to feel about a number", "KJ", min_doc=2,
      evidence="KJ: per-document frequency tell; a single instance is ordinary prose"),
    P("S42", S, "On-page arithmetic (\"That's $110 each\")", "S3",
      r"\bthat['’]s\s+(?:close\s+to\s+|about\s+|roughly\s+)?\$?\d[\d,.]*\s+(?:\w+\s+)?(?:each|a\s+day|a\s+month|per\b)|"
      r"\bon\s+\d[\d,]*\s+\w+,\s+that['’]s\b", "density",
      "Check the numbers, then show only the result. Keep the derivation when the reader must act on it (a cost split, a dose)",
      "KJ", min_doc=2),
    P("W12", W, "Unnecessary hyphen (\"code-base\", \"in real-time\", \"works out-of-the-box\")", "S3",
      r"(?-i:\bresearch-impact\s+aggregat(?:or|ion)s?\b)|(?-i:\bdata-source\s+strateg(?:y|ies)\b)|(?-i:\bPython-package\s+usage\b)|"
      r"(?-i:\bRust-crate\s+usage\b)|(?-i:\btotal-downloads\s+figures?\b)|(?-i:\bcode-base\b)|(?-i:\bdata-set\b)|"
      r"(?-i:\btime-frame\b)|(?-i:\broad-map\b)|"
      r"\bin\s+real-time(?=\s*(?:[,.!?;:]|$)|\s+(?:across|as|because|but|during|for|from|on|through|until|via|when|while|with|without)\b)|"
      r"\b(?:for|over)\s+the\s+long-term(?=\s*(?:[,.!?;:]|$)|\s+(?:across|because|but|by|during|for|from|on|through|until|when|while|with)\b)|"
      r"\b(?:functions?|operates?|runs?|ran|running|works?|worked|working)\s+out-of-the-box\b", "fix",
      "Remove the hyphen or close the compound (codebase, in real time). Keep it before a noun: real-time analytics",
      "CB", evidence="CB: zero authorship weight; a spelling fix"),
    P("I14", I, "Vague association (\"associated with\", \"in connection with\")", "S2",
      r"\b(?:is|was|are|were|been|being)\s+associated\s+with\b|\bin\s+(?:association|connection)\s+with\b", "ask",
      "Name the relationship (founded, conducts, was part of). If the writer does not know it, keep the vague wording",
      "BL:14", exempt=FORMAL, evidence="BL. Science and reports use 'associated with' for correlation, so formal genres are exempt"),
    P("I15", I, "Vague benefit with no number (\"reduced friction\", \"improved efficiency\")", "S3",
      r"\b(?:reduc\w+|remov\w+|eliminat\w+|cut(?:ting)?)\s+friction\b|"
      r"\b(?:improv\w+|boost\w+|increas\w+|enhanc\w+|drive[sn]?|driving)\s+(?:efficiency|productivity|engagement|outcomes|collaboration|alignment)\b",
      "density", "Give the measured change (load time, minutes, error rate) or cut", "KH", min_doc=2, exempt=FORMAL),
    P("X06", XF, "\"The question of whether\"", "S3", r"\bthe\s+question\s+of\s+whether\b", "density",
      "Ask the question or answer it", "KJ", min_doc=2, evidence="KJ acknowledgment loops; ordinary English once"),
    P("C11", C, "Look-alike letters (Greek or Cyrillic inside a Latin word)", "S1",
      r"(?<=[A-Za-z])" + GREEK_CYR + r"|" + GREEK_CYR + r"(?=[A-Za-z])", "fix",
      "Retype the word in plain Latin letters", "CB", scope="raw",
      evidence="CB normalization flag: a bypass trick, not a writing habit; flagged so it gets fixed"),
    P("F09", F, "Heading written for effect (\"The decision, on one screen\")", "S3",
      r"^.{2,40},\s+(?:on|in)\s+(?:one|a\s+single)\s+(?:screen|page|slide|chart|table|place)\s*$", "format",
      "Name what the section holds (How the six options compare)", "BL:20", min_doc=1, scope="heading"),
    P("F10", F, "List label repeated in its text (\"Performance: performance improved\")", "S2",
      r"^[ \t]*(?:[-*+][ \t]+)?\**([A-Za-z]+)\**[ \t]*:\**[ \t]+\1\b", "format",
      "Drop the label or write the item as a sentence", "KJ CB", min_doc=1, scope="raw"),
    P("F11", F, "Hard-wrapped prose (line breaks inside sentences)", "S3",
      r"(?:^[^\n#>*|\-][^\n]{48,80}[a-z,]\n(?=[a-z])){3,}", "format",
      "Join the lines; let the reader's screen wrap them", "CB", min_doc=1, scope="raw", exempt=FORMAL,
      evidence="CB: only where newlines show literally (email, chat, social)"),
    # --- found by the branch check (every alternative of every source regex sampled); regexes in source_regex.OWN ---
    P("S43", S, "Indirect negative description (\"a fix that isn't working\")", "S3",
      _own("HP:structures/formulaic-x-that-isnt-y", "KH:structures/formulaic-x-that-isnt-y"), "keep",
      "Say it directly: \"the fix is broken\". Leave real restrictive clauses alone (\"the door that isn't locked\")",
      "HP KH", min_doc=3, evidence="HP: any occurrence; kept to 3+ here because the bare form is everyday English", before="It was an apology that isn't an apology.", after="It was not an apology."),
    P("S44", S, "Sentences opening with a Wh- word (What, When, Where, Which, Who, Why, How)", "S3",
      _own("HP:structures/wh-sentence-starters", "KH:structures/wh-sentence-starters"), "keep",
      "Restructure the pile-up of Wh- openers. Real questions stay", "HP KH", min_doc=4, min_para=3,
      evidence="HP: restructure any; shown only when 4+ per text (3 in a paragraph) since questions are normal", before="What makes this hard is the timing.", after="The timing makes this hard."),
    P("S45", S, "Paragraph opening with \"So\"", "S3",
      _own("HP:structures/so-paragraph-starter", "KH:structures/so-paragraph-starter"), "density",
      "Start with the point instead of \"So\"", "HP KH", min_doc=2, scope="raw", before="So we tried again.", after="We tried again."),
    P("S46", S, "Loose contrast frame (\"goes beyond\", \"less X, more Y\", \"more than just\")", "S3",
      _s46(), "density",
      "State what it is. KJ allows at most one contrast frame per piece", "KJ HD", min_doc=2, before="This goes beyond a simple fix.", after="This fixes the root cause."),
    P("C12", C, "Chat offer or hand-off (\"Would you like...\", \"Let me know\", \"Here is a...\")", "S2",
      _own("AD:20", "TS:20", "BL:22"), "density",
      "Cut offers and hand-offs that belong to a chat window. A real email may keep one \"let me know\"",
      "AD:20 TS:20 BL:22", min_doc=2, exempt=("email",),
      evidence="AD: counted toward a per-100-words density score; here 2+ per text", before="Would you like me to draft the email?", after="The draft is attached."),
    P("C13", C, "Numbered reasoning steps as monologue (\"Step 1:\", \"Let me think step by step\")", "S2",
      _own("KJ:reasoning-chain"), "ask",
      "State the conclusion, then the evidence. Real instructions keep their steps", "KJ", exempt=("docs", "report", "paper"), before="Step 1: identify the problem.", after="The problem is the login flow."),
    P("F12", F, "Lowercase after a colon", "S3",
      _own("PG:patterns/colon-sentence-case"), "keep",
      "PG prefers sentence case after a colon. Style choice, not an AI sign alone", "PG", min_doc=4,
      evidence="PG: style preference; shown only when 4+ per text", before="The answer: we wait.", after="The answer is to wait."),
    P("P02", PU, "Curly quotation marks", "S3",
      r"[“”]|(?<![A-Za-z])[‘’]|[‘’](?![A-Za-z])", "format",
      "Use straight quotes if the destination expects them. Curly apostrophes inside words are left alone",
      "BL:21 AD:19 TS:19 HD JP KJ MS CB", min_doc=1, scope="raw",
      evidence="fp 13/1: smart punctuation leaned HUMAN in the false-positive study. Merged at the user's request; treat as formatting only"),
]
