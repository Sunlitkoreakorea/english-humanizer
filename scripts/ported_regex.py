#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""공개 도구에서 옮겨 온 정규식 (데이터). catalog.py 가 가져다 쓴다.

CB  conorbronsdon/avoid-ai-writing detector/patterns.js (MIT). JS 정규식을 Python 으로 옮긴 뒤 2,374개 문자열로
    JS 와 Python 의 일치 위치가 같은지 대조했다 (224개 모두 같음). chatbot 의 "!\b" 결함만 고쳤다.
MS  misbahsy/anti-ai-slop slopcheck (MIT).
KJ  kjmagnan1s/anti-slop (MIT).
원본 스크립트는 실행하지 않았다. 문자열만 읽어 옮겼다. 저작권 표시는 NOTICE.md.
"""

PORTED = {
    'CB:negative-parallelism:reveal':
        "(?:\\b(?:is|are|was|were)(?:n['\\u2019]t|\\s+not)|\\b(?:it|this|that|they|he|she|we|you)['\\u2019](?:s|re)\\s+not)\\s+(?:just|merely|simply)\\s+(?=\\S)[^,;:.!?\\n\\u2014\\u2013]{1,80}?(?:\\s*[,;:]|\\s*[\\u2014\\u2013]|\\s+--)\\s*(?:it|this|that|they)(?:['\\u2019](?:s|re)|\\s+(?:is|are|was|were))\\b",
    'CB:negative-parallelism:contrast':
        "(?:(?:\\b(?:is|are|was|were)(?:n['\\u2019]t|\\s+not)|\\b(?:it|this|that|they|he|she|we|you)['\\u2019](?:s|re)\\s+not)\\s+(?!(?:just|merely|simply)\\s+[^\\s,;:.!?\\u2014\\u2013])(?=\\S)[^,;:.!?\\n\\u2014\\u2013]{1,80}?(?:\\s*[,;:]|\\s*[\\u2014\\u2013]|\\s+--)\\s*(?:it|this|that|they)(?:['\\u2019](?:s|re)|\\s+(?:is|are|was|were))\\b)|(?:(?:\\b(?:is|are|was|were)(?:n['\\u2019]t|\\s+not)|\\b(?:it|this|that|they|he|she|we|you)['\\u2019](?:s|re)\\s+not)\\s+(?:just|merely|simply)\\s+(?=\\S)[^,;:.!?\\n\\u2014\\u2013]{1,80}?[.!]\\s+(?:it|this|that|they)(?:['\\u2019](?:s|re)|\\s+(?:is|are|was|were))\\b)",
    'CB:negative-parallelism:minimizer':
        "(?:\\brather\\s+than\\s+(?:merely|simply|just)\\b)|(?:(?:\\b(?:is|are|was|were)(?:n['\\u2019]t|\\s+not)|\\b(?:it|this|that|they|he|she|we|you)['\\u2019](?:s|re)\\s+not)\\s+simply\\b(?![\\s-]+(?:connected|typed|supported|transitive|transitively|ordered|closed|normal|solvable|laced|reducible|graded|periodic|generated|convergent)\\b)(?=[^,;:.!?\\u2014\\u2013]{0,160}?\\w)(?!(?:[^.!?;:\\r\\n]|\\.(?=[a-z0-9])|(?:(?<=\\bu\\.s\\.c)|(?<=\\bu\\.s)|(?<=\\bu\\.k)|(?<=\\be\\.g)|(?<=\\bi\\.e)|(?<=\\betc)|(?<=\\bvs)|(?<=\\bv)|(?<=\\bsec)|(?<=\\bsecs)|(?<=\\bart)|(?<=\\bno)|(?<=\\bnos)|(?<=\\bcf)|(?<=\\binc)|(?<=\\bltd)|(?<=\\bco)|(?<=\\bcorp)|(?<=\\bmr)|(?<=\\bmrs)|(?<=\\bms)|(?<=\\bdr)|(?<=\\bprof)|(?<=\\bst)|(?<=\\bch)|(?<=\\bpara)|(?<=\\bfig)|(?<=\\bal)|(?<=\\bapprox)|(?<=\\bdept)|(?<=\\bed)|(?<=\\beds)|(?<=\\bvol)|(?<=\\bpp)|(?<=\\bp))\\.|(?<=\\d):(?=\\d)|(?:\\r\\n|\\r|\\n)(?![ \\t]*(?:\\r\\n|\\r|\\n))){0,160}(?:\\b(?:but|nor|though|yet)\\b|;|[,\\u2014\\u2013]\\s*rather\\b(?!\\s+than\\b))))",
    'CB:negation-chain':
        '(?m-i:(?:^|(?<=[.!?]\\s)|(?<=\\n)|(?<=[:\\u2013\\u2014]\\s))No\\s+(?!matter\\b|one\\b|doubt\\b|longer\\b|way\\b|less\\b|more\\b|such\\b|other\\b|means\\b)[a-z\'’-]+(?:\\s+(?!(?:in|on|at|of|to|for|with|from|by|is|are|was|were|be|been|being|will|would|can|could|should|shall|may|might|must|have|has|had|do|does|did)\\b)[a-z\'’-]+)?(?:\\s*,\\s*(?:and\\s+|or\\s+|just\\s+)?no\\s+(?!matter\\b|one\\b|doubt\\b|longer\\b|way\\b|less\\b|more\\b|such\\b|other\\b|means\\b)[a-z\'’-]+(?:\\s+(?!(?:in|on|at|of|to|for|with|from|by|is|are|was|were|be|been|being|will|would|can|could|should|shall|may|might|must|have|has|had|do|does|did)\\b)[a-z\'’-]+)?){2,})|(?:\\b(?:did\\s+not|didn[\'\\u2019]t)\\s+[a-z]+[^,.;!?\\n]{0,20},\\s*(?:did\\s+not|didn[\'\\u2019]t)\\s+[a-z]+)|(?:\\b(?:do\\s+not|don[\'\\u2019]t)\\s+(?:just\\s+)?(?P<nc_verb>\\w+)\\s+it\\b[^.!?\\n]{0,60}[.!?;:,][\\s\'"\\u201d\\u2019]*(?:just\\s+)?(?P=nc_verb)\\s+it\\b)',
    'CB:false-concession':
        '(?:\\bwhile\\s+[^,;:.!?\\n]{1,60}?\\s+is\\s+impressive\\b[^,;:.!?\\n]{0,80}?[,;:]\\s*[^,;:.!?\\n]{0,80}?(?:remains?\\s+a\\s+challenge|(?:is|are)\\s+still\\s+an?\\s+open\\s+questions?|there\\s+(?:is|are)\\s+still\\s+work\\s+to\\s+do|remains?\\s+unanswered)\\b)|(?:\\balthough\\s+[^,;:.!?\\n]{1,60}?\\s+has\\s+made\\s+strides\\b[^,;:.!?\\n]{0,80}?[,;:]\\s*[^,;:.!?\\n]{0,80}?(?:remains?\\s+a\\s+challenge|(?:is|are)\\s+still\\s+an?\\s+open\\s+questions?|there\\s+(?:is|are)\\s+still\\s+work\\s+to\\s+do|remains?\\s+unanswered)\\b)',
    'CB:template-phrase':
        "(?:\\ban?\\s+(?:meaningful|significant|major|crucial|important|big|huge|bold|giant|monumental|pivotal|critical|key|vital|massive|tremendous|substantial|decisive|landmark|historic|exciting|transformative)\\s+step\\s+(?:towards?|forward)\\b)|(?:\\bwhether\\s+you'?re\\s+\\w+\\s+or\\s+\\w+)|(?:\\bi\\s+recently\\s+had\\s+the\\s+pleasure\\s+of\\b)",
    'CB:significance-inflation':
        '(?:\\bmarking\\s+a\\s+(?:pivotal|significant|important)\\s+moment\\b)|(?:\\ba\\s+watershed\\s+moment\\s+for\\b)|(?:\\b(?:moment|milestone|chapter|era|turning\\s+point|watershed|inflection\\s+point|leap|role|new\\s+phase)\\s+in\\s+the\\s+evolution\\s+of\\b)|(?:\\ba\\s+(?:pivotal|defining)\\s+moment\\s+in\\b)',
    'CB:formulaic-opener':
        '(?:\\bin\\s+the\\s+(?:rapidly\\s+|ever-?\\s*)?(?:evolving|changing|expanding|growing|shifting)\\s+(?:world|landscape|realm|space|field|domain|era)\\s+of\\b)|(?:\\bin\\s+(?:an?|the)\\s+(?:digital\\s+)?age\\s+(?:where|of)\\b)|(?:\\bas\\s+(?:we|the\\s+world|society|industries?)\\s+(?:continue|move|navigate|enter)\\s+(?:to\\s+)?(?:evolve|forward|into|through)\\b)|(?:\\bhas\\s+emerged\\s+as\\s+(?:a|the|one\\s+of)\\s+(?:leading|key|major|critical|essential|fundamental|pivotal|prominent|dominant|important)\\s+\\w+)|(?:\\bhas\\s+become\\s+increasingly\\s+(?:important|critical|popular|relevant|prominent|essential)\\b)',
    'CB:speculative-opener':
        '\\b(?:imagine|picture|envision)(?:\\s*,[^,\\n]{1,30},)?\\s+a\\s+(?:world|future|reality)\\s+(?:where|in\\s+which)\\b',
    'CB:launch-intro':
        "(?-i:(?:^|(?<=[.!?]\\s)|(?<=\\n))Meet\\s+[A-Z][\\w'-]{1,29}\\s*,\\s*(?:your\\s+new\\s+(?:favorite|go-to)\\b|the\\s+new\\s+(?:home\\s+of\\b|way\\s+to\\b|standard\\s+(?:in|for)\\b|(?:standard|way|home)(?=\\s*(?:[.!?,;:\\u2013\\u2014]|$)))))|(?-i:(?:^|(?<=[.!?]\\s)|(?<=\\n))[Tt]hink\\s+[A-Z][\\w'-]{1,29}\\s+meets\\s+[A-Z][\\w'-]{1,29}\\b)",
    'CB:crowd-contrast':
        '(?:\\bwhile\\s+(?:everyone\\s+else|the\\s+(?:industry|market|competition)|others)\\s+(?:was|were|is|are)\\s+still\\s+(?:busy\\s+)?(?:(?:debat|deliberat|hesitat|theoriz|philosophiz|pontificat|speculat|argu)ing|(?:dither|bicker)ing)\\b)|(?:\\bwhile\\s+(?:everyone\\s+else|the\\s+(?:industry|market|competition)|others)\\s+(?:was\\s+|were\\s+)?(?:busy\\s+)?(?:writing|wrote)\\s+think-?\\s?pieces\\b)|(?:\\bwhile\\s+(?:everyone\\s+else|the\\s+(?:industry|market|competition)|others)\\s+(?:was\\s+|were\\s+|is\\s+|are\\s+)?(?:still\\s+)?play(?:ed|ing|s)?\\s+catch[-\\s]?up\\b)',
    'CB:fake-casual-prop':
        "(?:\\*\\s?(?:checks\\s+notes|chef['\\u2019]s\\s+kiss|mic\\s+drop|takes\\s+a\\s+deep\\s+breath|sips\\s+(?:coffee|tea)|nervous\\s+laughter)\\s?\\*)|(?:\\(\\s?(?:yes|no)\\s?,\\s?(?:really|seriously)\\s?\\))",
    'CB:parenthetical-hedge':
        '(?:\\(\\s*(?:and\\s+)?(?:increasingly|notably|importantly|crucially|interestingly|perhaps)[,]?\\s+[^)]{3,60}\\))|(?:\\(\\s*or\\s+more\\s+(?:precisely|accurately|specifically)[,]?\\s+[^)]{3,60}\\))|(?:\\(\\s*though\\s+to\\s+be\\s+fair[,]?\\s+[^)]{3,60}\\))|(?:\\(\\s*at\\s+least\\s+(?:in\\s+)?(?:theory|principle|part)[,]?\\s+[^)]{0,60}\\))',
    'CB:title-case-header':
        '(?m-i:^(?:#{1,6}[ \\t]+)?([A-Z][a-z]+(?:[ \\t]+(?:[A-Z][a-z]+|A|I|[A-Z]{2,}|and|or|of|the|in|for|to|a|an))+[ \\t]+[A-Z][a-z]+)[ \\t]*$)',
    'CB:hedge-stack':
        '(?:\\b(?:could|may|might)\\s+(?:(?!not\\b|never\\b|hardly\\b|scarcely\\b|barely\\b)\\w+\\s+)?(?:potentially|eventually|ultimately|possibly|conceivably)\\b)|(?:\\b(?:potentially|eventually|ultimately)\\s+(?:could|may|might)\\b)',
    'CB:future-narrative':
        '(?:\\b(?:may|could|will|is\\s+(?:poised|set)\\s+to)\\s+become\\s+(?:one\\s+of\\s+)?(?:the\\s+)?(?:most\\s+)?\\w+\\s+(?:narratives?|stories|developments?|trends?|movements?|chapters?|themes?|forces?)\\b)|(?:\\bone\\s+of\\s+the\\s+most\\s+important\\s+(?:narratives?|stories|trends?|themes?)\\s+of\\s+the\\s+(?:next|coming)\\s+\\w+\\b)',
    'CB:social-cta-closer':
        "(?:\\bthis\\s+one['’]?s?\\s+(?:is\\s+)?(?:well\\s+|totally\\s+|absolutely\\s+|definitely\\s+|really\\s+|truly\\s+|easily\\s+|more\\s+than\\s+)?worth\\s+(?:your\\s+time|the\\s+read|a\\s+read|every\\s+(?:minute|second)|reading|watching|a\\s+listen|a\\s+watch|a\\s+look|it)\\b)|(?:\\bthis\\s+one['’]?s?\\s+(?:is\\s+)?a\\s+must[-\\s]?(?:read|watch|listen|see)\\b)|(?:\\b(?:highly|strongly|can['’]?t|cannot)\\s+recommend\\w*\\s+(?:giving\\s+)?(?:this|it)\\s+(?:one\\s+)?a\\s+(?:read|listen|watch|look|go)\\b)|(?:\\bdo\\s+yourself\\s+a\\s+favou?r\\s+and\\s+(?:read|watch|check\\s+out)\\s+(?:this|it)\\b)|(?:\\byou\\s+(?:really\\s+)?(?:won['’]?t|do\\s*n['’]?t|will\\s+not|do\\s+not)\\s+want\\s+to\\s+miss\\s+this(?:\\s+one)?(?=\\s*(?:[:.!\\n]|$)))|(?m:(?:^|(?<=[,.!?:\\n])|(?<=[,.!?:\\n]\\s{1})|(?<=[,.!?:\\n]\\s{2})|(?<=[,.!?:\\n]\\s{3})|(?<=[,.!?:\\n]\\s{4}))(?:you\\s+can\\s+)?thank\\s+me\\s+later\\b)|(?m:(?:^|(?<=[.!?:\\n])|(?<=[.!?:\\n]\\s{1})|(?<=[.!?:\\n]\\s{2})|(?<=[.!?:\\n]\\s{3})|(?<=[.!?:\\n]\\s{4}))save\\s+this\\s+(?:one\\s+)?for\\s+later\\b)|(?:\\bbookmark\\s+this(?:\\s+(?:one|post|thread))?(?=\\s*(?:[:.!\\n]|$)))|(?:\\bdo\\s*n['’]?t\\s+sleep\\s+on\\s+this\\b)|(?:\\btrust\\s+me,?\\s+(?:on\\s+this|you['’]?ll)\\b)",
    'CB:performed-insight':
        '(?:\\bsit(?:s|ting)?\\s+with\\s+(?:that|this)(?=\\s*(?:[.!?,;:)\\u2013\\u2014\\u2019"\']|for\\s+a\\s+(?:moment|minute|second|beat)\\b|$))(?:\\s+for\\s+a\\s+(?:moment|minute|second|beat))?)|(?:\\bsit(?:s|ting)?\\s+with\\s+(?:the|your)\\s+(?:discomfort|tension|uncertainty|ambiguity|grief|unease)\\b)|(?:\\b(?:that|this|it|which)(?:[\'\\u2019]s|\\s+(?:is|was))\\s+not\\s+nothing\\b)|(?:\\byou\\s+already\\s+know\\s+the\\s+answer\\b)|(?:\\b(?:do\\s+not|don[\'\\u2019]t)\\s+(?:have\\s+to\\s+)?take\\s+my\\s+word\\s+for\\s+it\\b)|(?-i:(?:^|(?<=[.!?]\\s)|(?<=\\n))Turns\\s+out\\b)|(?:(?:[\'\\u2019]s|\\b(?:is|was|are|were))\\s+the\\s+(?:whole|entire)\\s+(?:point|game|ballgame|trick|pitch|idea|play|business\\s+model|value\\s+proposition)\\b)|(?:\\b(?:that|this)(?:[\'\\u2019]s|\\s+(?:is|was))\\s+the\\s+part\\s+(?:that|I|you|we|nobody|no\\s+one|most\\s+people)\\b)|(?:\\bthe\\s+only\\s+[\\w\'\\u2019-]+\\s+that\\s+(?:matters|counts)\\b)|(?:\\b(?:that|this)(?:[\'\\u2019]s|\\s+(?:is|was))\\s+why\\s+[^.!?\\n]{0,60}\\s+mattered\\b)',
    'CB:performed-insight:staged-discovery':
        '(?:\\b(?:turned|turns|turning)\\s+out\\s+to\\s+be\\s+the\\s+(?:least|most)\\s+(?:interesting|important|surprising|revealing|valuable|useful)\\s+(?:part|thing|piece|bit)\\b)|(?:\\bthe\\s+real\\s+story\\s+(?:here\\s+)?(?:is|was)\\b(?=\\s+(?:the|that|how|why|what)\\b))',
    'CB:trailing-significance-participle':
        ",(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)(?:highlighting|underscoring|underlining|emphasi[sz]ing|reflecting|showcasing|symboli[sz]ing|signall?ing|showing|demonstrating|illustrating|providing(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)evidence(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)of)(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)(?!(?:on|upon|about|that|how|whether|what|why|when|where|no|little|any|not)\\b)(?:[^\\s,;:.!?()\\u2014\\u2013]+(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)){0,5}?(?:commitment|importance|significance|influence|legacy|role|appeal|dedication)(?![\\w'\\u2019-])(?!(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)(?!(?:and|or|nor|of|for|in|on|at|as|to|by|from|with|while|when|whether|even|across|under|over|during|through|so|because|since)\\b)[a-z])",
    'CB:less-more-reframe':
        '\\bless\\s{1,3}(?:like\\s{1,3}[^,.;:!?\\n]{1,40}?,?\\s{1,3}(?:and|but)\\s{1,3}more\\s{1,3}like|about\\s{1,3}[^,.;:!?\\n]{1,40}?,?\\s{1,3}(?:and|but)\\s{1,3}more\\s{1,3}about|as\\s{1,3}[^,.;:!?\\n]{1,40}?,?\\s{1,3}(?:and|but)\\s{1,3}more\\s{1,3}as)\\b',
    'CB:dev-blog-boilerplate':
        '(?:\\bit\\s+just\\s+works\\b(?!\\s+out\\b(?![-\\s‐‑–]+of[-\\s‐‑–]+the[-\\s‐‑–]+box\\b)))|(?:\\bzero[-\\s]config(?:uration)?\\b)|(?:\\bsane\\s+defaults\\b)|(?:\\b(?:hold|fit|fits|holds)\\s+in\\s+your\\s+head\\b)',
    'CB:tradeoff-free-promise':
        "\\bwithout\\s+(?:sacrificing|compromising)\\s+(?:on\\s+)?(?:(?:the|its|your|their|our|any)\\s+)?(?:quality|performance|security|flexibility|speed|control|accuracy|reliability)(?![\\w'\\u2019-])(?!(?:[ \\t]+|[ \\t]*(?:\\r\\n|\\r|\\n)[ \\t]*)(?!(?:and|or|nor|of|for|in|on|at|as|to|by|from|with|while|when|whether|even|across|under|over|during|through|so|because|since)\\b)[a-z])",
    'CB:cutoff-disclaimer':
        "(?:\\bas\\s+of\\s+my\\s+last\\s+update\\b)|(?:\\bas\\s+of\\s+my\\s+(?:knowledge\\s+)?(?:cut-?off|last\\s+training)\\b)|(?:\\bi\\s+don'?t\\s+have\\s+access\\s+to\\s+real-?time\\s+(?:data|information)\\b)|(?:\\bbased\\s+on\\s+available\\s+information\\b)|(?:\\bas\\s+an?\\s+(?:ai|artificial\\s+intelligence|large\\s+language|ai\\s+language)\\s+(?:language\\s+)?model\\b)|(?:\\bi\\s+(?:am|'m)\\s+an?\\s+(?:ai|artificial\\s+intelligence|large\\s+language)\\s+(?:assistant|model)?\\b)|(?:\\bi\\s+cannot\\s+(?:provide|give|offer)\\s+(?:legal|medical|financial|professional)\\s+advice\\b)|(?:\\bmy\\s+training\\s+data\\s+(?:only\\s+)?(?:goes\\s+up\\s+to|extends\\s+to|ends\\s+(?:in|at))\\b)",
    'CB:ai-placeholder':
        '(?:\\[(?:Your|Insert|Add|Enter|Describe|Specify|Choose|Pick)[^\\]\\n]{1,80}\\])|(?:\\[(?:Recipient|Sender|Topic|Subject|Salutation|Closing|Position|Department|Project Name|Company Name|Date)(?:\\s+[^\\]\\n]{0,60})?\\])|(?-i:\\[(?:INSERT|FILL\\s+IN|ADD|TODO|TBD|PLACEHOLDER)[^\\]\\n]{0,80}\\])|(?-i:\\b(?:19|20)\\d{2}-XX-XX\\b)|(?-i:\\bXX/XX/(?:19|20)\\d{2}\\b)|(?:<!--\\s*(?:add|fill\\s+in|insert|todo|placeholder)[^>]{0,120}-->)',
    'CB:ai-citation-markup':
        '(?:\\bcite(?:turn|news|search|navigation)\\d+(?:search|turn|news|navigation)\\d+)|(?:contentReference\\s*\\[oaicite:[^\\]]+\\]\\s*\\{[^}]*\\})|(?:\\boai_citation\\b)|(?:\\[attached_file:\\d+\\])|(?:\\bgrok_card\\b)',
    'CB:ai-utm-source':
        '(?:[?&]utm_source=(?:chatgpt|openai|copilot|claude|grok|gemini|perplexity)(?:\\.com|\\.ai)?\\b)|(?:[?&]referrer=(?:chatgpt|copilot|grok|claude|gemini|perplexity)\\.(?:com|ai)\\b)',
    'CB:chatbot':
        "(?:\\bi\\s+hope\\s+this\\s+helps\\b)|(?:\\bcertainly!)|(?:\\babsolutely!)|(?:\\bgreat\\s+question!)|(?:\\bexcellent\\s+point!)|(?:\\bfeel\\s+free\\s+to\\s+reach\\s+out\\b)|(?:\\blet\\s+me\\s+know\\s+if\\s+you\\s+need\\s+anything\\b)|(?:\\bin\\s+this\\s+article,?\\s+we\\s+will\\s+explore\\b)|(?:\\blet'?s\\s+dive\\s+in!?\\b)",
    'CB:sycophantic':
        "(?:\\byou'?re\\s+absolutely\\s+right\\b)|(?:\\bthat'?s\\s+a\\s+really\\s+insightful\\b)|(?:\\bthat'?s\\s+a\\s+great\\s+question\\b)|(?:\\bexcellent\\s+question\\b)",
    'CB:reasoning-artifact':
        "(?:\\blet\\s+me\\s+think\\s+step\\s+by\\s+step\\b)|(?:\\bbreaking\\s+this\\s+down\\b)|(?:\\bto\\s+approach\\s+this\\s+systematically\\b)|(?:\\bhere'?s\\s+my\\s+thought\\s+process\\b)|(?:\\bfirst,?\\s+let'?s\\s+consider\\b)|(?:\\bworking\\s+through\\s+this\\s+logically\\b)",
    'CB:lets-construction':
        "(?:\\blet'?s\\s+explore\\b)|(?:\\blet'?s\\s+take\\s+a\\s+look\\b)|(?:\\blet'?s\\s+break\\s+this\\s+down\\b)|(?:\\blet'?s\\s+examine\\b)|(?:\\blet'?s\\s+(?:consider|discuss|delve|unpack|walk\\s+through)\\b)",
    'CB:filler':
        "(?:\\bit\\s+is\\s+important\\s+to\\s+note\\s+that\\b)|(?:\\bin\\s+terms\\s+of\\b)|(?:\\bthe\\s+reality\\s+is\\s+that\\b)|(?:\\bit'?s\\s+important\\s+to\\s+note\\s+that\\b)",
    'CB:generic-conclusion':
        '(?:\\bthe\\s+future\\s+looks\\s+bright\\b)|(?:\\bonly\\s+time\\s+will\\s+tell\\b)|(?:\\bone\\s+thing\\s+is\\s+certain\\b)|(?:\\bas\\s+we\\s+move\\s+forward\\b)',
    'CB:transition':
        "(?:\\bmoreover\\b)|(?:\\bfurthermore\\b)|(?:\\badditionally\\b)|(?:\\bin\\s+today'?s\\b)|(?:\\bin\\s+an\\s+era\\s+where\\b)|(?:\\bit'?s\\s+worth\\s+noting\\s+that\\b)|(?:\\bnotably\\b)|(?:\\bin\\s+conclusion\\b)|(?:\\bin\\s+summary\\b)|(?:\\bto\\s+summarize\\b)|(?:\\bwhen\\s+it\\s+comes\\s+to\\b)|(?:\\bat\\s+the\\s+end\\s+of\\s+the\\s+day\\b)|(?:\\bthat\\s+(?:being\\s+)?said\\b)",
    'CB:vague-attribution':
        '(?:\\bexperts\\s+(?:believe|say|suggest|agree)\\b)|(?:\\bstudies\\s+(?:show|suggest|indicate)\\b)|(?:\\bresearch\\s+(?:shows|suggests|indicates)\\b)|(?:\\bindustry\\s+leaders\\s+(?:agree|believe|say)\\b)',
    'CB:hollow-intensifier':
        "(?:\\bgenuine(?:ly)?\\b)|(?:\\btruly\\b)|(?:\\bquite\\s+frankly\\b)|(?:\\bto\\s+be\\s+honest\\b)|(?:\\blet'?s\\s+be\\s+clear\\b)",
    'CB:emotional-flatline':
        '(?:\\bwhat\\s+surprised\\s+me\\s+most\\b)|(?:\\bi\\s+was\\s+fascinated\\s+to\\b)|(?:\\bwhat\\s+struck\\s+me\\s+was\\b)|(?:\\bi\\s+was\\s+excited\\s+to\\s+learn\\b)|(?:\\bthe\\s+most\\s+interesting\\s+(?:part|thing|aspect|piece)\\b)|(?m:^[ \\t]*interesting\\s+(?:part|thing|aspect|piece)(?:\\s+of\\s+(?:the\\s+)?\\w+)?\\s*:)',
    'CB:lingering-attention':
        "(?:\\b(?:the|that|this)\\s+(?:one\\s+)?(?:line|quote|bit|part|idea|point|framing|comment|thing)\\s+(?:that\\s+)?i\\s+keep\\s+(?:coming\\s+back\\s+to|thinking\\s+about)\\b)|(?:\\bi\\s+can'?t\\s+stop\\s+thinking\\s+about\\b)|(?:\\bstill\\s+thinking\\s+about\\s+(?:this|that)\\s+one\\b)|(?:\\b(?:been|be)\\s+rattling\\s+around\\s+(?:in\\s+)?my\\s+(?:head|brain)\\b)|(?:\\bi'?ve\\s+been\\s+chewing\\s+on\\s+(?:this|that)\\b)",
    'CB:novelty-inflation':
        "(?:\\bthe\\s+failure\\s+mode\\s+nobody'?s?\\s+naming\\b)|(?:\\ba\\s+problem\\s+nobody\\s+talks\\s+about\\b)|(?:\\bthe\\s+insight\\s+everyone'?s?\\s+missing\\b)|(?:\\bwhat\\s+nobody\\s+tells\\s+you\\b)",
    'CB:real-actual-inflation':
        '\\b(?:real|actual|genuine|true)\\s+(?:on-?chain\\s+)?(?:tokenomics|economics|utility|adoption|sustainability|impact|revenue|fundamentals|demand|value|innovation|traction)\\b',
    'CB:confidence-calibration':
        '(?:\\binterestingly\\b)|(?:\\bsurprisingly\\b)|(?:\\bimportantly\\b)|(?:\\bsignificantly\\b)|(?:\\bcertainly\\b)|(?:\\bundoubtedly\\b)|(?:\\bwithout\\s+a\\s+doubt\\b)',
    'CB:normalization-flag:zero-width':
        '(?<=[A-Za-z])[\\u200B-\\u200D\\u2060\\uFEFF]+(?=[A-Za-z])',
    'CB:normalization-flag:roleplay':
        '(?<!\\*)\\*(?=(?:nods|sighs|laughs|smiles|frowns|shrugs|grins|winks|chuckles|gasps|pauses|thinks|wonders|whispers|shouts|gestures|raises|leans|turns|looks|glances|smirks|blinks|nodding|sighing|laughing|smiling|thinking|gesturing)\\b)[^*\\n]{1,80}?\\*(?!\\*)',
    'CB:skill:emoji-in-headers':
        '(?m:^[ \\t]{0,3}#{1,6}[ \\t][^\\n]*?[\\U0001F300-\\U0001FAFF\\u2600-\\u27BF])',
    'CB:rhetorical-question':
        "(?:\\bbut\\s+what\\s+does\\s+this\\s+mean\\s+for\\b)|(?:\\bso\\s+why\\s+should\\s+you\\s+care\\b)|(?:\\bwhat'?s\\s+next\\?\\s*)",
    'CB:tier2:deeply':
        '\\bdeeply\\s+(?:integrated|committed|rooted|personal|human|flawed|resonant|transformative|interconnected|ingrained|embedded|meaningful)\\b',
    'CB:hashtag-stuff':
        '(?:^|\\W)#(\\w[\\w-]*)',
    'CB:em-dash':
        '(?m:—|(?<=\\s)--(?=\\s|$)|(?:^|(?<=\\s))--(?=\\s))',
    'MS:S1':
        "(?m)(?:\\b(?:it|this|that|the\\s+\\w+)\\s+(?:is|was)n['’]?t\\s+(?:about\\s+)?[^.?!,;]{1,60}[,.]\\s*(?:it|that|this)['’]?s\\b)|(?:\\bnot\\s+(?:just|only|merely|simply)\\s+[^.?!;]{1,60}\\bbut\\b)|(?:\\bthe\\s+(?:question|problem|issue|answer|point|challenge|real\\s+\\w+)\\s+(?:is|was)n['’]?t\\b)|(?:\\bnot\\s+because\\s+[^.?!;]{1,60}[.,]\\s*because\\b)|(?:\\bit\\s+(?:feels|seems|looks|sounds)\\s+like\\s+[^.?!;]{1,60}[.,]\\s*(?:it['’]?s\\s+)?actually\\b)|(?:\\bstops?\\s+being\\s+[^.?!;]{1,40}\\s+and\\s+starts?\\s+being\\b)|(?:\\bdoesn['’]?t\\s+mean\\s+[^.?!;]{1,60}[,.]\\s*(?:it|but)\\b)|(?:^\\s*(?:it|that|this)\\s+(?:is|was)\\s+not\\s+[^.?!;]{1,60}[.]\\s*(?:it|that|this)\\s+(?:is|was)\\b)",
    'MS:S2':
        "(?:\\bhere['’]?s\\s+(?:the\\s+thing|what|why|how|the\\s+problem|the\\s+deal|the\\s+kicker|the\\s+catch)\\b)|(?:\\blet\\s+me\\s+be\\s+(?:clear|honest|blunt)\\b)|(?:\\bi['’]?(?:ll|m going to)\\s+be\\s+honest\\b)|(?:\\bthe\\s+uncomfortable\\s+truth\\b)|(?:\\bcan\\s+we\\s+talk\\s+about\\b)|(?:\\bit\\s+turns\\s+out\\s+that\\b)|(?:\\blook,\\s)|(?:\\bi['’]?ll\\s+say\\s+it\\s+again\\b)",
    'MS:S3':
        "(?:\\bwhat\\s+(?:most|nobody|no\\s+one|everyone)\\s+(?:people\\s+)?(?:gets?\\s+wrong|misses|tells\\s+you|doesn['’]?t\\s+tell)\\b)|(?:\\b(?:the\\s+part|the\\s+thing|the\\s+bit)\\s+(?:that\\s+)?(?:most\\s+people\\s+|everyone\\s+|nobody\\s+)?(?:skips?|misses|gets?\\s+wrong)\\b)|(?:\\bhere['’]?s\\s+what\\s+nobody\\s+tells\\s+you\\b)|(?:\\bmost\\s+people\\s+(?:think|believe|assume)\\s+[^.?!;]{1,60}\\.\\s*(?:they['’]?re\\s+wrong|but\\b))|(?:\\bthe\\s+dirty\\s+(?:little\\s+)?secret\\b)|(?:\\b(?:problem|issue|question|truth)\\s+(?:that\\s+)?(?:most|many|everyone|nearly\\s+every)\\s+\\w+\\s+(?:have|has|face|faces|share)\\s+and\\s+(?:few|nobody|no\\s+one|almost\\s+nobody)\\b)|(?:\\band\\s+(?:few|nobody|no\\s+one|almost\\s+nobody)\\s+(?:write|writes|talk|talks|admit|admits|say|says)\\s+about\\b)",
    'MS:S4':
        "(?:\\bthink\\s+about\\s+it[:.])|(?:\\bplot\\s+twist[:.])|(?:\\bspoiler(?:\\s+alert)?[:.])|(?:\\bhint[:.])|(?:\\bhere['’]?s\\s+what\\s+i\\s+mean[:.])|(?:\\bsound\\s+familiar\\?)|(?:\\band\\s+that['’]?s\\s+okay\\b)|(?:\\bthe\\s+answer\\s+(?:may|might|will)\\s+surprise\\s+you\\b)",
    'MS:S5':
        '\\b(?:the\\s+)?(?:best|worst|hard|real|tricky|catch|kicker|problem|twist|trick|detail|result|upshot|takeaway)\\s*(?:part|thing|bit)?\\s*:\\s+[a-z]',
    'MS:S6':
        ',\\s+(?:highlighting|underscoring|reflecting|showcasing|demonstrating|signaling|marking|cementing|solidifying|reinforcing|illustrating|emphasizing|showing)\\s+(?:the|a|an|its|their|his|her|how|why|that)\\b',
    'MS:S7':
        '(?:\\b(?:stands?|serves?)\\s+as\\s+a\\s+testament\\b)|(?:\\bmarks?\\s+a\\s+(?:pivotal|defining|watershed|turning)\\s+(?:moment|point)\\b)|(?:\\b(?:underscores?|highlights?|reflects?)\\s+(?:the|its|their)\\s+(?:importance|significance|commitment|dedication)\\b)|(?:\\bsolidif(?:y|ies|ying)\\s+(?:its|their|his|her)\\s+position\\b)|(?:\\bcannot\\s+be\\s+overstated\\b)|(?:\\bmore\\s+important\\s+than\\s+(?:ever|it\\s+sounds|you\\s+think)\\b)|(?:\\bthis\\s+(?:is\\s+)?(?:matters|distinction\\s+matters|part\\s+matters)\\b)',
    'MS:S8':
        "(?:\\bthe\\s+key\\s+(?:point|thing|insight|takeaway)\\s+(?:here\\s+)?is\\b)|(?:\\bas\\s+you\\s+can\\s+see\\b)|(?:\\bin\\s+other\\s+words\\b)|(?:\\bthat\\s+last\\s+(?:part|bit|point|sentence)\\s+(?:matters|is\\s+(?:the\\s+)?(?:key|important|crucial)|deserves))|(?:\\bwhat\\s+this\\s+means\\s+is\\b)|(?:\\bthe\\s+rest\\s+of\\s+this\\s+(?:essay|article|post|piece)\\b)|(?:\\bin\\s+this\\s+section\\b)|(?:\\bas\\s+we['’]?ll\\s+see\\b)|(?:\\blet\\s+me\\s+walk\\s+you\\s+through\\b)",
    'MS:S10':
        '(?:\\bthe\\s+(?:decision|consensus|realization|understanding|answer|solution|pattern|shift)\\s+(?:emerges?|emerged|arises?|arose)\\b)|(?:\\bthe\\s+(?:culture|conversation|narrative|momentum|market|industry)\\s+(?:shifts?|shifted|moves?|moved|rewards?|demands?)\\b)|(?:\\bthe\\s+data\\s+(?:tells?|shows?|says?|reveals?)\\s+us\\b)|(?:\\ba\\s+\\w+\\s+becomes?\\s+a\\s+\\w+\\b)|(?:\\bmistakes\\s+were\\s+made\\b)',
    'MS:S11':
        "(?m)(?:\\bthat['’]?s\\s+it\\.\\s*that['’]?s\\s+(?:the|it)\\b)|(?:\\bperiod\\.\\s*$)|(?:\\bfull\\s+stop\\.)|(?:\\.\\s+and\\s+\\w+\\.\\s+and\\s+\\w+\\.)|(?:\\bno\\s+more\\.\\s*no\\s+less\\b)",
    'MS:S12':
        "(?m)(?:\\bthe\\s+future\\s+(?:isn['’]?t|is\\s+not)\\s+coming\\b)|(?:\\bis\\s+already\\s+here\\.?\\s*$)|(?:\\bthat['’]?s\\s+the\\s+(?:whole|real)\\s+(?:point|game|story|thing)\\b)|(?:\\bwelcome\\s+to\\s+the\\s+(?:new|future)\\b)|(?:\\bthe\\s+rest\\s+is\\s+(?:just\\s+)?(?:details|noise|commentary)\\b)|(?:\\bwe['’]?re\\s+(?:all\\s+)?just\\s+getting\\s+started\\b)|(?:\\bthe\\s+only\\s+question\\s+(?:left\\s+)?is\\b)",
    'MS:S13':
        '(?m)(?:^[ \\t]*(?:in\\s+conclusion|to\\s+conclude|in\\s+summary|to\\s+summarize|to\\s+sum\\s+up|all\\s+in\\s+all|wrapping\\s+up|to\\s+wrap\\s+up)\\b)|(?:^[ \\t]*(?:so|and\\s+so)\\s+there\\s+you\\s+have\\s+it\\b)|(?:^[ \\t]*the\\s+takeaway\\s*[:—-])',
    'MS:S14':
        '(?:\\bthe\\s+(?:implications?|consequences?|stakes?|reasons?|effects?|ramifications?)\\s+(?:are|is)\\s+(?:significant|structural|real|high|clear|profound|serious|enormous|obvious)\\b)|(?:\\bthis\\s+is\\s+the\\s+(?:deepest|hardest|biggest|real)\\s+(?:problem|issue|challenge)\\b)|(?:\\bthe\\s+results?\\s+speaks?\\s+for\\s+(?:itself|themselves)\\b)|(?:\\bthis\\s+is\\s+what\\s+\\w+\\s+(?:actually\\s+)?looks\\s+like\\b)',
    'MS:S15':
        '(?:\\b(?:might|may|could|can)\\s+(?:potentially|possibly|perhaps|arguably)\\b)|(?:\\bit\\s+(?:could|might|may)\\s+be\\s+(?:argued|said|suggested)\\s+that\\b)|(?:\\b(?:some|many)\\s+would\\s+(?:argue|say|suggest)\\s+that\\s+(?:perhaps|maybe)\\b)|(?:\\btends?\\s+to\\s+(?:generally|often|usually|typically)\\b)',
    'MS:S16':
        "(?:\\b(?:that|this|it|\\w+)\\s+(?:is|was|'s)\\s+(?:only\\s+)?half\\s+(?:the|of)\\s+\\w+\\.\\s*the\\s+other\\s+half\\b)|(?:\\bthe\\s+other\\s+half\\s+(?:is|was)\\b)|(?:\\bthat(?:'s|\\s+is)\\s+(?:only\\s+)?(?:half|part)\\s+(?:the|of)\\s+(?:story|picture|answer|battle|equation)\\b)|(?:\\b(?:is|are)\\s+two\\s+sides\\s+of\\s+the\\s+same\\s+coin\\b)|(?:\\bthere\\s+(?:is|are)\\s+(?:another|a\\s+second)\\s+(?:piece|half|side)\\s+to\\s+(?:this|it|the\\s+story)\\b)",
    'MS:S17':
        "(?m)(?:\\b(?:will|would)\\s+not\\s+(?:do|suffice|cut\\s+it)(?=[.,;:!?)\\s]*$|[.,;:!?]))|(?:\\b(?:won't|wouldn't)\\s+(?:do|suffice|cut\\s+it)(?=[.,;:!?)\\s]*$|[.,;:!?]))|(?:\\b(?:is|are|was|were|proves?|proved)\\s+(?:insufficient|inadequate|found\\s+wanting)\\b)|(?:\\bleaves?\\s+(?:much|something)\\s+to\\s+be\\s+desired\\b)|(?:\\bis\\s+not\\s+up\\s+to\\s+the\\s+task\\b)|(?:\\bfalls?\\s+short\\s+of\\s+the\\s+mark\\b)",
    'MS:F2':
        '(?m)(?:^\\s{0,3}#{1,6}\\s+.*[✨🚀🔥💡🎯📊✅⭐🌟👇🔑⚡🧠🎉📈🛠️🧵📌])|(?:^[ \\t]*[-*]\\s+[✨🚀🔥💡🎯📊✅⭐🌟⚡🧠🎉📈])',
    'MS:F3':
        '(?-i:(?:\\b[a-z]+,\\s+[a-z]+,\\s+and\\s+[a-z]+\\b(?=[.;]))|(?:\\b(?:faster|better|cheaper|smarter|simpler),\\s+[a-z]+,\\s+and\\s+[a-z]+\\b))',
    'MS:F4':
        '\\b(?:powerful|innovative|comprehensive|sophisticated|advanced|dynamic|exciting|amazing|incredible|stunning|beautiful)\\s+(?:and\\s+)?(?:powerful|innovative|comprehensive|sophisticated|advanced|dynamic|intuitive|scalable|flexible|modern|robust)\\b',
    'MS:W4':
        "(?<![\\w-])(?:just\\s+wanted\\s+to\\s+reach\\s+out|hope\\s+you\\s+are\\s+doing\\s+well|hope\\s+you['’]re\\s+doing\\s+well|thrilled\\s+to\\s+announce|based\\s+on\\s+my\\s+training|i\\s+would\\s+be\\s+happy\\s+to|i['’]ve\\s+gone\\s+ahead\\s+and|excited\\s+to\\s+announce|here['’]s\\s+what\\s+i\\s+found|as\\s+a\\s+language\\s+model|excellent\\s+question|please\\s+let\\s+me\\s+know|delighted\\s+to\\s+share|i\\s+hope\\s+this\\s+helps|don['’]t\\s+hesitate\\s+to|i\\s+understand\\s+that|excited\\s+to\\s+share|hope\\s+this\\s+helps|hope\\s+that\\s+helps|i['’]d\\s+be\\s+happy\\s+to|certainly!\\s+here|i\\s+cannot\\s+browse|great\\s+question|let\\s+me\\s+know\\s+if|happy\\s+to\\s+help|feel\\s+free\\s+to|as\\s+requested|you['’]re\\s+right|great\\s+point|sure\\s+thing|as\\s+an\\s+ai)(?![\\w-])",
    'MS:W6':
        '(?<![\\w-])(?:studies\\s+consistently\\s+find|industry\\s+reports\\s+suggest|it\\s+is\\s+widely\\s+believed|according\\s+to\\s+experts|it\\s+is\\s+believed\\s+that|studies\\s+have\\s+shown|research\\s+indicates|widely\\s+regarded\\s+as|research\\s+suggests|evidence\\s+suggests|some\\s+would\\s+argue|reports\\s+indicate|research\\s+shows|experts\\s+agree|data\\s+suggests|studies\\s+show|many\\s+believe|surveys\\s+show|experts\\s+say|many\\s+argue)(?![\\w-])',
    'MS:W8':
        "(?<![\\w-])(?:you\\s+have\\s+probably\\s+seen|you['’]ve\\s+probably\\s+seen|nobody\\s+talks\\s+about|as\\s+we\\s+all\\s+know|everyone\\s+knows|most\\s+companies|most\\s+people|we\\s+all\\s+know)(?![\\w-])",
    'MS:D1':
        '(?:\\brather\\s+than\\b)|(?:\\binstead\\s+of\\b)|(?:\\bas\\s+opposed\\s+to\\b)|(?:\\bin\\s+place\\s+of\\b)|(?:\\bin\\s+contrast\\s+to\\b)|(?:\\bas\\s+distinct\\s+from\\b)',
    'MS:D2':
        '[^.!?\\n]{8,120}\\?(?=\\s+[A-Z])',
    'KJ:binary-contrast':
        "\\bnot\\s+because\\b[^.?!]{1,80}[.?!]\\s*because\\b|\\b(?:it|this|that)(?:['’]s\\s+not|\\s+is\\s+not|\\s+isn['’]t)\\s+(?:just\\s+)?[^.?!,;]{1,60}[,;.]\\s*(?:it|this|that)['’]?s\\b|\\bnot\\s+just\\s+(?:a\\s+|an\\s+)?[^.?!,;]{1,40},\\s*(?:it|this|that)['’]s\\b|\\bisn['’]t\\s+[^.?!,;]{1,60}[.;]\\s*(?:it|that|this)['’]s\\b|\\b(?:wasn|weren)['’]t\\s+[^.?!,;]{1,60}[.;]\\s*(?:it|they)\\s+(?:was|were)\\b|\\bisn['’]t\\s+the\\s+(?:problem|issue|point)\\.\\s*[^.?!]{1,40}\\s+is\\.|\\bthe\\s+(?:answer|question)\\s+isn['’]t\\b|\\bit\\s+(?:feels|seems|looks)\\s+like\\b[^.?!]{1,80}[.?!]\\s*it['’]s\\s+actually\\b|\\bstops?\\s+being\\b[^.?!]{1,60}\\band\\s+starts?\\s+being\\b|\\bdoesn['’]t\\s+mean\\b[^.?!]{1,60}\\bbut\\s+actually\\b|\\bis\\s+about\\b[^.?!]{1,60}\\bbut\\s+not\\b|\\bnot\\s+just\\b[^.?!]{1,60}\\bbut\\s+also\\b|\\bmore\\s+than\\s+just\\b|\\bgoes\\s+beyond\\b|\\bless\\s+\\w+(?:\\s+\\w+)?[,.]\\s+more\\s+\\w+",
    'KJ:tailing-negation':
        ',\\s+no\\s+[a-z]+ing\\s*(?:[.!]|$)',
    'KJ:false-agency':
        '\\bthe\\s+(?:decision|consensus|answer)\\s+emerges?\\b|\\bthe\\s+culture\\s+shifts?\\b|\\bthe\\s+data\\s+tells?\\s+us\\b|\\bthe\\s+market\\s+rewards?\\b|\\bthe\\s+\\w+\\s+becomes\\s+a\\s+fix\\b|\\blives\\s+or\\s+dies\\b',
    'KJ:negative-listing':
        '\\bnot\\s+(?:even\\s+)?an?\\s+[^.?!]{1,40}[.?!…]+\\s*not\\s+(?:even\\s+)?an?\\s+',
    'KJ:rhetorical-setups':
        "(?m)(?:^|[.!?]\\s+)what\\s+if\\b[^.?!\\n]{0,80}\\?|\\bhere['’]?s\\s+what\\s+I\\s+mean:|\\bthink\\s+about\\s+it:|\\band\\s+that['’]?s\\s+okay\\b",
    'KJ:faux-insight':
        "\\bwhat\\s+(?:most\\s+people|nobody|no\\s+one|everyone)\\s+(?:gets?\\s+wrong|misses|tells\\s+you)\\b|\\bthe\\s+part\\s+everyone\\s+misses\\b|\\bhere['’]?s\\s+what\\s+nobody\\s+tells\\s+you\\b",
    'KJ:colon-reveal':
        '\\bthe\\s+(?:answer|result|lesson)\\s*:\\s+(?-i:[a-z])',
    'KJ:wh-openers':
        '(?m)(?:^|[.!?]\\s+)what\\s+(?:makes|made)\\s+[^.?!\\n]{1,40}?\\s+is\\b',
    'KJ:validation-tails':
        '\\b(?:so|which\\s+is\\s+why)\\s+this(?:\\s+one)?\\s+(?:lands|hits(?:\\s+different)?|tracks|resonates|hit\\s+home|stings|is\\s+real)\\b|\\bthis\\s+one\\s+hit\\s+me\\b',
    'KJ:acknowledgment-loops':
        '\\bto\\s+answer\\s+your\\s+question\\b|\\bthe\\s+question\\s+of\\s+whether\\b',
    'KJ:reasoning-chain':
        "(?m)\\blet\\s+me\\s+think\\s+step\\s+by\\s+step\\b|\\bbreaking\\s+this\\s+down\\b|(?:^|[.!?]\\s+)step\\s+1:|\\bhere['’]?s\\s+my\\s+thought\\s+process\\b",
    'KJ:signposting':
        "\\blet['’]s\\s+(?:dive\\s+in(?:to)?|explore)\\b|\\bhere['’]?s\\s+what\\s+you\\s+need\\s+to\\s+know\\b|\\bwithout\\s+further\\s+ado\\b",
    'KJ:inline-header-lists':
        '(?m)^[ \\t]*(?:[-*+]|\\d+[.)])[ \\t]+\\*\\*[^*\\n]+\\*\\*',
    'KJ:concession-reflex':
        '\\bto\\s+be\\s+fair\\b[^.?!]{0,120}[.?!]\\s*that\\s+said\\b',
    'KJ:machine-reference-artifacts':
        'oaicite|turn\\d+search\\d+|\\[cite:\\s*\\d+(?:\\s*,\\s*\\d+)*\\]|grok_card|utm_source=chatgpt\\.com',
    'KJ:placeholder-residue':
        '\\[(?:insert[^\\]\\n]{0,40}|company|name|client|product)\\]|\\bthis\\s+section\\s+would\\b',
    'KJ:anglo-weight-words':
        "\\bthis\\s+matters\\b|\\bwhy\\s+\\w+(?:\\s+\\w+)?\\s+matters\\b|\\bmatters\\s+most\\b|\\bjust\\s+as\\s+important\\b|\\bdecisions\\s+compound\\b|\\bsend\\s+the\\s+signal\\b|\\bdo\\s+the\\s+work\\b|\\bthe\\s+pull\\s+of\\b|\\bbuilt\\s+different\\b|\\bthat['’]s\\s+the\\s+number\\s+I\\s+care\\s+about\\b",
    'KJ:performed-refusal':
        '\\bthere\\s+is\\s+an?\\s+[\\w\\s-]{1,40}?\\s+argument\\s+I\\s+could\\s+make\\b|\\bI\\s+could\\s+tell\\s+you\\b[^.?!]{0,80}?,\\s*but\\b|\\bthis\\s+is\\s+where\\s+I\\s+am\\s+supposed\\s+to\\s+say\\b|\\bwhat\\s+actually\\s+happened\\s+is\\b',
    'KJ:discourse-vocabulary-bleed':
        '\\b(?:confidently\\s+wrong|failure\\s+modes?|load-bearing|surface\\s+area|guardrails?|ground\\s+truth|context\\s+window|footguns?|the\\s+happy\\s+path)\\b',
    'KJ:uniform-hedge-per-number':
        '\\b(?:about|roughly|around|approximately|nearly|close\\s+to)\\s+\\$?\\d',
    'KJ:unsolicited-validation':
        "\\byou['’]re\\s+not\\s+(?:imagining\\s+it|alone|broken)\\b|\\bit['’]s\\s+okay\\s+to\\s+feel\\b|\\bthat\\s+frustration\\s+is\\s+valid\\b",
    'KJ:weight-assignment-phrases':
        "\\bthat['’]s\\s+the\\s+whole\\s+\\w+|\\bthat['’]s\\s+not\\s+nothing\\b|\\bthe\\s+punchline\\s+is\\b|\\bthat['’]s\\s+the\\s+part\\b|\\bhere['’]s\\s+the\\s+(?:twist|catch|kicker)\\b|\\bsit\\s+with\\s+that\\b|\\byou\\s+already\\s+know\\b|\\bworth\\s+naming\\b|\\bthe\\s+only\\s+\\w+\\s+I\\s+trust\\b|\\bdon['’]t\\s+take\\s+my\\s+word\\s+for\\s+it\\b|\\bthat['’]s\\s+why\\s+\\w+\\s+mattered\\b|\\blet\\s+that\\s+sink\\s+in\\b|\\bread\\s+that\\s+again\\b",
    'KJ:second-person-conditional':
        "\\bif\\s+[^.?!,;]{1,60}?\\s+is\\s+your\\s+\\w+|\\bif\\s+you\\s+would\\s+rather\\b|\\bif\\s+you['’]ve\\s+been\\s+(?:looking|meaning|waiting)\\b",
}
