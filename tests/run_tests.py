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
check("catalog size about 129 (2026-12-06 update)", 125 <= len(catalog.PATTERNS) <= 140, str(len(catalog.PATTERNS)))
from source_regex import OWN, UNION  # noqa: E402
check("source_regex: every UNION target is a catalog pattern", all(t in CAT for t, _, _ in UNION),
      str([t for t, _, _ in UNION if t not in CAT]))
okr = True
for _, _, rx in UNION + [(None, None, v) for v in OWN.values()]:
    try:
        re.compile(rx, re.I | re.M)
    except re.error:
        okr = False
check("source_regex: all branches compile", okr)
# 읽어야 아는 규칙: 원본의 판단 항목이 모두 judgment-rules 에 있고, J 요약표의 항목이 모두 규칙으로 이어짐
JR = json.load(open(os.path.join(SK, "references", "judgment-rules.json"), encoding="utf-8"))["rules"]
check("judgment-rules: 100+ rules, ids unique", len(JR) >= 100 and len({r["id"] for r in JR}) == len(JR), str(len(JR)))
MM = json.load(open(os.path.join(SK, "references", "merge-map.json"), encoding="utf-8"))
jr_ids = {r["id"] for r in JR}
check("merge map: no item partly merged or missing", all(r["status"] in ("pattern", "rule", "excluded") for r in MM),
      str([(r["src"], r["src_id"]) for r in MM if r["status"] not in ("pattern", "rule", "excluded")][:5]))
check("merge map: every judgment item points to a rule", all(r["where"] in jr_ids for r in MM if r["status"] == "rule"))
check("merge map: excluded items give a reason", all(r["note"] for r in MM if r["status"] == "excluded"))
links = catalog.judgment_links()
check("J summary: all %d checks lead to full rules" % len(catalog.JUDGMENT), len(links) == len(catalog.JUDGMENT) >= 26 and all(links.values()),
      str([k for k, v in links.items() if not v]))
md = open(os.path.join(SK, "references", "judgment-rules.md"), encoding="utf-8").read()
check("judgment-rules.md lists every rule", all("%s " % r["id"] in md for r in JR))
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
check("lexicon: tiers are change/conditional/weak", all(e["tier"] in ("change", "conditional", "weak") for e in lex))
check("lexicon: every weak entry says why", all(e.get("why_weak") for e in lex if e["tier"] == "weak"))
check("lexicon: about 1000 entries after full merge", 900 <= len(lex) <= 1100, str(len(lex)))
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
    # 2026-12-04 다시 합치기: 처음에 빠졌던 원본 정규식 갈래와 새 패턴
    ("S43", "This is a fix that isn't a fix."),
    ("S44", "When you think about it, the plan is simple."),
    ("S45", "So the plan failed.\n\nSo we tried again."),
    ("S46", "Less noise, more signal."),
    ("S46", "It is more than just a tool."),
    ("S46", "The question isn't whether to act."),
    ("C12", "Let me know if you'd like me to expand on any section."),
    ("C13", "Here's my thought process: the cost is too high."),
    ("F12", "One rule matters: never skip testing."),
    ("F04", "- " + chr(0x2192) + " Next step"),
    ("P01", "We tried it - it worked."),
    ("S04", "Not because of money, but because of time."),
    ("S04", "It wasn't the budget. It was trust."),
    ("S04", "Trust isn't the problem, speed is."),
    ("S08", "No fluff, no filler, just results."),
    ("S09", "Clean code, no guessing."),
    ("W01", "The museum boasts a large collection."),
    ("W01", "The hall is serving as a shelter."),
    ("I02", "The bridge opened, symbolizing a new era."),
    ("A01", "It is widely believed that sleep matters."),
    ("X05", "The project left an indelible mark on the city."),
    ("R02", "He ran. She hid. They waited."),
    ("S37", "By the time we landed, I was exhausted."),
    ("V04", "The data tells us that sales fell."),
    ("S13", "Let me be clear: we will ship on time."),
    ("S14", "The catch: it costs more."),
    ("S33", "Think of it as a bouncer at a nightclub."),
    ("W12", "We track data in real-time."),
    ("C03", "I don't have access to real-time data."),
    ("S21", "Despite its challenges, the town continues to thrive."),
    ("P02", chr(0x201C) + "Hi," + chr(0x201D) + " she said."),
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
    ("P02", "It's the team's plan."),
    ("P01", "Pages 4 - 9 are blank."),
    ("S09", "He came, no doubt about it."),
]
for pid, t in NEG:
    check("no false hit %s: %s" % (pid, t[:40]), not hits(pid, t), t)
# 사람 글에도 흔한 꼴은 한 번만 나오면 고치라고 하지 않음 (keep, density)
for pid, t in [("S43", "The door that isn't locked is in the back."), ("S44", "What time is it?"),
               ("S45", "So we left."), ("F12", "Note: bring water."), ("S46", "The problem isn't solved yet.")]:
    n = len(CAT[pid]["_re"].findall(t))
    check("one hit is not 'fix': %s" % pid, diagnose.decide(CAT[pid], {"count": n, "max_para": n, "hits": []}) in ("note", "none"),
          diagnose.decide(CAT[pid], {"count": n, "max_para": n, "hits": []}))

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
pool = [e for e in ex if e["kind"] != "judgment" and "excluded" not in e]
txt = [e.get("test_text", e["text"]) for e in pool]
got = sum(1 for t in txt if any(p["_re"].search(t) for p in CAT.values()) or any(r.search(t) for r in lexc))
check("source examples all caught (%d/%d; slot templates filled)" % (got, len(pool)), got == len(pool))
check("source examples: slot templates have a filled test_text",
      all("test_text" in e for e in pool if re.search(r"\[[a-zA-Z ]+\]|\bX\b.*\bY\b", e["text"])
          and e["src_id"] not in ("ai-placeholder", "placeholder-residue")))
# weak 등급: 3번 이상 되풀이될 때만 보이고 작업량(route)은 바꾸지 않음
weak = [e for e in lex if e["tier"] == "weak" and not e.get("tpl") and " " not in e["word"] and e["word"].isalpha()
        and not e.get("skip_genres")]
w0 = weak[0]["word"]
plain = "We met at noon. The room was cold. We talked about the budget for an hour and then left.\n"
rc, out_a = quiet(diagnose.main, [tmpfile(plain, "w0.md"), "--json", os.path.join(TMP, "w0.json")])
rc, out_b = quiet(diagnose.main, [tmpfile(plain + ("It was %s. " % w0) * 4 + "\n", "w1.md"), "--json", os.path.join(TMP, "w1.json")])
ra = json.load(open(os.path.join(TMP, "w0.json"), encoding="utf-8"))["route"]
rb = json.load(open(os.path.join(TMP, "w1.json"), encoding="utf-8"))["route"]
check("weak word repeated 4 times is shown as a hint", w0 in out_b and "weak" in out_b.lower(), out_b[-400:])
check("weak words never change the route", ra == rb, "%s vs %s" % (ra, rb))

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
# 기능어 3-gram 다양성 (CB, 150 단어 이상에서만)
check("grammar variety: none under 150 words", M3["fnword_tri_entropy"] is None)
check("grammar variety: uniform sample measured and not flagged",
      M["fnword_tri_entropy"] is not None and M["fnword_tri_entropy"] >= 0.82
      and "fnword_tri_entropy" not in {f["metric"] for f in fl}, str(M["fnword_tri_entropy"]))
M5 = measure.measure_blocks(read_blocks(tmpfile("\n\n".join(" ".join([("the " * 16).strip().capitalize() + "."] * 5)
                                                           for _ in range(2)) + "\n")))
check("grammar variety: one repeated trigram is flagged",
      "fnword_tri_entropy" in {f["metric"] for f in measure.judge(M5, "essay")[0]}, str(M5["fnword_tri_entropy"]))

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

# ---------------------------------------------------------------- 12. 2026-12-06 갱신 (GPTZero 이유 네 가지 + 2026 자료)
POS26 = [
    ("H04", "These results do not establish that sleep causes better grades."),
    ("H04", "The ratio should be read as a rough guide rather than a rule."),
    ("H04", "This should not be confused with recall."),
    ("H04", "We do not claim the effect is causal."),
    ("H04", "A high score is not evidence that the model understands."),
    ("H05", "Noise was a possible source of error."),
    ("H05", "We cannot rule out a seasonal effect."),
    ("H05", "A field test would also need to include rain."),
    ("H05", "Because we sampled only one school, the picture is partial."),
    ("H05", "The findings may not generalize to adults."),
    ("S47", "The accuracy of 92% indicates that most labels were right."),
    ("S47", "Trial 12 illustrates the problem."),
    ("S47", "Error fell by 14%. This means fewer retakes."),
    ("S47", "Speed rose 20%, which suggests the cache worked."),
    ("S48", "Future work could test older readers."),
    ("S48", "A larger sample would help."),
    ("S48", "This could be addressed by adding a second camera."),
    ("S48", "To address this, we added a filter."),
    ("S48", "We mitigated this by averaging three runs."),
    ("S49", "It is not only fast but also cheap."),
    ("S49", "The goal was not profit, but trust."),
    ("I16", "It scales without requiring new hardware."),
    ("I07", "The difference matters because cost drives choice."),
    ("I07", "This distinction matters."),
    ("S01", "It is more than a tool, it is a habit."),
    ("S06", "The project is not just about code."),
    ("S06", "It does not replace the teacher. Instead, it frees time."),
    ("R04", "Taken together, the data agree."),
    ("I06", "It is worth stating plainly that the plan failed."),
    ("I06", "Honest caveat: the sample is small."),
]
for pid, t in POS26:
    check("2026 catches %s: %s" % (pid, t[:40]), hits(pid, t), t)
NEG26 = [
    ("H04", "The data establish a clear trend."),
    ("H04", "Treat the oven with care."),
    ("H05", "We need to leave by noon."),
    ("H05", "The source of the river is in the hills."),
    ("S47", "We tested 40 students in May."),
    ("S47", "Figure 3 shows the setup."),
    ("S48", "Future plans include a trip."),
    ("S48", "We addressed the letter to the principal."),
    ("I16", "He left without saying goodbye."),
    ("I07", "It matters to me."),
    ("I06", "To be honest, I was late."),
]
for pid, t in NEG26:
    check("2026 no false hit %s: %s" % (pid, t[:40]), not hits(pid, t), t)
# 사람 글에 흔한 상관 대조(not only X but, not X, but)는 S01/S04 에서 빠져 S49(keep)로 감
for t in ("It is not only fast but also cheap.", "The goal was not profit, but trust.", "It is not just big but loud."):
    check("correlative no longer S01/S04 fix: %s" % t[:30], not hits("S01", t) and not hits("S04", t), t)
check("S49 one hit is only a note", diagnose.decide(CAT["S49"], {"count": 1, "max_para": 1, "hits": []}) in ("note", "none"))
check("S49 is keep 4/3", CAT["S49"]["action"] == "keep" and (CAT["S49"]["min_doc"], CAT["S49"]["min_para"]) == (4, 3))
check("S01 still fixes the reveal", hits("S01", "This isn't a tooling problem. It's a trust problem."))
check("R04 retuned to 4/3", (CAT["R04"]["min_doc"], CAT["R04"]["min_para"]) == (4, 3))
for pid in ("H04", "H05", "S47", "S48", "I16"):
    check("2026 %s is density, not fix" % pid, CAT[pid]["action"] == "density" and CAT[pid]["min_doc"] >= 2)
    check("2026 %s one hit is only a note" % pid,
          diagnose.decide(CAT[pid], {"count": 1, "max_para": 1, "hits": []}) in ("note", "none"))

# 1층 새 지표: 조건 붙은 문장 비율, 거친 곳, 8~20 단어 문장 몰림
hedged = " ".join("Result %d may not hold outside the lab because we tested only one batch of samples." % i
                  for i in range(12)) + "\n"
Mq = measure.measure_blocks(read_blocks(tmpfile(hedged, "q26.md")))
check("qualified_sent_pct counted", Mq["qualified_sent_pct"] > 90, str(Mq["qualified_sent_pct"]))
check("qualified_sent_pct hint in report", "qualified_sent_pct" in {f["metric"] for f in measure.judge(Mq, "report")[0]})
check("band_8_20_pct hint on same-length sentences", "band_8_20_pct" in {f["metric"] for f in measure.judge(Mq, "report")[0]})
smooth = " ".join("The team reviewed the plan carefully and agreed on the next clear step for the project."
                  for _ in range(16)) + "\n"
Ms = measure.measure_blocks(read_blocks(tmpfile(smooth, "s26.md")))
check("rough_edges hint on smooth essay", "rough_edges_1000" in {f["metric"] for f in measure.judge(Ms, "essay")[0]},
      str(Ms["rough_edges_1000"]))
check("rough_edges not judged in papers", "rough_edges_1000" not in {f["metric"] for f in measure.judge(Ms, "paper")[0]})
rough = ("I didn't plan it. Honestly? We got lucky (the bus was late). It's odd; I still think about it. "
         "My favourite part was the rain. Wow! ") * 6 + "\n"
Mr = measure.measure_blocks(read_blocks(tmpfile(rough, "r26.md")))
check("rough text has many rough edges", Mr["rough_edges_1000"] >= 10, str(Mr["rough_edges_1000"]))

# 낱말 목록: 2026 항목은 근거가 있고, weak 에서 올린 8개는 conditional
new26 = [e for e in lex if e.get("added") == "2026-12-06"]
check("lexicon: 30 entries added on 2026-12-06", len(new26) == 30, str(len(new26)))
check("lexicon: every 2026 entry has evidence", all(e.get("evidence") for e in new26))
up = {e["id"]: e for e in lex if e.get("updated") == "2026-12-06"}
check("lexicon: 8 entries raised to conditional with evidence",
      len(up) == 8 and all(e["tier"] == "conditional" and e.get("evidence") for e in up.values()), str(sorted(up)))
blocks = read_blocks(tmpfile("The method is deliberate. Looking at what comes next, it adds another layer.\n", "lx26.md"))
lh26 = diagnose.lexical_hits(blocks, LEX, "essay")
check("lexicon: 2026 words found (deliberate, what comes next)",
      any(k.startswith("L-deliberate") for k in lh26) and any(k.startswith("L-what-comes-next") for k in lh26), str(sorted(lh26)))

# 읽어야 아는 규칙: JR136~JR145
jr26 = [r for r in JR if r.get("category") == "update-2026"]
check("judgment-rules: JR136-JR145 present", [r["id"] for r in jr26] == ["JR%d" % i for i in range(136, 146)],
      str([r["id"] for r in jr26]))
check("judgment-rules.md has the 2026 section", "## 2026 갱신 (2026-12-06)" in md)
rc, out = quiet(diagnose.main, [os.path.join(HERE, "ai_sample.md")])
check("diagnose 'Next:' gives the real rule count", ("%d rules" % len(JR)) in out, out[-300:])

# ---------------------------------------------------------------- 13. 길이 보정 (2026-12-06)
check("length_scale: 1.0 up to 800 words", diagnose.length_scale(0) == 1.0 and diagnose.length_scale(800) == 1.0)
check("length_scale: words / 800 above that", abs(diagnose.length_scale(2400) - 3.0) < 1e-9)
check("decide: short text keeps min_doc (S44)",
      diagnose.decide(CAT["S44"], {"count": CAT["S44"]["min_doc"], "max_para": 1, "hits": []}) == "crowded")
check("decide: long text scales min_doc (S44 at 2,400 words needs 3x)",
      diagnose.decide(CAT["S44"], {"count": CAT["S44"]["min_doc"], "max_para": 1, "hits": []}, 3.0) == "note")
check("decide: per-paragraph threshold never scales",
      diagnose.decide(CAT["S44"], {"count": CAT["S44"]["min_para"], "max_para": CAT["S44"]["min_para"], "hits": []}, 5.0)
      == "crowded")
check("decide: 2026 patterns skip length scaling (H05 4 hits at 1,000 words)",
      CAT["H05"].get("len_scale") is False and
      diagnose.decide(CAT["H05"], {"count": 4, "max_para": 1, "hits": []}, 1.25) == "crowded")
check("decide: S49 (from old S01 branches) does scale", CAT["S49"].get("len_scale", True) is True)
check("decide: fix patterns are not scaled", diagnose.decide(CAT["S01"], {"count": 1, "max_para": 1, "hits": []}, 6.0) == "fix")
check("route: unchanged for short texts", diagnose.route(2, 2, 0, 0).startswith("medium")
      and diagnose.route(10, 3, 0, 0).startswith("heavy"))
check("route: 4 kinds in a 2,400-word text is light", diagnose.route(2, 2, 0, 0, 3.0).startswith("light"),
      diagnose.route(2, 2, 0, 0, 3.0))
check("route: 13 kinds in a 4,000-word text is medium, not heavy", diagnose.route(10, 3, 0, 0, 5.0).startswith("medium"))
check("route: layer-1 flags are not scaled", diagnose.route(1, 0, 2, 0, 5.0).startswith("medium"))
# 끝에서 끝까지: 긴 보통 글은 보정 배수를 적고, 짧은 AI 표본의 작업량은 그대로
para = ("We met the bus driver at the depot at seven. He showed us the route map and the timetable for the 14 line, "
        "then drove us past the school, the clinic and the market. Mrs. Park counted the riders at each stop. ")
long_plain = "\n\n".join(para * 3 for _ in range(30)) + "\n"
rc, out = quiet(diagnose.main, [tmpfile(long_plain, "long.md"), "--json", os.path.join(TMP, "long.json")])
dl = json.load(open(os.path.join(TMP, "long.json"), encoding="utf-8"))
check("long text: length_scale in json and a note in the report",
      dl["length_scale"] > 3 and "Long text (" in out, "%s %s" % (dl.get("length_scale"), out[:200]))
rc, out = quiet(diagnose.main, [os.path.join(HERE, "ai_sample.md"), "--json", os.path.join(TMP, "s.json")])
ds = json.load(open(os.path.join(TMP, "s.json"), encoding="utf-8"))
check("short AI sample: no scaling, still medium", ds["length_scale"] == 1.0 and ds["route"].startswith("medium")
      and "Long text (" not in out, ds["route"])

# ---------------------------------------------------------------- 결과
fails = [r for r in RESULTS if not r[1]]
for name, ok, detail in RESULTS:
    if not ok:
        print("FAIL  %s   %s" % (name, detail[:200]))
print("%d tests, %d passed, %d failed" % (len(RESULTS), len(RESULTS) - len(fails), len(fails)))
sys.exit(1 if fails else 0)
