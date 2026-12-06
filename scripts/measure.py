#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1층: 문서 전체의 버릇을 숫자로 잰다.

  python measure.py <file> [--genre essay] [--json out.json]

영어 사람 글 자료로 맞춘 기준은 없다 (2026-12-03, 사용자가 '합치기만'을 골랐다).
판정 문턱은 avoid-ai-writing 의 오탐 평가(사람 글 377편, 기계 글 517편, 2026-11-29)에서 사람 글에 거의 안 걸리고
기계 글을 가른 지표만 쓴다. 문턱마다 그 평가의 건수를 붙였다 (fp 사람/기계).
  strong        문장 길이 균일 (fp 8/137)
  machine-only  문단별 문장부호 밀도 균일 (0/24), 문단 사이 리듬 균일 (0/11), 낱말 다양성 낮음 (0/26), 짧은 명사구 글머리표 (0/9),
                기능어 3연쇄 엔트로피 낮음 (0/6, 2026-12-04 다시 합치기에서 추가)
  hint          문두 연결어 (같은 평가에서 판별력 없음 23/29), 셋씩 묶기, 고른 리듬(cv < 0.35)
긴 줄표는 글쓴이 규칙(2026-12-03)에 따라 하나라도 있으면 지운다. 그 판정은 2층 패턴 P01 이 하고, 여기서는 개수만 보여 준다.
(같은 평가에서는 사람 글에 더 많았지만(38/8) 글쓴이 규칙이 우선한다.)
"""
import argparse
import json
import math
import re
import sys
from collections import Counter

from en_text import (CAUSAL, CONTRACTION, FIRST_PERSON, HEDGES, NOMINAL, OBLIGATION, read_blocks, split_sentences,
                     strip_md, words)
from catalog_2026 import NEW as _NEW26

GENRES = ("essay", "blog", "email", "cover-letter", "report", "paper", "docs", "social", "speech")
FORMAL = ("report", "paper", "docs")
# 2026-12-06: 문장마다 조건이 붙었는지 (H04, H05 정규식 + 얼버무림 + 'only', 'not necessarily')
_DEF = "|".join("(?:%s)" % p["regex"] for p in _NEW26 if p["id"] in ("H04", "H05"))
QUALIFIED = re.compile(_DEF + "|" + HEDGES.pattern + r"|\bnot\s+necessarily\b|\bonly\b", re.I | re.M)
# 사람 글의 거친 곳: 축약, 괄호, 물음표, 느낌표, 쌍반점, 3낱말 이하 문장, 말하듯 쓰는 낱말 (Graphite 2026 사람 쪽 표현)
PERSONABLE = re.compile(r"\b(?:pretty|sort\s+of|kind\s+of|I\s+think|I\s+guess|I\s+mean|my\s+favou?rite|love\s+to|"
                        r"you\s+can['’]t|we\s+all\s+know|honestly|frankly|anyway|okay|yeah|hmm)\b", re.I)

STARTERS = re.compile(r"^(Moreover|Furthermore|Additionally|In addition|However|Ultimately|Importantly|Notably|"
                      r"Crucially|Consequently|Indeed|Overall|In conclusion|In summary|Therefore|Thus|Nevertheless|"
                      r"Conversely|Interestingly|Essentially|Fundamentally|That said|At the same time|In essence)\b,?")
TRIAD = re.compile(r"\b(\w+(?:\s\w+){0,2}), (\w+(?:\s\w+){0,2}),? and (\w+(?:\s\w+){0,2})\b")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")

METRIC_INFO = [
    ("sent_len_mean", "sentence length, mean (words)", 1),
    ("sent_len_cv", "sentence length spread (sd/mean)", 2),
    ("short_sentence_pct", "sentences of 5 words or fewer (%)", 1),
    ("para_len_cv", "paragraph length spread", 2),
    ("em_dash_1000", "em dashes per 1,000 words", 1),
    ("semicolon_1000", "semicolons per 1,000 words", 1),
    ("colon_1000", "colons in prose per 1,000 words", 1),
    ("starter_pct", "sentences opening with a transition (Moreover, However) (%)", 1),
    ("triad_1000", "'X, Y, and Z' lists per 1,000 words", 1),
    ("contraction_100", "contractions per 100 words", 2),
    ("first_person_100", "first person (I, we) per 100 words", 2),
    ("causal_100", "causal links (because, so, since) per 100 words", 2),
    ("nominal_100", "nominalizations (-tion, -ment, -ness, -ity) per 100 words", 2),
    ("hedge_100", "hedges per 100 words", 2),
    ("oblig_100", "obligation words per 100 words", 2),
    ("mattr", "word variety (MATTR, window 50)", 3),
    ("bold_count", "bold spans", 0),
    ("heading_per_1000", "headings per 1,000 words", 1),
    ("bullet_line_pct", "bullet lines among all blocks (%)", 1),
    ("emoji_count", "emoji", 0),
    ("mattr200", "word variety (MATTR, window 200; needs 200+ words)", 3),
    ("punct_para_cv", "spread of punctuation density across paragraphs", 2),
    ("burst_cv_sd", "spread of rhythm across paragraphs (sd of per-paragraph spread)", 3),
    ("np_bullet_run", "longest run of bare noun-phrase bullets", 0),
    ("fnword_tri_entropy", "grammar variety (function-word trigrams; needs 150+ words)", 3),
    ("qualified_sent_pct", "sentences carrying a qualifier or scope condition (%)", 1),
    ("rough_edges_1000", "rough edges per 1,000 words (contractions, brackets, ?, !, ;, short fragments, chatty words)", 1),
    ("band_8_20_pct", "sentences of 8-20 words (%)", 1),
]

# avoid-ai-writing detector 의 기능어 70개 (fnword-trigram-entropy). 나머지 낱말은 '_' 하나로 접는다.
FNWORDS = set("""the a an and or but of to in on at by for with from as is was are were be been being have has had
do does did will would should could may might must can this that these those it its they them their there here
we our us i you your he she his her him not no so if then than when where which who what how why because""".split())

FUNC_VERB = re.compile(r"\b(is|are|was|were|be|been|being|am|has|have|had|do|does|did|can|could|will|would|shall|should|"
                       r"may|might|must)\b|n['’]t\b", re.I)
PUNCT = re.compile(r"[,;:—()]")


def mattr(tokens, w=50):
    if len(tokens) < 2:
        return 0.0
    if len(tokens) <= w:
        return len(set(tokens)) / len(tokens)
    vals = [len(set(tokens[i:i + w])) / w for i in range(len(tokens) - w + 1)]
    return sum(vals) / len(vals)


def cv(xs):
    if len(xs) < 2:
        return 0.0
    m = sum(xs) / len(xs)
    if m == 0:
        return 0.0
    return math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs)) / m


def fnword_entropy(W):
    """기능어 3연쇄의 정규화 섀넌 엔트로피 (avoid-ai-writing 정의를 옮김). 150단어 미만이거나 3연쇄가 50개 미만이면 None."""
    if len(W) < 150:
        return None, 0
    mapped = [t if t in FNWORDS else "_" for t in (w.lower() for w in W)]
    seq = [x for i, x in enumerate(mapped) if x != "_" or (i > 0 and mapped[i - 1] != "_")]
    total = len(seq) - 2
    if total < 50:
        return None, 0
    tri = Counter(tuple(seq[i:i + 3]) for i in range(total))
    h = -sum((c / total) * math.log2(c / total) for c in tri.values())
    return (h / math.log2(len(tri)) if len(tri) > 1 else 1.0), len(tri)


def measure_blocks(blocks):
    prose = [b for b in blocks if b["kind"] in ("prose", "bullet")]
    paras = [b for b in blocks if b["kind"] == "prose"]
    text = "\n".join(strip_md(b["text"]) for b in prose)
    sents = []
    for b in prose:
        sents += split_sentences(strip_md(b["text"]))
    sl = [len(words(s)) for s in sents if len(words(s)) >= 1]
    W = words(text)
    n = max(1, len(W))
    M = {"n_words": len(W), "n_sentences": len(sl), "n_paragraphs": len(paras), "n_blocks": len(blocks)}
    M["sent_len_mean"] = sum(sl) / len(sl) if sl else 0.0
    M["sent_len_cv"] = cv(sl)
    M["short_sentence_pct"] = 100.0 * sum(1 for x in sl if x <= 5) / max(1, len(sl))
    M["para_len_cv"] = cv([len(split_sentences(b["text"])) for b in paras])
    raw_all = "\n".join(b["text"] for b in prose)
    M["em_dash_1000"] = 1000.0 * (raw_all.count("—") + len(re.findall(r"\s--\s", raw_all))) / n
    M["semicolon_1000"] = 1000.0 * raw_all.count(";") / n
    M["colon_1000"] = 1000.0 * len(re.findall(r"[A-Za-z]:\s", text)) / n
    M["starter_pct"] = 100.0 * sum(1 for s in sents if STARTERS.match(s)) / max(1, len(sents))
    M["triad_1000"] = 1000.0 * len(TRIAD.findall(text)) / n
    M["contraction_100"] = 100.0 * len(CONTRACTION.findall(text)) / n
    M["first_person_100"] = 100.0 * len(FIRST_PERSON.findall(text)) / n
    M["causal_100"] = 100.0 * len(CAUSAL.findall(text)) / n
    M["nominal_100"] = 100.0 * len(NOMINAL.findall(text)) / n
    M["hedge_100"] = 100.0 * len(HEDGES.findall(text)) / n
    M["oblig_100"] = 100.0 * len(OBLIGATION.findall(text)) / n
    M["mattr"] = mattr([w.lower() for w in W])
    allraw = "\n".join(b.get("raw", b["text"]) for b in blocks)
    M["bold_count"] = len(re.findall(r"\*\*[^*\n]+\*\*|__[^_\n]+__", allraw))
    M["heading_per_1000"] = 1000.0 * sum(1 for b in blocks if b["kind"] == "heading") / n
    M["bullet_line_pct"] = 100.0 * sum(1 for b in blocks if b["kind"] == "bullet") / max(1, len(blocks))
    M["emoji_count"] = len(EMOJI.findall(allraw))
    M["mattr200"] = mattr([w.lower() for w in W], 200) if len(W) >= 200 else None
    # 문단 단위 지표 (avoid-ai-writing detector 의 정의를 옮김)
    pw = [(b, words(strip_md(b["text"]))) for b in paras]
    dens = [len(PUNCT.findall(b["text"])) / len(w) for b, w in pw if len(w) >= 5]
    M["punct_para_cv"] = cv(dens) if len(dens) >= 4 else None
    M["punct_para_mean"] = sum(dens) / len(dens) if dens else 0.0
    pcv = []
    for b in paras:
        ls = [len(words(x)) for x in split_sentences(strip_md(b["text"]))]
        if len(ls) >= 3:
            pcv.append(cv(ls))
    if len(pcv) >= 4:
        m = sum(pcv) / len(pcv)
        M["burst_cv_mean"] = m
        M["burst_cv_sd"] = math.sqrt(sum((x - m) ** 2 for x in pcv) / len(pcv))
    else:
        M["burst_cv_mean"] = M["burst_cv_sd"] = None
    pl = [len(split_sentences(b["text"])) for b in paras]
    if len(pl) >= 4:
        m = sum(pl) / len(pl)
        M["para_uniform"] = m >= 3 and all(abs(x - m) <= 1 for x in pl)
    else:
        M["para_uniform"] = None
    # 짧은 명사구 글머리표가 5개 넘게 이어지는 곳 (번호 목록 제외)
    run, best = [], 0
    for b in blocks + [{"kind": "end", "text": ""}]:
        if b["kind"] == "bullet" and not re.match(r"^\s*\d+[.)]", b.get("raw", "")):
            run.append(b["text"])
            continue
        if len(run) >= 5:
            short = sum(1 for t in run if len(words(strip_md(t))) <= 6 and not FUNC_VERB.search(t))
            if short >= 0.75 * len(run):
                best = max(best, len(run))
        run = []
    M["np_bullet_run"] = best
    M["fnword_tri_entropy"], M["fnword_tri_distinct"] = fnword_entropy(W)
    M["top_starters"] = Counter(STARTERS.match(s).group(1) for s in sents if STARTERS.match(s)).most_common(5)
    # 2026-12-06: 조건이 붙은 문장 비율, 거친 곳, 8~20낱말 문장 비율
    M["qualified_sent_pct"] = 100.0 * sum(1 for s in sents if QUALIFIED.search(s)) / max(1, len(sents))
    rough = (len(CONTRACTION.findall(text)) + text.count("(") + text.count("?") + text.count("!") + text.count(";") +
             sum(1 for x in sl if x <= 3) + len(PERSONABLE.findall(text)))
    M["rough_edges_1000"] = 1000.0 * rough / n
    M["band_8_20_pct"] = 100.0 * sum(1 for x in sl if 8 <= x <= 20) / max(1, len(sl))
    return M


def judge(M, genre="essay"):
    """문턱을 넘은 지표. strength: strong / machine-only / hint (hint 는 참고만, 작업량 판단에 넣지 않음)."""
    flags = []
    if M["n_sentences"] < 8:
        return flags, "Fewer than 8 sentences: metrics are not judged (too unstable in short text)."
    formal = genre in FORMAL

    def add(metric, value, side, strength, basis):
        flags.append({"metric": metric, "value": value, "side": side, "strength": strength, "basis": basis})

    if M["sent_len_cv"] < 0.25 and M["sent_len_mean"] > 10:
        add("sent_len_cv", M["sent_len_cv"], "low", "strong", "spread < 0.25 with mean > 10 words (fp 8/137)")
    elif M["sent_len_cv"] < 0.35 and genre not in FORMAL:
        add("sent_len_cv", M["sent_len_cv"], "low", "hint", "spread < 0.35; human essays vary more")
    if M.get("para_uniform") and genre not in ("social", "docs"):
        add("para_len_cv", M["para_len_cv"], "low", "strong", "every paragraph within 1 sentence of the mean (fp 8/137)")
    if M.get("punct_para_cv") is not None and M["punct_para_cv"] < 0.25 and M["punct_para_mean"] >= 0.04:
        add("punct_para_cv", M["punct_para_cv"], "low", "machine-only",
            "punctuation density the same in every paragraph (fp 0/24)")
    if M.get("burst_cv_sd") is not None and M["burst_cv_sd"] < 0.08 and M["burst_cv_mean"] < 0.45:
        add("burst_cv_sd", M["burst_cv_sd"], "low", "machine-only", "every paragraph has the same rhythm (fp 0/11)")
    if M.get("mattr200") is not None and M["mattr200"] < 0.40:
        add("mattr200", M["mattr200"], "low", "machine-only",
            "low word variety (fp 0/26; narrow technical topics and second-language writing are also low)")
    if M["np_bullet_run"] >= 5 and genre != "docs":
        add("np_bullet_run", M["np_bullet_run"], "high", "machine-only", "5+ bullets of bare noun phrases (fp 0/9)")
    if M.get("fnword_tri_entropy") is not None and (M["fnword_tri_entropy"] < 0.82 or M["fnword_tri_distinct"] == 1):
        add("fnword_tri_entropy", M["fnword_tri_entropy"], "low", "machine-only",
            "the same grammar skeleton repeats (function-word trigram entropy < 0.82; fp 0/6)")
    if M["starter_pct"] > (20.0 if formal else 15.0):
        add("starter_pct", M["starter_pct"], "high", "hint", "transition openers pile up (alone not a sign: fp 23/29)")
    if not formal and M["triad_1000"] > 6.0:
        add("triad_1000", M["triad_1000"], "high", "hint", "many 'X, Y, and Z' lists")
    if M["emoji_count"] > 0 and genre != "social":
        add("emoji_count", M["emoji_count"], "high", "hint", "emoji outside social posts")
    # 2026-12-06 (hint only; 사람 글 245편으로 문턱을 잡았지만 기계 글 표본이 작다. references/lessons.md)
    if M["qualified_sent_pct"] > (40.0 if formal else 30.0):
        add("qualified_sent_pct", M["qualified_sent_pct"], "high", "hint",
            "a condition on most claims (human p95: medical discussions 42%, essays 26%; GPT-5.4+ defensive writing, "
            "Liao 2026)")
    if not formal and M["n_words"] >= 200 and M["rough_edges_1000"] < 10.0:
        add("rough_edges_1000", M["rough_edges_1000"], "low", "hint",
            "no contraction, aside, question or fragment (human essays p5 32/1,000; Graphite 2026: humans use "
            "exclamation marks 100x and brackets far more). Never add errors; ask for the writer's own detail")
    if M["n_sentences"] >= 10 and M["band_8_20_pct"] >= 75.0:
        add("band_8_20_pct", M["band_8_20_pct"], "high", "hint",
            "three in four sentences fall in 8-20 words (human p95 59-75%; W: GPT-6 era text keeps to 8-20 words, "
            "weakly sourced)")
    return flags, ("No full human baseline for English. Thresholds come from the avoid-ai-writing false-positive study "
                   "(377 human / 517 machine docs); the 2026 hints from 245 human texts written before 2022 "
                   "(references/lessons.md). Em dashes are removed by the writer's rule (pattern P01).")


def print_report(M, flags, note):
    flagged = {f["metric"]: f for f in flags}
    print("Length: %d words, %d sentences, %d paragraphs" % (M["n_words"], M["n_sentences"], M["n_paragraphs"]))
    print(note)
    print("\n[metrics]")
    for key, desc, nd in METRIC_INFO:
        f = flagged.get(key)
        mark = ("   <-- %s, %s (%s)" % (f["side"], f["strength"], f["basis"])) if f else ""
        if key == "em_dash_1000" and M[key] > 0:
            mark = "   <-- writer's rule: remove every em dash (P01)"
        val = M.get(key)
        shown = "%8s" % "-" if val is None else "%8.*f" % (nd, val)
        print("  %-62s %s%s" % (desc, shown, mark))
    if M.get("para_uniform"):
        print("  paragraphs all within 1 sentence of the mean length" + ("   <-- strong" if "para_len_cv" in flagged else ""))
    if M["top_starters"]:
        print("[openers] " + ", ".join("%s %d" % kv for kv in M["top_starters"]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--genre", default="essay", choices=GENRES)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    M = measure_blocks(read_blocks(a.file))
    flags, note = judge(M, a.genre)
    print("File: " + a.file)
    print_report(M, flags, note)
    if a.json:
        json.dump({"metrics": M, "flags": flags}, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
