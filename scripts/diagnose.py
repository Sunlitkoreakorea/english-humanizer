#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""진단서: 영어 글의 AI 티를 네 층으로 본다.

  python diagnose.py <file> [--genre essay] [--json out.json] [--max-hits 6]

1층 측정   문장 길이와 문단 리듬의 균일함, 문장부호 분포, 낱말 다양성 같은 문서 전체 버릇 (measure.py)
2층 패턴   공개 도구 12개에서 합친 패턴 (references/patterns.json, 원본은 catalog.py)
2층 어휘   AI가 과하게 쓰는 낱말과 상투구 (references/lexicon.json)
3층 문체   사용자가 정한 영어 규칙. doc-review-cycle 의 style_check.py 높음 단계
4층 내용   숫자, 이름, 장면 없이 추상어만 있는 문단. 고치지 않고 묻는다
"""
import argparse
import importlib.util
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from en_text import in_spans, quoted_spans, read_blocks, split_sentences, strip_md  # noqa: E402
from measure import FORMAL, GENRES, judge, measure_blocks, print_report  # noqa: E402

CATALOG = os.path.join(HERE, "..", "references", "patterns.json")
LEXICON = os.path.join(HERE, "..", "references", "lexicon.json")
# 3층 규칙: 같은 컴퓨터에 doc-review-cycle 스킬이 있으면 그 최신 규칙을, 없으면 함께 넣은 사본(scripts/style_check.py)을 쓴다
_SIBLING = os.path.join(HERE, "..", "..", "doc-review-cycle", "scripts", "style_check.py")
STYLE_CHECK = _SIBLING if os.path.exists(_SIBLING) else os.path.join(HERE, "style_check.py")
SEV_ORDER = {"S1": 0, "S2": 1, "S3": 2}
# 길이 보정 (2026-12-06). 문서 전체 개수 문턱(min_doc)과 작업량 문턱이 개수라서 긴 사람 글이 medium, heavy 로 나왔다
# (2022년 이전 사람 에세이 10편 중 1,500단어 넘는 7편이 medium 4, heavy 3). 800단어까지는 그대로 두고, 그보다 길면
# 한 패턴의 개수 문턱은 길이에 비례해(k), 걸린 패턴 종류 수와 감시 낱말 종류 수 문턱은 k**0.75 로 늘린다. 종류 수는
# 길이에 비례해 늘지 않기 때문이다 (같은 패턴이 되풀이될 뿐). 문단 하나 안의 문턱(min_para)은 그대로 둔다.
# 사람 글 245편과 AI 글 12편(긴 글 7편 포함)으로 정했다. references/lessons.md
LEN_BASE = 800
TYPE_EXP = 0.75


def length_scale(n_words):
    """800단어까지 1.0, 그보다 길면 단어 수 / 800."""
    return max(1.0, (n_words or 0) / float(LEN_BASE))

ABSTRACT = re.compile(r"\b(journey|growth|passion|resilience|commitment|dedication|impact|potential|values?|meaningful|"
                      r"transformative|insights?|lessons?|learned|perspective|mindset|purpose|excellence|innovation|"
                      r"collaboration|leadership|empower\w*|holistic|landscape|realm|tapestry)\b", re.I)
ANCHOR = re.compile(r"\d|\"|“|\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)+\b|\b(19|20)\d\d\b")


def load_catalog(path=CATALOG):
    if not os.path.exists(path):
        return []
    cat = json.load(open(path, encoding="utf-8"))
    for p in cat:
        p["_re"] = re.compile(p["regex"], re.I | re.M) if p.get("regex") else None
    return [p for p in cat if p["_re"] is not None]


def load_lexicon(path=LEXICON):
    if not os.path.exists(path):
        return []
    entries = json.load(open(path, encoding="utf-8"))["entries"]
    for e in entries:
        e["_re"] = re.compile(e["regex"], re.I)
        e["_ex"] = re.compile(e["exclude"], re.I) if e.get("exclude") else None
    return entries


def load_user_rules():
    """3층: 사용자가 정한 영어 규칙 (style_check.py 의 EN_RULES 높음 단계)."""
    if not os.path.exists(STYLE_CHECK):
        return None
    spec = importlib.util.spec_from_file_location("style_check", STYLE_CHECK)
    mod = importlib.util.module_from_spec(spec)
    saved = sys.stdout
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.stdout = saved
    out = []
    for rid, sev, pat, name, fix in getattr(mod, "EN_RULES", []):
        if sev == mod.HIGH:
            out.append({"id": "U-" + rid, "name": name, "fix": fix, "_re": re.compile(pat, re.I)})
    return out


def prose_paragraphs(blocks):
    return [b for b in blocks if b["kind"] in ("prose", "bullet")]


def _hit(text, m, line):
    a, z = max(0, m.start() - 30), min(len(text), m.end() + 30)
    return {"line": line, "text": text[a:m.start()] + "[[" + m.group(0) + "]]" + text[m.end():z]}


def count_patterns(blocks, catalog, genre="essay"):
    """패턴마다 문서 전체 횟수, 문단별 최대 횟수, 걸린 곳. 큰따옴표 안 인용은 세지 않는다."""
    paras = prose_paragraphs(blocks)
    raw_all = "\n".join(b.get("raw", b["text"]) for b in blocks)
    res = {}
    for p in catalog:
        if genre in p.get("exempt", []):
            continue
        hits, per_para = [], []
        if p.get("scope") == "raw":
            for m in p["_re"].finditer(raw_all):
                hits.append(_hit(raw_all, m, 0))
            per_para = [len(hits)]
        elif p.get("scope") == "heading":
            for b in blocks:
                if b["kind"] == "heading":
                    for m in p["_re"].finditer(b["text"]):
                        hits.append(_hit(b["text"], m, b["line"]))
            per_para = [len(hits)]
        else:
            for b in paras:
                text = b["text"] if p.get("scope") == "markup" else strip_md(b["text"])
                qs = quoted_spans(text)
                n = 0
                for m in p["_re"].finditer(text):
                    if in_spans(m.start(), qs):
                        continue
                    n += 1
                    hits.append(_hit(text, m, b["line"]))
                per_para.append(n)
        if hits:
            res[p["id"]] = {"count": len(hits), "max_para": max(per_para) if per_para else 0, "hits": hits}
    return res


def decide(p, c, k=1.0):
    """처리: fix(바로 고침) / crowded(몰림) / note(참고) / format(서식) / ask(질문) / none.
    k 는 length_scale(): 문서 전체 개수 문턱 min_doc 만 k 배로 늘린다. len_scale 이 False 인 패턴(2026 패턴, 이미 긴
    사람 글로 문턱을 정함)은 늘리지 않는다."""
    n, mp = c["count"], c["max_para"]
    if n == 0:
        return "none"
    act = p.get("action", "density")
    if act == "fix":
        return "fix"
    if p.get("len_scale") is False:
        k = 1.0
    md = int(math.ceil(p["min_doc"] * k - 1e-9)) if p.get("min_doc") else 0
    if act == "format":
        return "format" if n >= (md or 1) else "note"
    if act == "ask":
        return "ask"
    crowded = (md and n >= md) or (p.get("min_para") and mp >= p["min_para"])
    return "crowded" if crowded else "note"


def lexical_hits(blocks, lexicon, genre="essay"):
    res = {}
    for e in lexicon:
        if genre in e.get("skip_genres", []):
            continue
        hits = []
        for b in prose_paragraphs(blocks):
            text = strip_md(b["text"])
            qs = quoted_spans(text)
            for m in e["_re"].finditer(text):
                if in_spans(m.start(), qs):
                    continue
                if e["_ex"] and e["_ex"].search(text[max(0, m.start() - 30):m.end() + 30]):
                    continue
                hits.append(_hit(text, m, b["line"]))
        if hits:
            res[e["id"]] = hits
    return res


def content_candidates(blocks, genre):
    """4층: 추상어가 둘 이상인데 숫자, 이름, 인용이 하나도 없는 문단."""
    if genre in FORMAL:
        return []
    out = []
    for b in blocks:
        if b["kind"] != "prose":
            continue
        if len(split_sentences(b["text"])) < 2:
            continue
        ab, an = len(ABSTRACT.findall(b["text"])), len(ANCHOR.findall(b["text"]))
        if ab >= 2 and an == 0:
            out.append({"line": b["line"], "abstract": ab, "text": b["text"][:90]})
    return out


def route(n_fix, n_crowded, n_flags, n_user, k=1.0):
    """작업량. 걸린 종류 수 문턱(3, 12)은 긴 글에서 k**0.75 배로 늘린다. 1층 flag 는 이미 비율이라 그대로."""
    total = n_fix + n_crowded + n_user
    kt = k ** TYPE_EXP
    if total == 0 and n_flags == 0:
        return "nothing to fix"
    if total <= 3 * kt and n_flags <= 1:
        return "light (flagged sentences only)"
    if total <= 12 * kt:
        return "medium (flagged paragraphs)"
    return "heavy (ask content questions first, get consent)"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--genre", default="essay", choices=GENRES)
    ap.add_argument("--json")
    ap.add_argument("--max-hits", type=int, default=6, help="패턴마다 보여 줄 최대 건수 (0 이면 모두)")
    a = ap.parse_args(argv)

    blocks = read_blocks(a.file)
    catalog = load_catalog()
    M = measure_blocks(blocks)
    flags, note = judge(M, a.genre)
    print("File: %s   genre: %s" % (a.file, a.genre))
    print("=" * 64)
    print("Layer 1  metrics")
    print_report(M, flags, note)

    counts = count_patterns(blocks, catalog, a.genre)
    k = length_scale(M.get("n_words"))
    kt = k ** TYPE_EXP
    by = {"fix": [], "crowded": [], "format": [], "ask": [], "note": []}
    for p in catalog:
        if p["id"] in counts:
            d = decide(p, counts[p["id"]], k)
            if d != "none":
                by[d].append(p)
    print("\n" + "=" * 64)
    print("Layer 2  patterns (%d in the catalog)" % len(catalog))
    if k > 1.0:
        print("Long text (%d words): whole-text thresholds x%.2f, amount-of-work and watch-list cluster thresholds x%.2f "
              "(texts up to %d words are judged as written; per-paragraph thresholds never change)."
              % (M["n_words"], k, kt, LEN_BASE))
    titles = (("fix", "Fix now"), ("crowded", "Fix because they cluster"), ("format", "Formatting only"),
              ("ask", "Ask the writer"), ("note", "Once or twice; fine to leave"))
    for key, title in titles:
        ps = sorted(by[key], key=lambda p: (SEV_ORDER.get(p.get("sev"), 3), -counts[p["id"]]["count"]))
        if not ps:
            continue
        print("\n[%s] %d" % (title, len(ps)))
        for p in ps:
            c = counts[p["id"]]
            if key == "note":
                print("  %s %s: %d" % (p["id"], p["name"], c["count"]))
                continue
            print("  %s (%s) %s: %d, max %d in one paragraph" % (p["id"], p.get("sev", ""), p["name"], c["count"], c["max_para"]))
            print("     fix: %s" % p.get("fix", ""))
            if p.get("inject"):
                print("     careful: %s" % p["inject"])
            shown = c["hits"] if a.max_hits <= 0 else c["hits"][:a.max_hits]
            for h in shown:
                print("     line %s: ...%s..." % (h["line"] or "-", " ".join(h["text"].split())))
            if len(shown) < len(c["hits"]):
                print("     and %d more. Fix all of them the same way (--max-hits 0 shows all)" % (len(c["hits"]) - len(shown)))

    lexicon = load_lexicon()
    lex = lexical_hits(blocks, lexicon, a.genre)
    change = [e for e in lexicon if e["id"] in lex and e["tier"] == "change"]
    cond = [e for e in lexicon if e["id"] in lex and e["tier"] == "conditional" and len(lex[e["id"]]) >= 2]
    n_cond_words = len({e["id"] for e in lexicon if e["id"] in lex and e["tier"] == "conditional"})
    print("\n" + "=" * 64)
    print("Layer 2  vocabulary (%d entries)" % len(lexicon))
    if change:
        print("\n[Replace first] %d" % len(change))
        for e in change:
            print("  %s: %d   %s" % (e["word"], len(lex[e["id"]]), e.get("fix", "")))
            for h in lex[e["id"]][:2]:
                print("     line %s: ...%s..." % (h["line"] or "-", " ".join(h["text"].split())))
    if cond:
        print("\n[Repeated, so look at them] %d" % len(cond))
        for e in cond:
            print("  %s: %d" % (e["word"], len(lex[e["id"]])))
    cond_words = [e["word"] for e in lexicon if e["id"] in lex and e["tier"] == "conditional"]
    cluster_min = int(math.ceil(6 * kt - 1e-9))
    if n_cond_words >= cluster_min:
        print("\n[Cluster] %d different watch-list words%s: %s" % (
            n_cond_words, " (%d+ count in a text this long)" % cluster_min if cluster_min > 6 else "",
            ", ".join(cond_words)))
        print("  One of these is normal English; this many together is the tell. Replace about half, starting with the vaguest.")
    elif cond_words and not cond:
        print("\n  watch-list words once each (fine): " + ", ".join(cond_words))
    if not change and not cond and n_cond_words == 0:
        print("  none")
    # weak: 목록 하나만 꼽았거나, 사람 글에도 흔하거나, 빈칸 틀인 낱말 (2026-12-04 다시 합치기). 3번 이상 되풀이될 때만 보이고 작업량은 바꾸지 않는다
    weak_ids = {e["id"] for e in lexicon if e["id"] in lex and e["tier"] == "weak"}
    weak_rep = [e for e in lexicon if e["id"] in weak_ids and len(lex[e["id"]]) >= 3]
    if weak_rep:
        print("\n[Weak list, repeated 3+ times] %d   (named by one source list, very common, or a slot template;"
              " a hint only, never changes the amount of work)" % len(weak_rep))
        for e in weak_rep:
            print("  %s: %d   %s" % (e["word"], len(lex[e["id"]]), e.get("fix", "")))
    if weak_ids:
        print("  weak-list words seen once or twice are not shown (%d different)" % len(weak_ids - {e["id"] for e in weak_rep}))

    user_rules = load_user_rules()
    user_hits = []
    print("\n" + "=" * 64)
    print("Layer 3  the user's own style rules (doc-review-cycle style_check.py, high)")
    if user_rules is None:
        print("  style_check.py not found; skipped.")
    else:
        for r in user_rules:
            for b in prose_paragraphs(blocks):
                for m in r["_re"].finditer(b["text"]):
                    user_hits.append({"id": r["id"], "name": r["name"], "fix": r["fix"], "line": b["line"],
                                      "text": _hit(b["text"], m, b["line"])["text"]})
        if not user_hits:
            print("  none")
        for h in user_hits[:20]:
            print("  %s line %s: ...%s...   -> %s" % (h["name"], h["line"], " ".join(h["text"].split()), h["fix"]))

    cc = content_candidates(blocks, a.genre)
    print("\n" + "=" * 64)
    print("Layer 4  content (abstract words, no number, name or quote)")
    if not cc:
        print("  none")
    for c in cc:
        print("  line %s: %s...  -> do not rewrite; ask the writer for the real detail" % (c["line"], c["text"]))

    hint = route(len(by["fix"]), len(by["crowded"]) + len(change) + (1 if n_cond_words >= cluster_min else 0),
                 len([f for f in flags if f.get("strength") != "hint"]), len({h["name"] for h in user_hits}), k)
    print("\n" + "=" * 64)
    print("Suggested amount of work: " + hint)
    try:
        with open(os.path.join(os.path.dirname(CATALOG), "judgment-rules.json"), encoding="utf-8") as f:
            n_rules = len(json.load(f)["rules"])
    except (OSError, ValueError, KeyError):
        n_rules = "all"
    print("Next: read references/judgment-rules.md from start to end (%s rules no regex can find; "
          "rules with a 'Scripts' line are partly measured above, the rest only reading finds)." % n_rules)
    if a.json:
        out = {"file": a.file, "genre": a.genre, "metrics": M, "flags": flags, "route": hint, "length_scale": k,
               "patterns": {pid: dict(c) for pid, c in counts.items()},
               "lexicon": dict(lex), "user_rules": user_hits, "content": cc}
        json.dump(out, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
