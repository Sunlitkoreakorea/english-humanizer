# 출처와 라이선스

이 스킬의 패턴 목록(`scripts/catalog.py`, `references/pattern-catalog.md`), 낱말 목록(`references/lexicon.json`), 지표 문턱(`scripts/measure.py`)은 아래 공개 프로젝트 12개를 읽고 대조해 합쳤다 (2026-12-03). 저장소의 스크립트와 훅은 하나도 실행하지 않았고 파일을 글로만 읽었다. 각 패턴이 어디서 왔는지는 목록의 "출처" 칸에 약자로 적었다.

| 약자 | 프로젝트 | 저작권 표시 (LICENSE 원문) | 주소 |
|---|---|---|---|
| BL | blader/humanizer | Copyright (c) 2025 Siqi Chen | https://github.com/blader/humanizer |
| AD | adelaidasofia/humanizer | Copyright (c) 2025 Siqi Chen (blader 의 LICENSE 그대로) | https://github.com/adelaidasofia/humanizer |
| TS | tseltze/ai_humanizer | Copyright (c) 2025 Siqi Chen (blader 2.5.1 사본) | https://github.com/tseltze/ai_humanizer |
| HP | hardikpandya/stop-slop | Copyright (c) 2025 Hardik Pandya | https://github.com/hardikpandya/stop-slop |
| KH | kenhuangus/stop-slop | Copyright (c) 2025 Hardik Pandya (원본 LICENSE 그대로) | https://github.com/kenhuangus/stop-slop |
| MS | misbahsy/anti-ai-slop | Copyright (c) 2026 anti-ai-slop contributors | https://github.com/misbahsy/anti-ai-slop |
| KJ | kjmagnan1s/anti-slop | Copyright (c) 2026 Kevin Magnan | https://github.com/kjmagnan1s/anti-slop |
| CB | conorbronsdon/avoid-ai-writing | Copyright (c) 2026 Conor Bronsdon | https://github.com/conorbronsdon/avoid-ai-writing |
| SP | sam-paech/slop-forensics | MIT | https://github.com/sam-paech/slop-forensics |
| PG | petergyang/no-ai-slop | Copyright (c) 2026 Peter Yang | https://github.com/petergyang/no-ai-slop |
| JP | jpeggdev/humanize-writing | Copyright (c) 2025 jpeggdev | https://github.com/jpeggdev/humanize-writing |
| HD | haidrrrry/humanize-ai-writing | Copyright (c) 2025 haidrrrry | https://github.com/haidrrrry/humanize-ai-writing |

모두 MIT 라이선스다. 다음은 원본 자료를 그대로 옮긴 것이라 위 저작권 표시와 아래 허가 문구를 함께 둔다.

- `scripts/ported_regex.py`: CB `detector/patterns.js`, MS slopcheck 규칙, KJ 규칙의 정규식 95개. JS 정규식을 Python 으로 옮겼고, CB 의 224개 부분 정규식은 원본 시험 문자열 2,374개로 JS 와 Python 의 일치 위치가 같은지 대조했다 (모두 같음). CB chatbot 규칙의 결함 하나("Certainly!" 뒤의 `\b` 때문에 "Certainly! Here"를 못 잡음)만 고쳤다.
- `references/lexicon.json`: 12개 목록의 낱말을 합쳐 두 목록 이상이 꼽은 것을 남겼다. SP 의 구(phrase)는 말뭉치에서 잰 것이라 한 목록만 꼽아도 남겼다.
- `tests/source_examples.json`: 원본들이 든 나쁜 예문 766개 (각 200자 이하). 시험에만 쓴다. KJ 와 HD 는 일부 예문이 Wikipedia "Signs of AI writing"에서 왔다고 밝힌다. 그 부분은 CC BY-SA 4.0 이다.

MIT 라이선스 본문 (12개 공통):

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

그 밖의 근거 (라이선스 대상 아님, 인용):

| 약자 | 자료 |
|---|---|
| W | Wikipedia: Signs of AI writing (WikiProject AI Cleanup 안내서) |
| R | Reinhart 외, PNAS 2025 / van Nuenen, arXiv 2026 (자세한 내용은 `references/research-basis.md`) |
| U | 글쓴이 본인 규칙 (doc-review-cycle `style_check.py` 의 EN_RULES) |
