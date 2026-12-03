#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""영어 글을 읽고 나누는 공용 함수. 다른 스크립트가 가져다 쓴다."""
import os
import re
import zipfile

# ---------------------------------------------------------------- 읽기

def read_blocks(path):
    """문서를 블록 목록으로 읽는다. 블록: {"kind", "text", "line"}.

    kind: prose(줄글), heading, bullet, table, code, quote. 지표와 패턴은 prose와 bullet에서만 본다.
    .md .txt .tex .docx 를 읽는다.
    """
    ext = os.path.splitext(path)[1].lower()
    blocks = []
    if ext == ".docx":
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8", "replace")
        for i, para in enumerate(re.findall(r"<w:p[ >].*?</w:p>", xml, re.S), 1):
            style = re.search(r'<w:pStyle w:val="([^"]+)"', para)
            t = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", para, re.S))
            for a, b in (("&lt;", "<"), ("&gt;", ">"), ("&amp;", "&"), ("&quot;", '"'), ("&apos;", "'")):
                t = t.replace(a, b)
            t = t.strip()
            if not t:
                continue
            kind = "heading" if style and re.match(r"(?i)(heading|title)", style.group(1)) else "prose"
            blocks.append({"kind": kind, "text": t, "line": i})
        return blocks
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        raw = f.read().splitlines()
    in_code = False
    buf, buf_line = [], 0
    # 빈 줄 없이 한 줄에 한 문단씩 붙여 넣은 글은 줄마다 문단으로 본다 (korean-humanizer 와 같은 규칙)
    plain = [x.strip() for x in raw if x.strip() and not re.match(r"^(#|\||```|>|[-*+•]\s|\d+[.)]\s)", x.strip())]
    ends = sum(1 for x in plain if re.search(r"[.!?…][\"'”’)\]]*$", x))
    nz = [j for j, x in enumerate(raw) if x.strip()]
    inner_blank = bool(nz) and any(not raw[j].strip() for j in range(nz[0], nz[-1] + 1))
    line_mode = ext != ".tex" and len(plain) >= 2 and not inner_blank and ends >= 0.7 * len(plain)

    def flush():
        if buf:
            blocks.append({"kind": "prose", "text": " ".join(buf).strip(), "line": buf_line})
            buf.clear()

    for i, line in enumerate(raw, 1):
        s = line.strip()
        if ext == ".tex":
            s = re.sub(r"(?<!\\)%.*", "", s).strip()
            if re.match(r"\\(section|subsection|subsubsection|title|chapter)\*?\{", s):
                flush()
                blocks.append({"kind": "heading", "text": re.sub(r"\\[a-zA-Z]+\*?\{|\}", "", s), "line": i})
                continue
            s = re.sub(r"\$[^$]*\$", " X ", s)
            s = re.sub(r"\\(cite|ref|label|input|includegraphics|begin|end|usepackage|documentclass|bibliography\w*)"
                       r"\*?(\[[^\]]*\])*\{[^}]*\}", " ", s)
            s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s).replace("{", " ").replace("}", " ").replace("~", " ").strip()
        if s.startswith("```"):
            flush()
            in_code = not in_code
            continue
        if in_code:
            continue
        if not s:
            flush()
            continue
        if s.startswith("#"):
            flush()
            blocks.append({"kind": "heading", "text": s.lstrip("# ").strip(), "line": i, "raw": s})
        elif s.startswith("|"):
            flush()
            blocks.append({"kind": "table", "text": s, "line": i})
        elif s.startswith(">"):
            flush()
            blocks.append({"kind": "quote", "text": s.lstrip("> ").strip(), "line": i})
        elif re.match(r"^([-*+•]|\d+[.)])\s+", s):
            flush()
            blocks.append({"kind": "bullet", "text": re.sub(r"^([-*+•]|\d+[.)])\s+", "", s), "line": i, "raw": s})
        else:
            if not buf:
                buf_line = i
            buf.append(s)
            if line_mode:
                flush()
    flush()
    return blocks


def prose_text(blocks, kinds=("prose", "bullet")):
    return "\n".join(b["text"] for b in blocks if b["kind"] in kinds)


# ---------------------------------------------------------------- 문장과 낱말

_ABBR = ["Mr", "Mrs", "Ms", "Dr", "Prof", "Sr", "Jr", "St", "vs", "etc", "e.g", "i.e", "al", "Fig", "fig", "No", "Inc",
         "Ltd", "Co", "Corp", "approx", "Jan", "Feb", "Mar", "Apr", "Jun", "Jul", "Aug", "Sep", "Sept", "Oct", "Nov", "Dec",
         "U.S", "U.K", "Ph.D", "cf", "ca", "Eq", "eq", "Sec", "Vol", "pp"]
_ABBR_RE = re.compile(r"\b(" + "|".join(re.escape(a) for a in _ABBR) + r")\.", re.I)


def split_sentences(text):
    """줄글 한 문단을 문장으로 나눈다. 약어와 소수점에서는 자르지 않는다."""
    t = _ABBR_RE.sub(lambda m: m.group(1).replace(".", "∯") + "∯", text)
    t = re.sub(r"(?<=\d)\.(?=\d)", "∯", t)
    parts = re.split(r"(?<=[.!?…])[\"'”’)\]]*\s+(?=[\"'“‘(\[]?[A-Z0-9])", t)
    return [p.replace("∯", ".").strip() for p in parts if p.strip()]


_WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*|\d+(?:[.,]\d+)*")


def words(text):
    return _WORD.findall(text)


def strip_md(text):
    t = re.sub(r"`[^`]*`", " ", text)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"https?://\S+", " ", t)
    return t


def quoted_spans(text):
    """큰따옴표 안 (인용). 고칠 대상이 아니다."""
    return [(m.start(), m.end()) for m in re.finditer(r"\"[^\"\n]{1,400}\"|“[^”\n]{1,400}”", text)]


def in_spans(pos, spans):
    return any(a <= pos < b for a, b in spans)


# ---------------------------------------------------------------- 세기 표지 (검문에서 전후 개수를 비교)

HEDGES = re.compile(r"\b(may|might|could|perhaps|possibly|likely|unlikely|probably|appears? to|seems? to|suggests?|"
                    r"tend(s)? to|somewhat|arguably|in part|to some extent|we (think|believe)|I (think|believe))\b", re.I)
OBLIGATION = re.compile(r"\b(must|should|need(s)? to|have to|has to|ought to|required to)\b", re.I)
NEGATION = re.compile(r"\b(not|no|never|none|neither|nor|without|cannot)\b|n['’]t\b", re.I)
CERTAINTY = re.compile(r"\b(always|never|all|every|clearly|certainly|definitely|undoubtedly|proves?|guarantees?)\b", re.I)
FIRST_PERSON = re.compile(r"\b(I|me|my|mine|we|us|our|ours)\b")
CAUSAL = re.compile(r"\b(because|since|so that|so|therefore|thus|as a result|which is why|that's why|due to)\b", re.I)
CONTRACTION = re.compile(r"\b[A-Za-z]+['’](t|s|re|ve|ll|d|m)\b")
NOMINAL = re.compile(r"\b[A-Za-z]{4,}(tion|sion|ment|ness|ity|ance|ence|ization|isation)s?\b", re.I)
NUMBER = re.compile(r"(?<![A-Za-z])[-+]?\d[\d,]*(?:\.\d+)?%?")
