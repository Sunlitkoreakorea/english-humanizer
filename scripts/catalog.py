#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2층 패턴 목록 (영어). 이 파일이 원본이다.

  python catalog.py --dump      references/patterns.json 과 references/pattern-catalog.md 를 다시 만든다
  python catalog.py --check     정규식이 모두 컴파일되는지, 번호가 겹치지 않는지 본다

공개된 영어 humanizer 12개(모두 MIT)에서 뽑은 645개 항목을 대조해 합쳤다 (2026-12-03).
2026-12-04 다시 합치기: 처음 합칠 때 줄이거나 뺀 항목을 모두 되살렸다. 이 파일의 PATTERNS 뒤에
catalog_full.py 의 WIDEN(기존 패턴에 더한 갈래)과 NEW(새 패턴)를 붙인다. 읽어야 아는 규칙은
references/judgment-rules.md, 낱말은 references/lexicon.json (change, conditional, weak 세 등급).
어떤 항목을 어디로 합치고 무엇을 뺐는지는 references/merge-map.md 에 있다. 출처 약자:
  BL blader/humanizer        AD adelaidasofia/humanizer     TS tseltze/ai_humanizer (blader 2.5.1 사본)
  HP hardikpandya/stop-slop  KH kenhuangus/stop-slop        MS misbahsy/anti-ai-slop
  KJ kjmagnan1s/anti-slop    CB conorbronsdon/avoid-ai-writing  SP sam-paech/slop-forensics
  PG petergyang/no-ai-slop   JP jpeggdev/humanize-writing   HD haidrrrry/humanize-ai-writing
  W  Wikipedia "Signs of AI writing"   R 연구   U 글쓴이 본인 규칙
저작권 표시는 NOTICE.md.

근거(evidence) 칸의 'fp a/b' 는 avoid-ai-writing 의 오탐 평가(evals/fp-by-rule/2026-11-29)에서
사람 글 377편 중 a편, 기계 글 517편 중 b편에 걸렸다는 뜻이다. 이 평가의 기계 글은 대부분 2022년 ChatGPT
(HC3)와 RAID 라서, 요즘 Claude 버릇은 'unobserved'(양쪽 다 0)로 나오는 것이 많다.

처리(action):
  fix      한 번만 나와도 고친다
  density  몰려 있을 때만 고친다 (문서 min_doc 회 이상, 또는 한 문단 min_para 회 이상)
  keep     사람도 흔히 쓴다. 심하게 몰릴 때만 알린다
  format   글은 두고 서식만 정리한다
  ask      고치지 않고 글쓴이에게 묻는다 (사실이 있어야 고칠 수 있는 것)

심각도(sev): S1 한 번으로도 눈에 띔, S2 두세 번 겹치면 눈에 띔, S3 다른 것과 겹칠 때만 의미 있음.
범위(scope): 빈칸이면 줄글과 글머리표 본문(마크다운 지움), markup 은 마크다운 그대로, raw 는 문서 전체 원문,
heading 은 제목만.
"""
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ported_regex import PORTED as X  # noqa: E402

START = r"(?:^|(?<=[.!?]\s)|(?<=[.!?][\"'”’)]\s))"      # 문장 첫머리
ABBR = r"(?:Mr|Mrs|Ms|Dr|St|Prof|Jr|Sr|No|Fig|Inc|Ltd|Co|Gen|Lt|Sgt|Mt|Vol|Ch)"   # 마침표가 붙는 약어
FORMAL = ("report", "paper", "docs")
# 보이지 않는 글자: 폭 없는 공백, 소프트 하이픈, 방향 표시 (소스에 그대로 두지 않으려고 코드값으로 만든다)
INVISIBLE = "[" + "".join(chr(c) for c in (0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF, 0x00AD)) + chr(0x202A) + "-" + chr(0x202E) + chr(0x2066) + "-" + chr(0x2069) + "]"


def _bare(r):
    """맨 앞의 전역 플래그 (?m) 를 뗀다. 진단은 늘 re.I | re.M 으로 컴파일하므로 없어도 같다."""
    return re.sub(r"^\(\?m\)", "", r)


def alt(*parts):
    """옮겨 온 정규식(키)과 직접 쓴 정규식을 하나로 묶는다."""
    return "|".join("(?:%s)" % _bare(X[p] if p in X else p) for p in parts)


def P(pid, group, name, sev, regex, action, fix, src, min_doc=0, min_para=0, evidence="observed", inject="",
      exempt=(), scope="", before="", after=""):
    return {"id": pid, "group": group, "name": name, "sev": sev, "regex": regex, "action": action,
            "min_doc": min_doc, "min_para": min_para, "fix": fix, "src": src, "evidence": evidence,
            "inject": inject, "exempt": list(exempt), "scope": scope, "before": before, "after": after}


S, R, W, I, H, A, C, F, PU, V, XF = ("S Structure (contrast and setup frames)", "R Rhythm", "W Word choice",
                                     "I Inflation and puffery", "H Hedging", "A Authority", "C Chatbot residue",
                                     "F Formatting", "P Punctuation", "V Voice", "X Filler")

# MS S7 의 "this matters" 갈래는 I07 (몰릴 때만)이 맡는다. "This matters because <실제 이유>"는 괜찮은 문장이다 (CB)
_THIS_MATTERS = r"|(?:\bthis\s+(?:is\s+)?(?:matters|distinction\s+matters|part\s+matters)\b)"
assert _THIS_MATTERS in X["MS:S7"]
MS_S7 = X["MS:S7"].replace(_THIS_MATTERS, "")

NO_INVENT = "Do not invent the missing fact. If the sentence only works with a detail you don't have, ask"

PATTERNS = [
    # ---------------------------------------------------------------- S 구조
    P("S01", S, "\"Not just X, it's Y\" reveal", "S1",
      alt("CB:negative-parallelism:reveal",
          # 두 문장으로 나눈 꼴: "This isn't a tooling problem. It's a trust problem."
          r"\b(?:it|this|that|they|he|she)\s+(?:is|was|are|were)(?:n['’]t|\s+not)\s+(?:just\s+|only\s+|merely\s+|simply\s+|about\s+)?"
          r"[^.!?\n]{1,60}[.;]\s+(?:It|This|That|They|He|She)(?:['’]s|['’]re|\s+(?:is|was|are|were))\b",
          r"\b(?:this|that|it)\s+(?:does|did)(?:n['’]t|\s+not)\s+mean\b[^.!?\n]{1,80}[.;]\s+It\s+means\b",
          START + r"Not\s+(?:just|only|merely)\s+[^.!?\n,]{1,50},\s*(?:it|this|that|they)(?:['’](?:s|re)|\s+(?:is|are))\b",
          r"\bstops?\s+being\s+[^.!?\n]{1,40}\s+and\s+starts?\s+being\b"), "fix",
      "State Y directly. Drop the X you set up only to knock down", "BL:1 AD:9 TS:9 HP KH KJ MS:S1 PG HD:4 JP CB W",
      evidence="named by 11 of 12 sources; fp unobserved", inject="Don't swap it for another frame (\"rather than\", a colon reveal)",
      before="It isn't just a tool, it's a way of thinking.", after="The tool changed how we plan the week."),
    P("S02", S, "\"Isn't X. It's Y\" plain contrast", "S2", X["CB:negative-parallelism:contrast"], "density",
      "Keep one only if the contrast is real and someone actually holds X. Otherwise say Y", "CB KJ MS:S1 HP KH", min_doc=2,
      evidence="CB reports it only when a second frame is present"),
    P("S03", S, "\"not only X but (also) Y\"", "S3", r"\bnot\s+(?:just|only|merely|simply)\b[^.!?\n]{0,100}?\bbut\b", "density",
      "Normal English once. When it repeats, write \"X and Y\"", "AD:9 MS:S1 U", min_doc=2,
      evidence="the writer's own rule (style_check not_only, LOW)"),
    P("S04", S, "\"The problem isn't X\" / \"It's not about X, it's about Y\"", "S2",
      # 뒤에 "It's ..."로 답을 대는 꼴만 ("The problem isn't solved yet." 같은 보통 문장은 두기)
      r"\bthe\s+(?:question|problem|issue|answer|point|challenge|goal|real\s+\w+)\s+(?:is|was)(?:n['’]t|\s+not)\b[^.!?\n]{1,80}"
      r"[.;,]\s*(?:it['’]s|it\s+is|it\s+was|the\s+(?:question|problem|issue|answer|point)\s+is)\b|"
      r"\b(?:it|this)(?:['’]s|\s+is)\s+not\s+about\b[^.!?\n]{1,80}?[,;.]\s*(?:it|this)(?:['’]s|\s+is)\s+about\b",
      "fix", "Name the real problem in the first sentence", "MS:S1 HP KH KJ", before="The problem isn't the budget. It's trust.",
      after="The team doesn't trust the forecast."),
    P("S05", S, "\"Not because X. Because Y\"", "S1", r"\bnot\s+because\b[^.?!]{1,80}[.?!,;]\s*(?:it['’]s\s+|but\s+)?because\b", "fix",
      "Give the reason once", "KJ MS:S1 HP"),
    P("S06", S, "Minimizer contrast (\"rather than merely\", \"isn't simply\")", "S2", X["CB:negative-parallelism:minimizer"],
      "density", "Drop the minimizer and the strawman", "CB", min_doc=2),
    P("S07", S, "Negation chain (\"No X. No Y. No Z.\")", "S1",
      alt("CB:negation-chain",
          # CB 는 쉼표로 이은 꼴만 잡는다. 마침표로 나눈 꼴과 대문자 낱말, 같은 주어의 "did not" 세 번을 더한다
          r"(?-i:" + START + r"No\s+[\w'’-]+(?:\s+[\w'’-]+)?[.!]\s+No\s+[\w'’-]+(?:\s+[\w'’-]+)?[.!]\s+No\s+[\w'’-]+)",
          r"\bno\s+\w+(?:\s+\w+)?,\s*no\s+\w+(?:\s+\w+)?,\s*(?:and\s+|or\s+)?no\s+\w+",
          r"\b(?P<nsubj>\w+)\s+(?:did\s+not|didn['’]t)\s+\w+[^.!?\n]{0,30}[.!]\s+(?P=nsubj)\s+(?:did\s+not|didn['’]t)\s+\w+"
          r"[^.!?\n]{0,30}[.!]\s+(?P=nsubj)\s+"
          r"(?:did\s+not|didn['’]t)\b"), "fix",
      "Say what it does have. One plain sentence", "CB HP KH MS PG", evidence="fp unobserved",
      before="No setup. No config. No waiting.", after="It runs as soon as you install it."),
    P("S08", S, "Negative listing (\"Not a X. Not a Y.\", \"Not always. Not perfectly.\")", "S1",
      alt("KJ:negative-listing", r"\bNot\s+(?:always|perfectly|entirely|completely|exactly|yet|once)\.\s+(?:Not|But)\b",
          r"\b(?:It|This|That)\s+(?:wasn['’]t|isn['’]t|was\s+not|is\s+not)\s+[^.!?\n]{1,40}\.\s+(?:It|This|That)\s+"
          r"(?:wasn['’]t|isn['’]t|was\s+not|is\s+not)\s+[^.!?\n]{1,40}\."), "fix",
      "Say what it is, or give the one real limit", "KJ HP KH PG"),
    P("S09", S, "Tailing negation (\", no guessing.\")", "S2", X["KJ:tailing-negation"], "density",
      "Fold into the sentence or cut", "KJ AD:9 BL:1", min_doc=2),
    P("S10", S, "False concession (\"While X is impressive, Y remains a challenge\")", "S2", X["CB:false-concession"], "fix",
      "Name the actual strength and the actual problem", "CB KJ", evidence="fp unobserved"),
    P("S11", S, "\"Less like X, more like Y\" reframe", "S2", X["CB:less-more-reframe"], "fix", "Say what it is like", "CB"),
    P("S12", S, "Faux insight (\"what most people miss\", \"nobody talks about\")", "S1",
      alt("MS:S3", "KJ:faux-insight", "CB:novelty-inflation"), "fix",
      "Cut the setup and state the point. Don't claim others missed it", "MS:S3 KJ PG CB HP KH"),
    P("S13", S, "Staged run-up (\"Here's the thing\", \"The truth is\", \"Let me be clear\")", "S2",
      r"\bhere['’]s\s+(?:the\s+thing|the\s+deal|the\s+kicker|the\s+catch|the\s+twist|the\s+problem|the\s+truth|the\s+real\s+\w+|"
      r"what\s+(?:nobody|no\s+one|most\s+people)\b)|\blet\s+me\s+be\s+(?:clear|honest|blunt|direct)\b|"
      r"\bI['’]?(?:ll|m\s+going\s+to)\s+be\s+(?:honest|blunt|real)\b|\b(?:the\s+)?(?:uncomfortable|hard|honest|simple|brutal)\s+truth\s+is\b|"
      r"\bthe\s+truth\s+is\b|\bcan\s+we\s+talk\s+about\b", "fix", "Delete the run-up; start with the point",
      "BL:4 MS:S2 HP KH PG JP", inject="\"Look,\" and \"So\" openers are not flagged: jpeggdev recommends them, stop-slop bans them",
      before="Here's the thing: most plans fail in week two.", after="Most plans fail in week two."),
    P("S14", S, "Colon reveal (\"The catch: ...\")", "S2",
      alt("MS:S5", "KJ:colon-reveal",
          r"\bthe\s+(?:detail|part|thing|piece|trick|secret)\s+that\s+(?:makes|made)\s+(?:it|this|all\s+the\s+difference)"
          r"(?:\s+(?:work|click|matter))?\s*:\s"), "density",
      "Write it as a normal sentence", "MS:S5 KJ PG", min_doc=2),
    P("S15", S, "Question answered at once (\"The result? ...\")", "S1",
      START + r"(?:The\s+|And\s+the\s+|So\s+the\s+)?(?:result|answer|catch|problem|reason|twist|kicker|outcome|takeaway|truth|secret|"
      r"difference|verdict|fix|solution|cost|lesson)s?\?\s+\S", "fix", "State the answer as a sentence",
      "HP KH JP", before="The result? A 40% drop.", after="Errors dropped 40%."),
    P("S16", S, "Rhetorical setup (\"Think about it.\", \"Sound familiar?\", \"But what does this mean for\")", "S1",
      alt("MS:S4", "CB:rhetorical-question", r"\bwhat\s+if\s+I\s+told\s+you\b"), "fix", "Cut it and say the point",
      "MS:S4 CB HP KH KJ PG BL:5", exempt=("docs",)),
    P("S17", S, "Many rhetorical questions", "S3", X["MS:D2"], "density",
      "Turn most questions into statements", "MS:D2 CB", min_doc=4, min_para=3, exempt=("speech", "social")),
    P("S18", S, "Formulaic opener (\"In today's fast-paced world\", \"In an era where\")", "S1",
      alt("CB:formulaic-opener",
          r"\bin\s+today['’]s\s+(?:fast-paced|digital|modern|ever-changing|ever-evolving|rapidly\s+(?:changing|evolving)|"
          r"competitive|interconnected)\b|\bin\s+an?\s+(?:era|age|world)\s+(?:where|of|when)\b"), "fix",
      "Start with the subject itself",
      "CB JP KH MS:W2 AD BL:4", before="In today's fast-paced digital world, teams need clear notes.",
      after="Teams need clear notes."),
    P("S19", S, "Speculative opener (\"Imagine a world where\")", "S1", X["CB:speculative-opener"], "fix",
      "Describe the real case", "CB"),
    P("S20", S, "Launch-copy intro (\"Meet X, your new\", \"Enter X.\")", "S2", X["CB:launch-intro"], "fix",
      "Say what it is and what it does", "CB"),
    P("S21", S, "\"Despite challenges ... continues to thrive\" / Challenges-and-prospects formula", "S2",
      r"\bdespite\s+(?:its\s+|their\s+|these\s+|the\s+|many\s+|some\s+)?(?:[^.!?\n]{0,60}?\s)?challenges\b[^.!?\n]{0,80}?"
      r"\bcontinues?\s+to\s+(?:thrive|grow|flourish|evolve)\b|\bdespite\s+(?:its|their)\s+[^.!?\n]{0,60}?\bfaces?\s+"
      r"(?:several\s+|many\s+|significant\s+)?challenges\b|\b(?:challenges\s+and\s+(?:future\s+(?:prospects|directions)|legacy)|"
      r"future\s+outlook)\b", "fix", "Name the specific problem and what was done about it", "AD:6 TS:6 CB HD:10 JP KJ:c6 W",
      exempt=("paper", "report")),
    P("S22", S, "Summary-recap ending (\"In conclusion\", \"To sum up\")", "S2", X["MS:S13"], "fix",
      "End on the last real point. Don't restate", "MS:S13 PG CB JP", exempt=("paper", "report", "docs", "speech")),
    P("S23", S, "Generic upbeat closer (\"The future looks bright\", \"only time will tell\")", "S1",
      alt("CB:generic-conclusion", "CB:future-narrative",
          r"\bexciting\s+times\s+(?:lie\s+)?ahead\b|\ba\s+step\s+in\s+the\s+right\s+direction\b|\bthe\s+possibilities\s+are\s+endless\b|"
          r"\bthe\s+journey\s+(?:is\s+)?(?:just\s+)?(?:beginning|getting\s+started)\b"), "fix",
      "Cut it, or end with a concrete next step the text already contains", "CB KJ AD:25 TS:25 JP HD:10 BL:13",
      evidence="generic-conclusion fp 0/1"),
    P("S24", S, "Fake-profound kicker (\"That's the whole point.\", \"The rest is details.\")", "S1",
      alt("MS:S12", r"\bwe['’]?re\s+(?:all\s+)?(?:only|just)\s+getting\s+started\b"), "fix",
      "Cut the kicker; the paragraph already made the point", "MS:S12 KJ PG BL:2"),
    P("S25", S, "Partition template (\"That's only half the story\")", "S2", X["MS:S16"], "fix", "Give both halves plainly",
      "MS:S16"),
    P("S26", S, "Signposting (\"Let's dive in\", \"Let's break this down\", \"without further ado\")", "S2",
      alt("CB:lets-construction", "KJ:signposting", r"\bwithout\s+further\s+ado\b|\bbuckle\s+up\b"), "fix",
      "Cut the announcement and start", "CB KJ AD:28 TS:28 HP KH", exempt=("docs", "speech", "paper")),
    P("S27", S, "Interpretive metadiscourse (\"The key takeaway here is\", \"As you can see\")", "S2",
      alt("MS:S8", r"\bwhat\s+this\s+means\s+for\s+(?:you|us|your\s+\w+)\s*:"), "density",
      "Delete the frame, keep the content", "MS:S8 PG HP KH", min_doc=2, exempt=FORMAL),
    P("S28", S, "Template phrase (\"a crucial step towards\", \"whether you're X or Y\")", "S2",
      alt("CB:template-phrase", "KJ:template-phrases"), "fix",
      "Replace the slot-fill with what actually happened", "CB KJ", evidence="fp 0/2"),
    P("S29", S, "Wh- opener crutch (\"What makes X special is\")", "S3", X["KJ:wh-openers"], "density",
      "Start with the subject", "KJ HP KH", min_doc=2),
    P("S30", S, "Concession reflex (\"To be fair ... That said\")", "S2", X["KJ:concession-reflex"], "fix",
      "Keep one only when there is a real tradeoff", "KJ"),
    P("S31", S, "Crowd contrast (\"While everyone else was still debating\")", "S2", X["CB:crowd-contrast"], "fix",
      "Drop the invented crowd", "CB"),
    P("S32", S, "Second-person premise (\"If X is your thing\")", "S3", X["KJ:second-person-conditional"], "density",
      "Address the reader directly or cut", "KJ", min_doc=2),
    P("S33", S, "Analogy opener (\"Think of X as a bouncer at a nightclub\")", "S3",
      START + r"Think\s+of\s+[^.!?\n]{1,60}\s+as\s+(?:a|an|the)\b", "density",
      "Explain the thing itself; keep an analogy only if the reader needs it", "KH CB KJ", min_doc=2,
      exempt=("speech",)),

    # ---------------------------------------------------------------- R 리듬
    P("R01", R, "Dramatic fragment (\"Period.\", \"Full stop.\", \"That's it. That's the whole thing.\")", "S1",
      alt("MS:S11", START + r"(?:Period|Full\s+stop|End\s+of\s+story|Simple\s+as\s+that|Just\s+like\s+that)\."), "fix",
      "Join it to the sentence before or cut it", "MS:S11 BL:2 HP KH KJ PG"),
    P("R02", R, "Staccato run (three very short sentences in a row)", "S2",
      r"(?-i:(?:(?:^|(?<=\s))(?!" + ABBR + r"\.)[A-Z][\w'’-]*(?:\s[\w'’-]+)?[.!]\s+){2}"
      r"(?!" + ABBR + r"\.)[A-Z][\w'’-]*(?:\s[\w'’-]+)?[.!](?=\s|$))", "fix",
      "Join into one sentence", "HP KH MS:R2 BL:2 PG", inject="Don't replace it with an \"X, Y, and Z\" triad",
      before="Fast. Cheap. Reliable.", after="It is fast and cheap, and it is reliable."),
    P("R03", R, "\"X, Y, and Z\" triads", "S3", X["MS:F3"], "density",
      "Keep the item that matters, or use two", "BL:6 AD:10 HP KH MS:F3 JP HD:5 CB", min_doc=4, min_para=2),
    P("R04", R, "Sentence-initial transitions (Moreover, Furthermore, Additionally)", "S2",
      START + r"(?:Moreover|Furthermore|Additionally|In\s+addition|Notably|Importantly|Crucially|Ultimately|Interestingly|"
      r"Consequently|Indeed|Essentially|Fundamentally|In\s+essence|Simply\s+put)\b,?", "density",
      "Delete when the next sentence follows anyway; use \"so\" or \"because\" when it is a reason", "CB JP KH MS:W3 U",
      min_doc=3, min_para=2, evidence="transition fp 23/29: no separation alone; flag only pile-ups"),
    P("R05", R, "Contrastive tails (\"rather than\", \"instead of\") piling up", "S3", X["MS:D1"], "density",
      "Say what it is; drop most of the contrasts", "MS:D1", min_doc=4, min_para=2),

    # ---------------------------------------------------------------- W 낱말
    P("W01", W, "Copula avoidance (\"serves as\", \"stands as\", \"boasts\")", "S2",
      r"\b(?:serv(?:e|es)\s+as\s+(?:a|an|the)\b|stands?\s+as\s+(?:a|an|the)\b|boast(?:s|ed|ing)?\s+(?:a|an|the|over|more|some|\d)|"
      r"functions?\s+as\s+(?:a|an|the)\b|acts?\s+as\s+(?:a|an|the)\s+(?:central|single|unified|comprehensive|key|vital|crucial)\b|"
      r"represents?\s+(?:a|an)\s+(?:significant|major|important|key|crucial|pivotal|bold|new)\b|features\s+(?:a|an)\s)", "density",
      "Use is, are, has", "BL:18 AD:8 TS:8 CB KJ:c7 MS:S9 HD:8 JP", min_doc=2, exempt=("docs",),
      evidence="tier1-clarity fp 25/40", before="The library serves as a hub for the town.", after="The library is the town's hub."),
    P("W02", W, "Wordy phrase (\"due to the fact that\", \"in order to\", \"has the ability to\")", "S3",
      r"\b(?:due\s+to\s+the\s+fact\s+that|in\s+order\s+to|has\s+the\s+ability\s+to|provides?\s+the\s+ability\s+to|is\s+able\s+to|"
      r"at\s+this\s+point\s+in\s+time|for\s+the\s+purpose\s+of|in\s+the\s+event\s+that|with\s+regard\s+to|"
      r"a\s+(?:wide|broad)\s+(?:range|variety|array)\s+of|(?:made|make|makes|making)\s+(?:a|the)\s+decision|"
      r"commenc(?:e|es|ed|ing)|ascertain(?:s|ed|ing)?)\b", "density",
      "because, to, can, if, about, many, decided", "CB MS:S9 HP KH U", min_doc=3),
    P("W03", W, "\"Real/actual\" inflation (\"real impact\", \"actual value\")", "S2", X["CB:real-actual-inflation"], "density",
      "Drop real/actual, or give the number", "CB", min_doc=2),
    P("W04", W, "Hollow intensifiers (genuinely, truly, quite frankly)", "S3", X["CB:hollow-intensifier"], "keep",
      "Cut most of them", "CB MS:W5 HP KH PG", min_doc=3, evidence="fp 12/13: no separation; only a pile-up matters"),
    P("W05", W, "Confidence adverbs (interestingly, importantly, undoubtedly)", "S3", X["CB:confidence-calibration"], "keep",
      "Let the content show it is interesting", "CB KJ", min_doc=3, evidence="fp 5/0: leans human; only 3+ matter"),
    P("W06", W, "Lazy extremes (everyone, nobody, always, never)", "S3",
      r"\b(?:every\s+single|any\s+and\s+all|everybody|everyone|nobody|always|never)\b", "keep",
      "Keep the true ones; scope the rest (\"most of my classmates\")", "MS:W7 HP KH", min_para=3,
      inject="Narrowing \"always\" to \"often\" is fine; don't flip a claim"),
    P("W07", W, "\"deeply\" collocations (deeply rooted, deeply personal)", "S2", X["CB:tier2:deeply"], "density",
      "Cut \"deeply\" or show why", "CB", min_doc=2),
    P("W08", W, "AI-discourse words (load-bearing, failure mode, guardrails, surface area)", "S2",
      X["KJ:discourse-vocabulary-bleed"], "density", "Use the plain word the reader's field uses", "KJ CB", min_doc=2,
      exempt=("docs", "paper"), evidence="KJ: 'would a plumber say it?' test"),
    P("W09", W, "\"Quietly\" as hype (\"quietly reshaping\")", "S2",
      r"\bquietly\s+(?:becom\w*|reshap\w*|transform\w*|redefin\w*|revolutioni[sz]\w*|rewrit\w*|chang\w*\s+everything|powering|"
      r"winning|taking\s+over|eating)\b", "fix", "Say what changed and for whom", "KJ"),
    P("W10", W, "Stock hyphenated compounds (data-driven, cross-functional, best-in-class)", "S3",
      r"\b(?:data-driven|cross-functional|high-quality|real-time|decision-making|well-known|long-term|client-facing|"
      r"user-friendly|cutting-edge|game-changing|forward-thinking|results-driven|detail-oriented|future-proof|mission-critical|"
      r"best-in-class|world-class|state-of-the-art|next-generation|ever-evolving)\b", "density",
      "Keep the ones that carry meaning; cut the decorative ones", "BL:10 AD:26 TS:26 CB", min_doc=3),
    P("W11", W, "Stilted register (\"proves insufficient\", \"leaves much to be desired\")", "S3", X["MS:S17"], "density",
      "Say it plainly (\"didn't work\")", "MS:S17", min_doc=2),

    # ---------------------------------------------------------------- I 부풀림
    P("I01", I, "Significance inflation (\"pivotal moment\", \"plays a crucial role\", \"testament to\")", "S1",
      alt("CB:significance-inflation", MS_S7,
          r"\bplay(?:s|ed|ing)?\s+an?\s+(?:crucial|vital|pivotal|key|significant|instrumental|central|essential|critical|"
          r"important|major)\s+role\b|"
          r"\b(?:stands?|serves?)\s+as\s+a\s+(?:testament|reminder|beacon)\b|\bcannot\s+be\s+overstated\b|"
          r"\bleaves?\s+an?\s+(?:lasting|indelible)\s+(?:mark|legacy|impact)\b|\bwatershed\s+moment\b"), "fix",
      "Say what it did, with a number or example if the text has one", "BL:13 AD:1 TS:1 CB MS:S7 HD:2 JP KH PG W",
      inject=NO_INVENT, before="The festival plays a pivotal role in the town's identity.",
      after="The festival brings in most of the town's summer visitors."),
    P("I02", I, "Trailing -ing significance (\", highlighting its commitment to\")", "S1",
      r",\s+(?:highlighting|underscoring|underlining|emphasi[sz]ing|reflecting|showcasing|symboli[sz]ing|signall?ing|demonstrating|"
      r"illustrating|cementing|solidifying|reinforcing|contributing\s+to|fostering|cultivating|paving\s+the\s+way|marking)\s+"
      r"(?:the|a|an|its|their|his|her|how|why|that|our|your|this)\b", "density",
      "Cut the tail, or make it its own sentence with a real claim", "BL:15 AD:3 TS:3 CB MS:S6 KJ:c3 PG HD:3 JP W",
      min_doc=2, before="The city added bike lanes, highlighting its commitment to sustainability.",
      after="The city added 12 km of bike lanes."),
    P("I03", I, "Brochure language (\"nestled in\", \"in the heart of\", \"breathtaking\")", "S2",
      r"\b(?:nestled\s+(?:in|among|between|within)|in\s+the\s+heart\s+of|breathtaking|must-(?:visit|see|read|have)|"
      r"stunning\s+(?:natural\s+)?(?:beauty|views?|scenery)|rich\s+(?:cultural\s+)?(?:heritage|history|tapestry)|hidden\s+gems?|"
      r"world-renowned|a\s+vibrant\s+(?:hub|community|tapestry|mix|city|culture)|boasts\s+a\s+(?:rich|vibrant|stunning|wide))",
      "fix", "Describe one concrete thing instead", "AD:4 TS:4 BL:16 HD:7 JP KJ:c4 W"),
    P("I04", I, "Promotional adjective stack (\"powerful and intuitive\")", "S2", X["MS:F4"], "fix",
      "Keep one adjective, or show the feature", "MS:F4 KH"),
    P("I05", I, "Tradeoff-free promise (\"without sacrificing quality\")", "S2", X["CB:tradeoff-free-promise"], "fix",
      "Name the real cost or cut the promise", "CB"),
    P("I06", I, "Weight assignment (\"Let that sink in\", \"Read that again\", \"That's not nothing\")", "S1",
      r"\blet\s+that\s+sink\s+in\b|\bread\s+that\s+again\b|\bthat['’]s\s+not\s+nothing\b|\bworth\s+naming\b|"
      r"\bthe\s+punchline\s+is\b|\bsit\s+with\s+that\b", "fix", "Cut it; the reader decides what matters", "KJ CB PG",
      evidence="KJ's wider list (\"you already know\", \"do the work\") left out: ordinary English"),
    P("I07", I, "\"This matters\" / \"Why X matters\"", "S2", X["KJ:anglo-weight-words"], "density",
      "Show the consequence instead of announcing importance", "KJ CB PG HP KH", min_doc=2),
    P("I08", I, "Performed insight (\"sit with that\", \"the real story here is\")", "S2",
      alt("CB:performed-insight", "CB:performed-insight:staged-discovery"), "fix", "State the insight", "CB"),
    P("I09", I, "Social call-to-action closer (\"This one's worth your time\", \"Thoughts?\")", "S1", X["CB:social-cta-closer"],
      "fix", "End on the content", "CB"),
    P("I10", I, "Vague declarative (\"The implications are significant\", \"The results speak for themselves\")", "S1",
      X["MS:S14"], "fix", "Say what the implication or result is", "MS:S14 HP KH",
      inject=NO_INVENT),
    P("I11", I, "Validation lines (\"you're not alone\", \"this one hits\")", "S2",
      alt("KJ:validation-tails", "KJ:unsolicited-validation"), "fix", "Cut, unless the reader asked for reassurance", "KJ"),
    P("I12", I, "Dev-blog boilerplate (\"it just works\", \"zero-config\", \"sane defaults\")", "S3", X["CB:dev-blog-boilerplate"],
      "density", "Say what the default is", "CB", min_doc=2, exempt=("docs",)),
    P("I13", I, "\"Poised to\" future hype", "S2",
      r"\b(?:is|are)\s+poised\s+to\s+(?:become|revolutioni[sz]e|transform|reshape|redefine|disrupt|dominate|change)\b|"
      r"\bset\s+to\s+(?:revolutioni[sz]e|transform|redefine|reshape)\b", "fix", "State what is planned and when", "CB KJ KH"),

    # ---------------------------------------------------------------- H 얼버무림
    P("H01", H, "Stacked hedges (\"could potentially\", \"may possibly\")", "S1", alt("CB:hedge-stack", "MS:S15"), "fix",
      "Keep exactly one hedge", "BL:9 CB MS:S15 KJ JP AD:24", evidence="hedge-stack fp 3/4",
      inject="Keep one hedge. Deleting both makes the claim stronger, and guard.py will fail",
      before="This could potentially reduce costs.", after="This could reduce costs."),
    P("H02", H, "Parenthetical hedge (\"(and increasingly, ...)\", \"(or more precisely ...)\")", "S2",
      X["CB:parenthetical-hedge"], "density", "Fold into the sentence or cut", "CB", min_doc=2),
    P("H03", H, "Same approximator on every number (about, roughly, around)", "S3", X["KJ:uniform-hedge-per-number"],
      "density", "Use exact numbers where you have them; leave one approximator where it is true", "KJ", min_doc=4,
      inject="Never replace an approximate number with an exact one you don't have"),

    # ---------------------------------------------------------------- A 출처
    P("A01", A, "Vague attribution (\"experts say\", \"studies show\")", "S1",
      alt("CB:vague-attribution", "MS:W6",
          r"\b(?:analysts|observers|critics|scientists|researchers)\s+(?:say|believe|argue|agree|note|have\s+(?:noted|cited))\b"),
      "ask", "Ask for the real source, or cut the claim", "BL:17 AD:5 TS:5 CB MS:W6 KJ:c5 HD:9 JP PG W",
      inject="Never invent a source, author, year or statistic", evidence="fp 1/0"),
    P("A02", A, "Vague population (\"most people\", \"we all know\")", "S2", X["MS:W8"], "density",
      "Name who, or cut", "MS:W8", min_doc=2),
    P("A03", A, "Notability padding (\"independent coverage\", \"active social media presence\")", "S2",
      r"\b(?:independent\s+coverage|(?:local|regional|national|international)\s+media\s+outlets|active\s+social\s+media\s+presence|"
      r"written\s+by\s+a\s+leading\s+expert|has\s+been\s+featured\s+in\s+(?:numerous|several|many|various)|"
      r"(?:strong|active|robust)\s+(?:digital|online|social\s+media)\s+presence|"
      r"(?:views|work|research|comments)\s+(?:have|has)\s+been\s+(?:cited|featured|quoted)\s+(?:in|by))\b", "fix",
      "Cite one real outlet or cut", "AD:2 TS:2 HD:9 W"),

    # ---------------------------------------------------------------- C 챗봇 흔적
    P("C01", C, "Chatbot artifact (\"I hope this helps\", \"Certainly!\", \"Great question!\")", "S1",
      r"\bI\s+hope\s+this\s+(?:helps|clarifies)\b|\bis\s+there\s+anything\s+else\s+I\s+can\b|"
      r"\bin\s+this\s+article,?\s+we\s+will\s+explore\b|\blet['’]?s\s+dive\s+in\b|"
      r"\bhere\s+is\s+(?:a|an|the)\s+(?:revised|rewritten|updated|polished|improved)\s+version\b|"
      r"\b(?:great|excellent|good)\s+(?:question|point)!|" + START + r"(?:Of\s+course|Absolutely|Certainly|Sure)!", "fix",
      "Delete", "BL:22 AD:20 TS:20 CB KJ MS:W4 JP W",
      evidence="chatbot fp 0/6 (machine only). 'feel free to reach out' and 'let me know if' moved to C08 (normal in email)"),
    P("C02", C, "Sycophancy (\"Great question\", \"You're absolutely right\")", "S1",
      alt("CB:sycophantic",
          r"\b(?:great|excellent|fantastic|wonderful)\s+(?:question|point|observation)\b|"
          r"\byou['’]re\s+(?:absolutely|completely|totally)\s+right\b|\bwhat\s+a\s+(?:great|fascinating|wonderful)\s+(?:question|idea)\b"),
      "fix", "Delete", "AD:22 TS:22 BL:22 CB KJ JP"),
    P("C03", C, "Knowledge-cutoff or source-availability disclaimer (\"As of my last update\", \"not widely documented\")", "S1",
      alt("CB:cutoff-disclaimer",
          r"\b(?:is|are|were|was)\s+not\s+(?:widely|extensively|publicly|well)\s+(?:documented|available|known)\b|"
          r"\bin\s+(?:the\s+)?(?:readily\s+)?available\s+sources\b|\bnot\s+(?:extensively|widely)\s+documented\b"), "fix",
      "Delete; if a date or a gap in the record matters, ask the writer", "BL:23 AD:21 TS:21 CB KJ JP"),
    P("C04", C, "Unfilled placeholder (\"[Your Name]\", \"[Insert ...]\")", "S1", alt("CB:ai-placeholder", "KJ:placeholder-residue"),
      "ask", "Ask the writer for the value", "CB KJ", scope="markup"),
    P("C05", C, "Citation markup leak (oaicite, turn0search1, [attached_file:1])", "S1",
      alt("CB:ai-citation-markup", "KJ:machine-reference-artifacts"), "fix", "Delete; ask for the real citation", "CB KJ HD",
      scope="raw"),
    P("C06", C, "AI tool URL parameter (utm_source=chatgpt.com)", "S1", X["CB:ai-utm-source"], "fix",
      "Remove the parameter, keep the link", "CB KJ", scope="raw"),
    P("C07", C, "Reasoning-chain residue (\"Let me think step by step\", \"Breaking this down\")", "S1",
      X["CB:reasoning-artifact"], "fix", "Delete", "CB KJ"),
    P("C08", C, "Assistant voice (\"I hope this email finds you well\", \"Feel free to reach out\")", "S2",
      alt("MS:W4", r"\bfeel\s+free\s+to\s+reach\s+out\b|\blet\s+me\s+know\s+if\s+you\s+(?:have|need|want)\b|\bhappy\s+to\s+help\b|"
          r"\bhope\s+(?:this|my)\s+(?:email|message|note|letter)\s+finds\s+you\s+well\b"),
      "fix", "Cut, or write the greeting you would actually use", "MS:W4 CB AD HD", exempt=("email", "cover-letter"),
      evidence="normal courtesy in real emails and letters, so those genres are exempt"),
    P("C09", C, "Acknowledgment loop (\"To answer your question\", \"You're asking about\")", "S2",
      r"\bto\s+answer\s+your\s+question\b|\b(?:you['’]ve|you\s+have)\s+asked\s+(?:about|me\s+to)\b|"
      r"\byou['’]re\s+asking\s+(?:about|whether|how|why)\b", "fix", "Delete and answer", "KJ CB"),
    P("C10", C, "Invisible characters (zero-width space, soft hyphen, direction marks)", "S1",
      INVISIBLE, "fix", "Remove", "CB MS:U1",
      scope="raw", evidence="normalization-flag fp 4/0; harmless to remove either way"),

    # ---------------------------------------------------------------- F 서식
    P("F01", F, "Bold everywhere", "S2", r"\*\*[^*\n]+\*\*|__[^_\n]+__", "format",
      "Keep at most one bold phrase per section, or none", "BL:19 AD:15 TS:15 CB HD MS:F5 JP KJ PG", min_doc=4, scope="raw",
      evidence="CB: more than 3 per text"),
    P("F02", F, "Inline-header list (\"- **Label:** text\")", "S2", X["KJ:inline-header-lists"], "format",
      "Write the items as sentences, or a plain list", "AD:16 TS:16 CB HD JP KJ", min_doc=3, scope="raw"),
    P("F03", F, "Title Case Headings", "S3", X["CB:title-case-header"], "format", "Sentence case for headings",
      "AD:17 TS:17 CB HD JP KJ MS:F7", min_doc=2, scope="heading", exempt=("paper",), evidence="fp 0/3"),
    P("F04", F, "Emoji in headings or as bullets", "S2", alt("CB:skill:emoji-in-headers", "MS:F2"), "format", "Remove",
      "AD:18 TS:18 CB HD MS:F2 KH JP KJ PG", min_doc=1, scope="raw", exempt=("social",)),
    P("F05", F, "Horizontal rules between sections", "S3", r"^[ \t]*(?:-{3,}|\*{3,}|_{3,})[ \t]*$", "format",
      "Remove; headings already separate sections", "HD KH", min_doc=3, scope="raw"),
    P("F06", F, "Hashtag stuffing (6 or more)", "S2", X["CB:hashtag-stuff"], "format", "Keep two or three", "CB",
      min_doc=6, scope="raw"),
    P("F07", F, "Markdown in a plain-text message (email, letter, post)", "S2", r"\*\*[^*\n]+\*\*|^#{1,6}\s", "format",
      "Remove the markup; it shows as literal symbols", "KJ CB", min_doc=1, scope="raw",
      exempt=("essay", "blog", "report", "paper", "docs")),
    P("F08", F, "Stock section headings (\"Key Takeaways\", \"Final Thoughts\", \"Why It Matters\")", "S3",
      r"^(?:Key\s+(?:Takeaways?|Points|Insights|Considerations)|Final\s+Thoughts|The\s+Bottom\s+Line|Why\s+(?:It|This)\s+Matters|"
      r"Conclusion|Overview|In\s+Summary|Summary|Wrapping\s+Up|Looking\s+Ahead|What['’]s\s+Next)\s*:?\s*$", "format",
      "Use headings that name this text's content", "CB JP", min_doc=2, scope="heading", exempt=FORMAL),

    # ---------------------------------------------------------------- P 문장부호
    P("P01", PU, "Em dash (any one)", "S1", r"—|―|\s–\s|\s--\s", "fix",
      "Remove it. Rewrite the sentence with a comma, a period or parentheses, or split it in two",
      "BL:8 AD:14 TS:14 CB HP KH MS:F1 PG HD JP KJ U",
      evidence="Writer's rule (2026-12-03): every em dash counts as an AI sign and is removed. "
      "This overrides the fp study (38/8, more em dashes in human docs). Dashes inside quotations stay",
      inject="Don't turn every dash into a colon. A colon in each spot is its own tell (KJ anti-em-dash displacement)"),

    # ---------------------------------------------------------------- V 말투
    P("V01", V, "Stock reaction (\"What surprised me most\", \"What struck me was\")", "S2", X["CB:emotional-flatline"],
      "density", "Say the surprising thing; let it carry the feeling", "CB KJ:c13", min_doc=2,
      inject="Don't invent a feeling the writer didn't report"),
    P("V02", V, "Lingering attention (\"I keep coming back to\", \"I can't stop thinking about\")", "S2",
      X["CB:lingering-attention"], "fix", "Say what the point is", "CB", evidence="fp 0/1"),
    P("V03", V, "Fake-casual props (*checks notes*, chef's kiss, *nods*)", "S1",
      alt("CB:fake-casual-prop", "CB:normalization-flag:roleplay"), "fix", "Remove", "CB HD", scope="markup",
      inject="Never add these to make text sound human"),
    P("V04", V, "False agency (\"the data tells us\", \"the market rewards\", \"mistakes were made\")", "S2",
      r"\bthe\s+(?:decision|consensus|realization|understanding|answer|solution|pattern|shift)\s+(?:emerges?|emerged|arises?|arose)\b|"
      r"\bthe\s+(?:culture|conversation|narrative|momentum|market|industry)\s+(?:shifts?|shifted|rewards?|rewarded|punishes|demands?)\b|"
      r"\bthe\s+data\s+(?:tells?|told|shows?|showed|says?|reveals?)\s+us\b|\bmistakes\s+were\s+made\b|\blives\s+or\s+dies\b",
      "density", "Name who decided or did it, if the text says", "MS:S10 KJ HP KH PG", min_doc=2, inject=NO_INVENT),
    P("V05", V, "Performed refusal or candor (\"I could tell you X, but\", \"this is where I'm supposed to say\")", "S2",
      X["KJ:performed-refusal"], "fix", "Just say it", "KJ CB"),
    P("V06", V, "\"hits different\"", "S2", r"\bhits?\s+different(?:ly)?\b", "fix", "Say how it affected you",
      "CB KJ"),

    # ---------------------------------------------------------------- X 군말
    P("X01", XF, "Filler (\"It is important to note that\", \"It's worth noting\")", "S1",
      r"\bit\s+is\s+(?:important|worth|crucial|essential|interesting)\s+to\s+(?:note|mention|remember|highlight|emphasi[sz]e)\b|"
      r"\bit['’]s\s+(?:important|worth|crucial|interesting)\s+to\s+(?:note|mention|remember|highlight)\b|"
      r"\bit\s+(?:should|must)\s+be\s+noted\b|\bit\s+is\s+worth\s+noting\b|\bit['’]s\s+worth\s+noting\b|"
      r"\bit\s+goes\s+without\s+saying\b|\bneedless\s+to\s+say\b|\bthe\s+fact\s+of\s+the\s+matter\s+is\b|\bthe\s+reality\s+is\s+that\b",
      "fix", "Delete the frame and keep what follows", "AD:23 TS:23 CB HP KH JP KJ MS:W2 U",
      evidence="filler fp 9/44: separates (doc lift 3.57)", before="It is important to note that the survey was voluntary.",
      after="The survey was voluntary."),
    P("X02", XF, "Soft filler (\"in terms of\", \"when it comes to\", \"at the end of the day\")", "S3",
      r"\bin\s+terms\s+of\b|\bat\s+the\s+end\s+of\s+the\s+day\b|\bwhen\s+it\s+comes\s+to\b|\ball\s+things\s+considered\b|"
      r"\bfor\s+all\s+intents\s+and\s+purposes\b", "density", "Cut or say it directly", "CB HP KH JP MS:W3 U", min_doc=2),
    P("X03", XF, "Reader steering (\"Here's what's interesting\", \"What's fascinating is\")", "S2",
      r"\bhere['’]s\s+(?:what['’]s|where\s+it\s+gets|the\s+(?:interesting|fascinating|surprising|exciting)\s+(?:part|bit))\b|"
      r"\bwhat['’]s\s+(?:interesting|fascinating|striking|remarkable|notable)\s+(?:is|here)\b|\binterestingly\s+enough\b|"
      r"\bthis\s+is\s+where\s+(?:it|things)\s+get\s+interesting\b|"
      r"\bhere['’]s\s+what\s+(?:caught\s+my\s+eye|stood\s+out|struck\s+me|surprised\s+me)\b", "fix", "Delete the frame",
      "CB HP KH PG"),
    P("X04", XF, "Vague endorsement (\"worth exploring\", \"worth a look\")", "S3",
      r"\b(?:well\s+)?worth\s+(?:exploring|considering|a\s+look|checking\s+out|keeping\s+an\s+eye\s+on|watching|reading)\b", "density",
      "Say why", "CB", min_doc=2),
    P("X05", XF, "Boilerplate phrases (\"the intersection of\", \"long-term success\")", "S3",
      r"\bthe\s+(?:intersection|integration)\s+of\b|\b(?:long-term|sustainable)\s+(?:growth|sustainability|success|value)\b|"
      r"\buser\s+engagement\b|\bcommunity-driven\b|\bemerging\s+(?:sector|space|category|industry)\b|"
      r"\bthe\s+broader\s+(?:landscape|ecosystem|context)\b", "density", "Name the specific thing", "CB KH", min_doc=3),
]


def _apply_full_merge():
    """2026-12-04 다시 합치기: catalog_full.py 의 WIDEN 은 기존 패턴에 갈래를 더하고, NEW 는 같은 묶음 끝에 넣는다."""
    from catalog_full import NEW, WIDEN
    by = {p["id"]: p for p in PATTERNS}
    for pid, extra, src in WIDEN:
        p = by[pid]
        p["regex"] = "(?:%s)|(?:%s)" % (_bare(p["regex"]), extra)
        p["src"] = p["src"] + " " + src + "(+)"
    for q in NEW:
        last = max(i for i, p in enumerate(PATTERNS) if p["group"] == q["group"])
        PATTERNS.insert(last + 1, q)
    # branches of source regexes that the first merge dropped (source_regex.UNION, found by the branch check)
    from source_regex import UNION
    by = {p["id"]: p for p in PATTERNS}
    added = {}
    for pid, key, rx in UNION:
        if pid == "S46":            # S46 is built from these rows in catalog_full
            continue
        p = by[pid]
        p["regex"] = "(?:%s)|(?:%s)" % (_bare(p["regex"]), rx)
        added.setdefault(pid, []).append(key)
    for pid, keys in added.items():
        by[pid]["src"] += " " + " ".join(sorted(set(k + "(u)" for k in keys)))


_apply_full_merge()


def _apply_2026():
    """2026-12-06 갱신: catalog_2026.py (2026년 출처: Graphite, Wikipedia, Liao, Chang 등). 적용 방식은 catalog_full 과 같다."""
    from catalog_2026 import DEMOTE, NEW, RETUNE, WIDEN
    by = {p["id"]: p for p in PATTERNS}
    for pid, md, mp, why in RETUNE:          # 사람 글 오탐 때문에 기준을 올린 패턴
        by[pid]["min_doc"], by[pid]["min_para"] = md, mp
        by[pid]["evidence"] = (by[pid]["evidence"] + "; " if by[pid]["evidence"] != "observed" else "") + why
    for pid, branch, to in DEMOTE:          # 사람 글에 흔한 갈래를 fix 패턴에서 빼서 몰림 패턴(to)으로 옮긴다
        p = by[pid]
        assert p["regex"].count(branch) == 1, (pid, branch)
        if ("|" + branch) in p["regex"]:
            p["regex"] = p["regex"].replace("|" + branch, "", 1)
        else:
            p["regex"] = p["regex"].replace(branch + "|", "", 1)
        if "(some branches -> %s)" % to not in p["src"]:
            p["src"] = p["src"].rstrip() + " (some branches -> %s)" % to
    for pid, extra, src in WIDEN:
        p = by[pid]
        p["regex"] = "(?:%s)|(?:%s)" % (_bare(p["regex"]), extra)
        p["src"] = p["src"] + " " + src + "(26)"
    for q in NEW:
        last = max(i for i, p in enumerate(PATTERNS) if p["group"] == q["group"])
        PATTERNS.insert(last + 1, q)


_apply_2026()

# 정규식으로는 못 찾고 읽어야 아는 것. 진단 뒤에 이 목록으로 한 번 훑는다.
JUDGMENT = [
    ("J01", "Synonym cycling", "The same thing gets a new name each time (the city, the metropolis, the urban center). Pick one name.",
     "AD:11 TS:11 CB HD JP KJ MS PG"),
    ("J02", "False range", "\"From X to Y\" where X and Y are not on one scale (from small startups to global brands).",
     "AD:12 TS:12 CB JP KJ"),
    ("J03", "Every sentence the same length and shape", "Read three sentences aloud. If they share one cadence, vary them.",
     "AD TS HP KH JP MS PG CB"),
    ("J04", "Every paragraph ends on a punchline", "Closing kicker in each paragraph. Keep at most one.", "HP KH KJ"),
    ("J05", "Uniform paragraph shape", "Every paragraph is topic sentence, three supports, takeaway. Break the mold where content allows.",
     "MS JP KJ AD"),
    ("J06", "Heading repeated in the first sentence", "The first line restates the heading. Start with new information.",
     "BL:24 AD:29 TS:29 CB KJ"),
    ("J07", "Re-explaining what the reader knows", "Background the reader already has. Cut.", "BL:26"),
    ("J08", "Writing about the document", "\"This essay will explore\". Talk about the subject, not the essay.", "BL:25 MS:S8"),
    ("J09", "Portability test", "Could this paragraph appear unchanged in a different essay on a different topic? Then it says nothing specific. Ask the writer.",
     "PG KJ MS"),
    ("J10", "Canonical or chimera detail", "A detail that sounds retrieved, not seen (the smell of old books), or a proper noun that blends two real ones. Ask whether it is true.",
     "KJ"),
    ("J11", "Instrumentless precision", "Exact figures nobody could have measured (exactly 47 minutes of focus). Ask for the source.",
     "KJ MS"),
    ("J12", "Too balanced, too positive", "Every point gets a counterpoint and everything ends well. Let the writer's real opinion stand.",
     "JP AD:soul TS:soul"),
    ("J13", "Passive voice hiding a known actor", "\"The decision was made\" when the text knows who made it. Name them.",
     "BL:11 AD:13 HP KH MS PG"),
    ("J14", "Mannered prose", "A metaphor stands in for a plain claim. Say the claim.", "CB KJ KH"),
    ("J15", "Invented labels", "A coined term (\"the clarity gap\") that is never defined. Define it or drop it.", "CB"),
    ("J16", "Scheduled humility beat", "A dutiful \"I'm still learning\" in every section. Keep one if true.", "KJ"),
    ("J17", "Format does not follow content", "Bullets for an argument, headers over two-sentence sections, a list with the bullets filed off.",
     "MS PG KJ CB"),
    ("J18", "Deltas without a baseline", "\"Up 40%\" with no from-what. Ask for the baseline.", "KH KJ"),
    ("J19", "Numbers that don't add up", "Parts that do not sum to the stated total. Check, don't fix silently.", "KH"),
    ("J20", "Citation integrity", "Links that don't resolve, invalid DOIs, a pile of sources for one plain claim.", "HD KJ"),
    ("J21", "Over-correction", "After editing, prose that is flat, voiceless and evenly paced (scrubbed slop). Restore the writer's quirks.",
     "MS KJ CB"),
    ("J22", "Register drift", "One section casual, the next formal. Keep the writer's register throughout.", "KJ"),
    # 2026-12-06: GPTZero 가 글쓴이 보고서에서 짚은 네 가지와 2026년 자료
    ("J23", "Every claim qualified", "Most claims carry a condition, doubt or 'should be treated as' disclaimer the "
     "data do not call for. Keep real limits, once.", "UG LI CH W GR"),
    ("J24", "Number then its gloss", "Each number is followed by a sentence saying what it means. Join them or trust "
     "the reader.", "UG CY TY"),
    ("J25", "A remedy for every limitation", "Limits listed evenly, each with 'a larger sample would' or 'future work "
     "could'. Keep the ones that matter, most important first.", "UG W CH"),
    ("J26", "No rough edges", "No aside, contraction, question, fragment or writer-only detail anywhere. Ask for a real "
     "detail; never add errors.", "UG GR R CY"),
]

# J 점검표는 먼저 훑는 짧은 목록이다. 원본 규칙 226개 전체는 references/judgment-rules.md (JR 번호) 에 있고,
# 아래는 J 하나가 어느 JR 규칙들의 요약인지 이름으로 잇는다 (JR 번호는 다시 만들 때 바뀔 수 있어 이름으로 찾는다).
J_TO_RULES = {
    "J01": ["Synonym cycling"], "J02": ["False ranges"], "J03": ["Every sentence the same length"],
    "J04": ["Every paragraph or section ends on a neat takeaway", "One-line closers"],
    "J05": ["Uniform paragraph length and shape", "One job per paragraph"],
    "J06": ["Heading restated in the first line"], "J07": ["Re-explaining what the reader knows"],
    "J08": ["Writing about the document"], "J09": ["Portability test"],
    "J10": ["Canonical detail", "Chimera proper noun"], "J11": ["Instrumentless precision"],
    "J12": ["Too balanced", "Too Positive"], "J13": ["Passive voice"], "J14": ["Mannered prose"],
    "J15": ["Invented labels"], "J16": ["Scheduled humility beat"],
    "J17": ["Bullets where prose belongs", "Headers over stub sections", "De-bulleted list"],
    "J18": ["Deltas without comparative baselines"], "J19": ["Component figures that do not sum"],
    "J20": ["Citation defects"], "J21": ["Scrubbed slop"], "J22": ["Register discontinuity"],
    "J23": ["Ungrounded qualification", "Corrective disclaimer"], "J24": ["Number followed by its own gloss"],
    "J25": ["Limitations listed evenly"], "J26": ["No rough edges"],
}


def judgment_links():
    """J 번호 -> JR 번호 목록. judgment-rules.json 이 없거나 이름이 안 맞으면 빈 목록."""
    path = os.path.join(HERE, "..", "references", "judgment-rules.json")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        rules = json.load(f)["rules"]
    out = {}
    for jid, names in J_TO_RULES.items():
        out[jid] = [r["id"] for n in names for r in rules if r["name"].lower().startswith(n.lower())]
    return out


def compiled():
    out = []
    for p in PATTERNS:
        q = dict(p)
        q["_re"] = re.compile(p["regex"], re.I | re.M)
        out.append(q)
    return out


def check():
    ids = [p["id"] for p in PATTERNS]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    bad = []
    for p in PATTERNS:
        try:
            re.compile(p["regex"], re.I | re.M)
        except re.error as e:
            bad.append("%s: %s" % (p["id"], e))
        if p["action"] in ("density", "keep") and not (p["min_doc"] or p["min_para"]):
            bad.append("%s: density/keep without a threshold" % p["id"])
        if p["action"] not in ("fix", "density", "keep", "format", "ask"):
            bad.append("%s: unknown action %s" % (p["id"], p["action"]))
    return dup, bad


def dump():
    ref = os.path.join(HERE, "..", "references")
    os.makedirs(ref, exist_ok=True)
    with open(os.path.join(ref, "patterns.json"), "w", encoding="utf-8") as f:
        json.dump(PATTERNS, f, ensure_ascii=False, indent=1)
    act = {"fix": "바로 고침", "density": "몰리면 고침", "keep": "심하게 몰릴 때만", "format": "서식 정리", "ask": "질문"}
    lines = ["# 패턴 목록 (2층, 영어)", "",
             "`scripts/catalog.py`에서 자동으로 만든 문서다. 고칠 때는 그 파일을 고치고 `python catalog.py --dump`를 돌린다.", "",
             "출처 약자는 catalog.py 머리말과 NOTICE.md 에 있다. 약자 뒤의 번호는 그 목록 안의 번호다.",
             "근거 칸의 'fp a/b'는 avoid-ai-writing 오탐 평가에서 사람 글 377편 중 a편, 기계 글 517편 중 b편에 걸렸다는 뜻이다.", "",
             "기준 칸의 '문서 3, 문단 2'는 문서 전체에 3번 이상이거나 한 문단에 2번 이상이면 몰린 것으로 본다는 뜻이다. "
             "800단어보다 긴 글에서는 '문서' 기준을 길이에 비례해 늘린다 (diagnose.py 길이 보정). '길이 보정 없음'이 붙은 "
             "패턴은 이미 긴 사람 글로 문턱을 정해서 늘리지 않는다.", ""]
    group = None
    for p in PATTERNS:
        if p["group"] != group:
            group = p["group"]
            lines += ["", "## " + group, "", "| 번호 | 이름 | 심각도 | 처리 | 기준 | 고치는 방법 | 근거 | 출처 |",
                      "|---|---|---|---|---|---|---|---|"]
        crit = ", ".join(x for x in ("문서 %d" % p["min_doc"] if p["min_doc"] else "",
                                     "문단 %d" % p["min_para"] if p["min_para"] else "",
                                     "길이 보정 없음" if p.get("len_scale") is False else "") if x) or "1"
        fix = p["fix"] + (". e.g. %s → %s" % (p["before"], p["after"]) if p["before"] else "")
        if p["inject"]:
            fix += " 주의: " + p["inject"]
        if p["exempt"]:
            fix += " (제외 장르: %s)" % ", ".join(p["exempt"])
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            p["id"], p["name"].replace("|", "/"), p["sev"], act[p["action"]], crit, fix.replace("|", "/"), p["evidence"], p["src"]))
    links = judgment_links()
    lines += ["", "## J 읽어야 아는 것 (정규식 없음, 먼저 훑는 요약)", "",
              "진단 스크립트가 못 찾는다. 아래 %d개는 자주 나오는 것만 줄인 요약이다. 원본 규칙 전체(JR 번호)는 " % len(JUDGMENT) +
              "`references/judgment-rules.md`에 있고, 진단 뒤에 그 파일을 처음부터 끝까지 읽는다.", "",
              "| 번호 | 이름 | 확인 방법 | 전체 규칙 | 출처 |", "|---|---|---|---|---|"]
    for jid, name, test, src in JUDGMENT:
        lines.append("| %s | %s | %s | %s | %s |" % (jid, name, test, ", ".join(links.get(jid, [])) or "-", src))
    with open(os.path.join(ref, "pattern-catalog.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    return len(PATTERNS)


if __name__ == "__main__":
    dup, bad = check()
    for d in dup:
        print("duplicate id: " + d)
    for b in bad:
        print("problem: " + b)
    if "--dump" in sys.argv and not dup and not bad:
        print("wrote %d patterns and %d judgment checks to references/" % (dump(), len(JUDGMENT)))
    elif not dup and not bad:
        groups = {}
        for p in PATTERNS:
            groups[p["group"][0]] = groups.get(p["group"][0], 0) + 1
        print("%d patterns, no problems: %s" % (len(PATTERNS), ", ".join("%s %d" % kv for kv in groups.items())))
    sys.exit(1 if (dup or bad) else 0)
