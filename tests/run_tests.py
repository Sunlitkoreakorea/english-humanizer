#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""english-humanizer 시험. python run_tests.py"""
import contextlib
import io
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(SK, "scripts"))
sys.stdout.reconfigure(encoding="utf-8")

import catalog  # noqa: E402
import diagnose  # noqa: E402
import guard  # noqa: E402
import measure  # noqa: E402
from en_text import read_blocks, split_sentences  # noqa: E402

RESULTS = []
TMP = tempfile.mkdtemp(prefix="enhum_")


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))


def tmpfile(text, name="t.md"):
    p = os.path.join(TMP, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p


def quiet(fn, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fn(*a)
    return rc, buf.getvalue()


CAT = {p["id"]: p for p in catalog.compiled()}


def hits(pid, text):
    return bool(CAT[pid]["_re"].search(text))


# ---------------------------------------------------------------- 1. 목록 자체
dup, bad = catalog.check()
check("catalog: no duplicate ids, all compile", not dup and not bad, "%s %s" % (dup, bad))
pj = json.load(open(os.path.join(SK, "references", "patterns.json"), encoding="utf-8"))
check("patterns.json matches catalog.py (run catalog.py --dump)",
      [(p["id"], p["regex"]) for p in pj] == [(p["id"], p["regex"]) for p in catalog.PATTERNS])
check("catalog size about 100", 90 <= len(catalog.PATTERNS) <= 110, str(len(catalog.PATTERNS)))
lex = json.load(open(os.path.join(SK, "references", "lexicon.json"), encoding="utf-8"))["entries"]
okre = True
for e in lex:
    try:
        re.compile(e["regex"], re.I)
        if e.get("exclude"):
            re.compile(e["exclude"], re.I)
    except re.error:
        okre = False
check("lexicon: all regexes compile", okre)
check("lexicon: tiers are change/conditional", all(e["tier"] in ("change", "conditional") for e in lex))
check("lexicon: ids unique", len({e["id"] for e in lex}) == len(lex))
check("lexicon: 'change' tier stays small (perception only, fp 30/39)", sum(e["tier"] == "change" for e in lex) <= 40)

# ---------------------------------------------------------------- 2. 목록의 예문 (before 는 걸리고 after 는 안 걸림)
for p in catalog.PATTERNS:
    if p["before"]:
        check("example before caught: %s" % p["id"], hits(p["id"], p["before"]), p["before"])
        check("example after clean: %s" % p["id"], not hits(p["id"], p["after"]), p["after"])

# ---------------------------------------------------------------- 3. 꼭 잡아야 하는 것
POS = [
    ("S01", "This isn't a tooling problem. It's a trust problem."),
    ("S01", "It's not just a framework, it's a philosophy."),
    ("S01", "Not just a song, it's a statement."),
    ("S01", "The tool stops being a toy and starts being infrastructure."),
    ("S04", "The question isn't whether remote work will last. It's how we adapt."),
    ("S05", "Not because it was easy. Because it was right."),
    ("S07", "No setup. No config. No waiting."),
    ("S08", "It wasn't luck. It wasn't timing. It was work."),
    ("S12", "Here's what nobody tells you about hiring."),
    ("S13", "Here's the thing: most plans fail."),
    ("S15", "The result? A 40% drop in errors."),
    ("S16", "Sound familiar? Most teams do this."),
    ("S18", "In today's fast-paced world, teams need focus."),
    ("S18", "In a world where everything is connected, privacy matters."),
    ("S19", "Imagine a world where every student has a tutor."),
    ("S23", "The future looks bright for the industry."),
    ("S24", "We're only getting started."),
    ("S26", "Let's dive in."),
    ("R01", "That's it. That's the whole strategy."),
    ("R02", "Fast. Cheap. Reliable."),
    ("I01", "The festival plays a pivotal role in the town."),
    ("I01", "It was a watershed moment for the company."),
    ("I02", "The city added lanes, highlighting its commitment to safety."),
    ("I03", "The village is nestled in the hills."),
    ("I05", "Scale without sacrificing quality."),
    ("I06", "Let that sink in."),
    ("H01", "This could potentially reduce costs."),
    ("A01", "Studies show that sleep improves memory."),
    ("A03", "She maintains a strong digital presence on Instagram."),
    ("C01", "Certainly! Here is the summary you asked for."),
    ("C01", "I hope this helps!"),
    ("C02", "Great question! The answer depends."),
    ("C03", "As of my last update, the law had not passed."),
    ("C03", "Her early life is not widely documented."),
    ("C04", "Dear [Recipient Name], thank you."),
    ("C07", "Let me think step by step about this."),
    ("C08", "I hope this email finds you well."),
    ("X01", "It is important to note that the survey was voluntary."),
    ("X03", "Here's what caught my eye in the report."),
    ("V03", "The plan was *chef's kiss* perfect."),
    ("V06", "That song hits different at night."),
]
for pid, t in POS:
    check("catches %s: %s" % (pid, t[:40]), hits(pid, t), t)
check("C06 utm in raw text", hits("C06", "see https://x.org/a?utm_source=chatgpt.com for more"))
check("C10 zero-width space", hits("C10", "abc" + chr(0x200B) + "def"))
check("C05 citation leak", hits("C05", "as shown turn0search1 earlier"))
check("S07 comma chain", hits("S07", "No meetings, no emails, no Slack."))
check("S07 did-not chain", hits("S07", "We did not plan. We did not test. We did not ship."))
one = {"count": 1, "max_para": 1, "hits": []}
check("P01 a single em dash is fixed (writer's rule)", diagnose.decide(CAT["P01"], one) == "fix")
check("P01 catches em dash", hits("P01", "The plan worked" + chr(0x2014) + "mostly."))
check("P01 catches spaced en dash", hits("P01", "The plan worked " + chr(0x2013) + " mostly."))
check("P01 catches spaced double hyphen", hits("P01", "The plan worked -- mostly."))
check("P01 skips number ranges", not hits("P01", "It ran from 2019" + chr(0x2013) + "2021 in pages 4-9."))

# ---------------------------------------------------------------- 4. 걸리면 안 되는 보통 영어 (오탐)
NEG = [
    ("W01", "He served as a captain in the navy."),
    ("C01", "Let me know if you have questions about the schedule."),
    ("C01", "Feel free to reach out if anything changes."),
    ("S04", "The problem isn't solved yet, but we are close."),
    ("R02", "Dr. Smith arrived. He sat."),
    ("S08", "We didn't go. We didn't want to."),
    ("I06", "You already know him from class."),
    ("I06", "I need to do the work before Friday."),
    ("S13", "Look, I tried my best."),
    ("S16", "What if it rains tomorrow?"),
    ("C09", "The question of whether to stay was hard."),
    ("S01", "I wasn't hungry, so I skipped lunch."),
    ("S15", "Did you get the result? I did not."),
    ("I02", "Prices rose, and wages followed."),
    ("A01", "My study shows a small effect (Kim, 2024)."),
    ("S18", "In today's meeting we picked a date."),
    ("W09", "She quietly closed the door."),
    ("F07", "Plain text with no markup at all."),
    ("C10", "Ordinary text with normal spaces."),
]
for pid, t in NEG:
    check("no false hit %s: %s" % (pid, t[:40]), not hits(pid, t), t)

# ---------------------------------------------------------------- 5. 장르 제외, 인용 제외
blocks = read_blocks(tmpfile("Let me know if you have questions. Feel free to reach out anytime.\n"))
cnt_email = diagnose.count_patterns(blocks, list(CAT.values()), "email")
cnt_essay = diagnose.count_patterns(blocks, list(CAT.values()), "essay")
check("C08 exempt in email", "C08" not in cnt_email)
check("C08 counted in essay", "C08" in cnt_essay)
blocks = read_blocks(tmpfile('The memo said "it is important to note that sales fell" and nothing more.\n'))
check("quoted text is not counted", "X01" not in diagnose.count_patterns(blocks, list(CAT.values()), "essay"))
blocks = read_blocks(tmpfile("# Key Takeaways\n\ntext.\n\n# Final Thoughts\n\nmore text.\n"))
c = diagnose.count_patterns(blocks, list(CAT.values()), "essay")
check("F08 stock headings found in essay", "F08" in c and c["F08"]["count"] == 2)
check("F08 exempt in report", "F08" not in diagnose.count_patterns(blocks, list(CAT.values()), "report"))

# ---------------------------------------------------------------- 6. 낱말 목록
LEX = diagnose.load_lexicon()
blocks = read_blocks(tmpfile("We delve into the tapestry of ideas. The landscape architecture firm won. Robust results.\n"))
lh = diagnose.lexical_hits(blocks, LEX, "essay")
check("lexicon: delve found (change)", "L-delve" in lh)
check("lexicon: 'landscape architecture' excluded", "L-landscape" not in lh)
check("lexicon: robust counted in essay", "L-robust" in lh)
check("lexicon: robust skipped in paper", "L-robust" not in diagnose.lexical_hits(blocks, LEX, "paper"))
blocks = read_blocks(tmpfile("We delved deeper. She is delving again.\n"))
check("lexicon: inflections (delved, delving)", len(diagnose.lexical_hits(blocks, LEX, "essay").get("L-delve", [])) == 2)

# ---------------------------------------------------------------- 7. 원본 예문 범위
ex = json.load(open(os.path.join(HERE, "source_examples.json"), encoding="utf-8"))
lexc = [re.compile(e["regex"], re.I) for e in lex]
pool = [e for e in ex if e["kind"] != "judgment"]
got = sum(1 for e in pool if any(p["_re"].search(e["text"]) for p in CAT.values()) or any(r.search(e["text"]) for r in lexc))
check("source examples caught >= 85%% (%d/%d)" % (got, len(pool)), got >= 0.85 * len(pool))

# ---------------------------------------------------------------- 8. 1층 측정
M = measure.measure_blocks(read_blocks(os.path.join(HERE, "uniform_sample.md")))
fl, _ = measure.judge(M, "essay")
kinds = {(f["metric"], f["strength"]) for f in fl}
check("uniform text: sentence uniformity is strong", ("sent_len_cv", "strong") in kinds, str(kinds))
check("uniform text: paragraph uniformity is strong", ("para_len_cv", "strong") in kinds, str(kinds))
M2 = measure.measure_blocks(read_blocks(os.path.join(HERE, "ai_sample.md")))
fl2, _ = measure.judge(M2, "essay")
check("em dash counted in layer 1 (flagged by P01)", M2["em_dash_1000"] > 0)
M3 = measure.measure_blocks(read_blocks(tmpfile("One short note. It has two sentences.\n")))
check("short text: no flags", measure.judge(M3, "essay")[0] == [])
bl = "Intro line here.\n\n" + "\n".join("- %s" % w for w in ("Speed", "Clear pricing", "Fast support", "Simple setup", "Good docs", "Low cost")) + "\n"
M4 = measure.measure_blocks(read_blocks(tmpfile(bl)))
check("noun-phrase bullet run detected", M4["np_bullet_run"] == 6, str(M4["np_bullet_run"]))
bl2 = "\n".join("- We %s the main server every single day." % v for v in ("check", "restart", "patch", "test", "log", "watch")) + "\n"
check("full-sentence bullets are not a noun-phrase run", measure.measure_blocks(read_blocks(tmpfile(bl2)))["np_bullet_run"] == 0)

# ---------------------------------------------------------------- 9. 문장 나누기
check("split: abbreviations", len(split_sentences("Dr. Smith went home. He slept at 9.30 p.m. on Monday.")) == 2,
      str(split_sentences("Dr. Smith went home. He slept at 9.30 p.m. on Monday.")))
check("split: e.g. and decimals", len(split_sentences("Use tools, e.g. a timer. It costs 3.5 dollars.")) == 2)

# ---------------------------------------------------------------- 10. 검문
orig = "Our survey of 120 students found that sleep may improve grades. It might also help mood. \"Sleep is fuel,\" one said.\n"
a = tmpfile(orig, "a.md")
rc, out = quiet(guard.main, [a, tmpfile(orig, "same.md")])
check("guard: identical text passes", rc == 0 and "Result: PASS" in out, out[:200])
rc, out = quiet(guard.main, [a, tmpfile(orig.replace("120", "150"), "num.md")])
check("guard: changed number fails", rc == 1 and "numbers" in out)
rc, out = quiet(guard.main, [a, tmpfile(orig.replace(" may improve", " improves").replace("It might also", "It also"), "hedge.md")])
check("guard: dropped hedges fail", rc == 1 and "hedges dropped" in out, out[:300])
rc, out = quiet(guard.main, [a, tmpfile(orig.replace("Sleep is fuel", "Sleep is key"), "quote.md")])
check("guard: changed quote fails", rc == 1 and "quote" in out)
rc, out = quiet(guard.main, [os.path.join(HERE, "ai_sample.md"), os.path.join(HERE, "ai_sample_fixed.md")])
check("guard: heavy rewrite fails at default 50%", rc == 1 and "words changed" in out)
rc, out = quiet(guard.main, [os.path.join(HERE, "ai_sample.md"), os.path.join(HERE, "ai_sample_fixed.md"), "--max-change", "80"])
check("guard: heavy rewrite passes with consent (--max-change 80)", rc == 0, out[:300])
rc, out = quiet(guard.main, [a, tmpfile(orig, "len.md"), "--max-words", "10"])
check("guard: word limit", rc == 1 and "word limit" in out)
EM = chr(0x2014)
dorig = "We tested it twice" + EM + "once in May and once in June. It held up.\n"
d0 = tmpfile(dorig, "d0.md")
rc, out = quiet(guard.main, [d0, tmpfile(dorig, "d1.md")])
check("guard: em dash left fails", rc == 1 and "em dashes left" in out, out[:300])
rc, out = quiet(guard.main, [d0, tmpfile(dorig, "d2.md"), "--keep-dashes"])
check("guard: --keep-dashes lets it pass", rc == 0, out[:300])
rc, out = quiet(guard.main, [d0, tmpfile("We tested it twice, once in May and once in June. It held up.\n", "d3.md")])
check("guard: dash rewritten passes", rc == 0 and "em dashes 1 -> 0" in out, out[:300])
qd = "She said \"wait" + EM + "not yet\" and left.\n"
rc, out = quiet(guard.main, [tmpfile(qd, "q0.md"), tmpfile(qd, "q1.md")])
check("guard: dash inside a quotation is not counted", rc == 0, out[:300])

# ---------------------------------------------------------------- 11. 진단 전체
rc, out = quiet(diagnose.main, [os.path.join(HERE, "ai_sample.md"), "--json", os.path.join(TMP, "d.json")])
d = json.load(open(os.path.join(TMP, "d.json"), encoding="utf-8"))
check("diagnose runs and writes json", rc == 0 and {"metrics", "patterns", "lexicon", "route"} <= set(d))
check("diagnose: sample shows S01, S15, S18, I01", all(k in d["patterns"] for k in ("S01", "S15", "S18", "I01")), str(list(d["patterns"])))
check("diagnose: watch-list cluster shown", "[Cluster]" in out)
rc, out = quiet(diagnose.main, [os.path.join(HERE, "ai_sample_fixed.md")])
check("diagnose: fixed sample needs nothing", "nothing to fix" in out or "light" in out, out[-300:])
check("user rules layer loads", diagnose.load_user_rules() is not None)

# ---------------------------------------------------------------- 결과
fails = [r for r in RESULTS if not r[1]]
for name, ok, detail in RESULTS:
    if not ok:
        print("FAIL  %s   %s" % (name, detail[:200]))
print("%d tests, %d passed, %d failed" % (len(RESULTS), len(RESULTS) - len(fails), len(fails)))
sys.exit(1 if fails else 0)
