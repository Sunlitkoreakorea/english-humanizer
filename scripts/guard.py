#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""검문: 고친 글이 원문의 사실과 세기를 지켰는지 본다.

  python guard.py <before> <after> [--genre essay] [--max-change 50] [--max-words N]

실패(FAIL)가 하나라도 있으면 종료 코드 1. 확인(CHECK)은 사람이 읽고 판단할 것.
avoid-ai-writing 의 preservation-verifier 와 korean-humanizer 의 guard.py 를 합친 것이다.
"""
import argparse
import difflib
import re
import sys
from collections import Counter

from en_text import (CERTAINTY, HEDGES, NEGATION, NUMBER, OBLIGATION, quoted_spans, read_blocks, split_sentences, words)
from measure import measure_blocks

URL = re.compile(r"https?://\S+|www\.\S+")
CODE = re.compile(r"`[^`\n]+`")
DASH = re.compile(r"—|―|\s–\s|\s--\s")   # 글쓴이 규칙 (2026-12-03): 긴 줄표는 하나도 남기지 않는다
CITE = re.compile(r"\[\d+(?:[,–-]\s?\d+)*\]|\([A-Z][A-Za-z'’-]+(?: et al\.)?(?:,| and [A-Z][A-Za-z'’-]+,)? \d{4}[a-z]?\)|10\.\d{4,9}/\S+")


def proper_nouns(text):
    """문장 첫 낱말이 아닌 대문자 낱말 (고유명사 후보)."""
    out = Counter()
    for s in split_sentences(text):
        toks = re.findall(r"[A-Za-z][A-Za-z'’-]*", s)
        for t in toks[1:]:
            if t[0].isupper() and t not in ("I", "I'm", "I've", "I'd", "I'll"):
                out[t] += 1
    return out


def text_of(blocks):
    return "\n".join(b["text"] for b in blocks if b["kind"] in ("prose", "bullet", "heading", "quote", "table"))


def count_patterns(blocks):
    try:
        import diagnose
        cat = diagnose.load_catalog()
        return {pid: c["count"] for pid, c in diagnose.count_patterns(blocks, cat, "essay").items()}, \
            {p["id"]: p["name"] for p in cat}
    except Exception as e:  # 목록이 없어도 검문은 돌아야 한다
        return None, str(e)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--genre", default="essay")
    ap.add_argument("--max-change", type=float, default=50.0, help="이 비율(%%)을 넘게 낱말이 바뀌면 실패. 동의를 받았으면 80")
    ap.add_argument("--max-words", type=int)
    ap.add_argument("--min-words", type=int)
    ap.add_argument("--keep-dashes", action="store_true", help="글쓴이가 keep=em dashes 라고 했을 때만. 남은 긴 줄표를 실패로 보지 않는다")
    a = ap.parse_args(argv)

    B, A = read_blocks(a.before), read_blocks(a.after)
    tb, ta = text_of(B), text_of(A)
    fails, checks, info = [], [], []

    # 1. 숫자
    # a number followed by a comma ("$75,000, and") is the same number as one followed by a period
    nb = Counter(n.rstrip(",") for n in NUMBER.findall(tb))
    na = Counter(n.rstrip(",") for n in NUMBER.findall(ta))
    lost, added = nb - na, na - nb
    if lost:
        fails.append("numbers missing: " + ", ".join(sorted(lost)))
    if added:
        fails.append("numbers added (not in the original): " + ", ".join(sorted(added)))

    # 2. 인용, 링크, 코드, 인용 표시
    for name, items in (("quote", [tb[s:e] for s, e in quoted_spans(tb)]), ("URL", URL.findall(tb)),
                        ("code", CODE.findall(tb)), ("citation", CITE.findall(tb))):
        miss = [x for x in items if x not in ta]
        if miss:
            fails.append("%s changed or missing: %s" % (name, "; ".join(m[:60] for m in miss[:5])))

    # 3. 고유명사
    pb, pa = proper_nouns(tb), proper_nouns(ta)
    gone = [w for w in pb if w not in pa and w not in ta]
    if gone:
        checks.append("capitalized names no longer present: " + ", ".join(sorted(gone)[:12]) + ". Confirm each was not a fact")

    # 4. 주장의 세기
    hb, ha = len(HEDGES.findall(tb)), len(HEDGES.findall(ta))
    ob, oa = len(OBLIGATION.findall(tb)), len(OBLIGATION.findall(ta))
    gb, ga = len(NEGATION.findall(tb)), len(NEGATION.findall(ta))
    cb, ca = len(CERTAINTY.findall(tb)), len(CERTAINTY.findall(ta))
    if hb >= 2 and ha < hb * 0.5:
        fails.append("hedges dropped by more than half (%d -> %d): claims got stronger" % (hb, ha))
    elif ha < hb:
        checks.append("hedges %d -> %d: check no claim became more certain" % (hb, ha))
    if ob >= 2 and oa < ob * 0.5:
        fails.append("obligation words (must, should) dropped by more than half (%d -> %d)" % (ob, oa))
    if gb != ga:
        checks.append("negations %d -> %d: make sure no sentence flipped its meaning" % (gb, ga))
    if ca > cb + 1:
        checks.append("certainty words (always, clearly, proves) %d -> %d" % (cb, ca))

    # 5. 바뀐 정도
    wb, wa = [w.lower() for w in words(tb)], [w.lower() for w in words(ta)]
    sm = difflib.SequenceMatcher(None, wb, wa, autojunk=False)
    kept = sum(bl.size for bl in sm.get_matching_blocks())
    change = 100.0 * (1 - kept / max(1, len(wb)))
    if change > a.max_change:
        fails.append("%.0f%% of words changed (limit %.0f%%). Stop and ask before rewriting this much" % (change, a.max_change))
    elif change > 30:
        checks.append("%.0f%% of words changed (over 30%%). Check that only flagged passages were touched" % change)

    # 6. 분량
    if a.max_words and len(wa) > a.max_words:
        fails.append("over the word limit: %d > %d" % (len(wa), a.max_words))
    if a.min_words and len(wa) < a.min_words:
        fails.append("under the word minimum: %d < %d" % (len(wa), a.min_words))

    # 7. 고치다가 늘어난 패턴
    cnt_b, names = count_patterns(B)
    if cnt_b is not None:
        cnt_a, _ = count_patterns(A)
        grew = ["%s %s: %d -> %d" % (pid, names.get(pid, ""), cnt_b.get(pid, 0), n)
                for pid, n in sorted(cnt_a.items()) if n > cnt_b.get(pid, 0)]
        if grew:
            checks.append("patterns that increased while editing: " + "; ".join(grew[:8]))
    else:
        info.append("pattern comparison skipped: %s" % names)

    # 8. 긴 줄표 (글쓴이 규칙 2026-12-03: 하나도 남기지 않는다). 인용과 코드 안의 것은 세지 않는다
    def dashes_outside(t):
        keep = quoted_spans(t) + [(m.start(), m.end()) for m in CODE.finditer(t)]
        return [m.start() for m in DASH.finditer(t) if not any(s0 <= m.start() < e0 for s0, e0 in keep)]
    db, da = len(dashes_outside(tb)), len(dashes_outside(ta))
    if da and not a.keep_dashes:
        fails.append("em dashes left in the edited text: %d. Rewrite those sentences without a dash" % da)
    colb, cola = tb.count(":"), ta.count(":")
    if db and cola - colb >= 2 and cola - colb >= 0.5 * (db - da):
        checks.append("colons %d -> %d while dashes were removed: a colon in every old dash spot is its own tell" % (colb, cola))

    # 9. 다듬는 쪽으로 흘렀는가 (van Nuenen 2026: LLM 이 고치면 1인칭, 인과 설명, 기능어가 줄고 명사화가 는다)
    Mb, Ma = measure_blocks(B), measure_blocks(A)
    drift = []
    for key, d, name, floor in (("nominal_100", 1, "nominalizations", 0.4), ("first_person_100", -1, "first person", 0.3),
                                ("causal_100", -1, "causal links", 0.2), ("contraction_100", -1, "contractions", 0.3)):
        xb, xa = Mb.get(key, 0.0), Ma.get(key, 0.0)
        moved = (xa - xb) * d
        if moved > floor and moved > 0.2 * max(abs(xb), 1e-9):
            drift.append("%s %.2f -> %.2f" % (name, xb, xa))
    if len(drift) >= 2:
        checks.append("drifted toward polished AI style: " + "; ".join(drift) + ". Restore the writer's first person, reasons and contractions")
    # 극적인 토막 문장("The results? Remarkable.")을 빼면 들쭉날쭉함이 정당하게 줄어든다. 그래서 0.40 아래로 떨어질 때만 알린다.
    if Mb["n_sentences"] >= 8 and Ma["sent_len_cv"] < Mb["sent_len_cv"] - 0.03 and Ma["sent_len_cv"] < 0.40:
        checks.append("sentence lengths became more even: spread %.2f -> %.2f. Mix short and long sentences again"
                      % (Mb["sent_len_cv"], Ma["sent_len_cv"]))
    if Mb["contraction_100"] >= 0.5 and Ma["contraction_100"] == 0:
        checks.append("all contractions removed: the register became more formal than the original")
    if Mb["contraction_100"] == 0 and Ma["contraction_100"] >= 0.5 and a.genre in ("report", "paper", "docs"):
        checks.append("contractions added to a formal document")

    print("Guard: %s  ->  %s" % (a.before, a.after))
    status = "FAIL" if fails else ("CHECK" if checks else "PASS")
    print("Result: %s   (fail %d, check %d)" % (status, len(fails), len(checks)))
    for f in fails:
        print("  [FAIL]  " + f)
    for c in checks:
        print("  [CHECK] " + c)
    print("\n[numbers]")
    print("  hedges %d -> %d, obligation %d -> %d, negation %d -> %d" % (hb, ha, ob, oa, gb, ga))
    print("  words changed %.1f%%, length %d -> %d words" % (change, len(wb), len(wa)))
    print("  sentence spread %.2f -> %.2f" % (Mb["sent_len_cv"], Ma["sent_len_cv"]))
    print("  em dashes %d -> %d" % (db, da))
    for i in info:
        print("  " + i)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
