---
title: Questions I am asked
date: 2026-12-20T20:50:05+08:00
description: What questions am I asked
classes: wrap-code
tags: [chatgpt, questions]
shortcut: xquestions
---

```markdown
Propose new entries for `~/Dropbox/notes/questions-i-am-asked.md`.

Candidates:

1. `weekly.py view meta --field questions` (asker, question, answer, quote).
2. `weekly.py view qa --src mail,chat,whatsapp`: replies to questions outside meetings.
3. `weekly.py view qa --src transcript`, one transcript (`ctx`) at a time: pairs the meta items missed. The meta field catches only about 70-80% of the questions I keep, so don't skip this.

Open the transcript around each quote to get why the question was asked and my full answer.

Keep broadly reusable questions on AI strategy, business models, adoption, verification, workflows, tooling, agentic reasoning and AI-native delivery: ones I'd reuse in a talk, FAQ, sales note, workshop or memo. Skip logistics, setup, product how-tos, minor follow-ups and one-off client details. Infer implied questions.
Prefer questions I answered. Rebuild my answer only from what I said; never fill gaps with others' answers or generic advice.
Dedup: for each candidate, `rg -i` 2–3 distinctive words in the file and compare the takeaway. Drop it unless it adds a different procedure, decision rule or mental model.

Format, one per line, latest first, in a Markdown code fence:
`- DD Mon YYYY. Name (Org): #PUBLIC|#PRIVATE Question? Asked while [what problem, demo, disagreement or decision prompted it, 5–20 words]. #ANS Answer. <!-- source: file:line -->`

Cite `~/path:line` or `~/path:start-end`. For several places, repeat the full path: `~/a.jsonl:61; ~/a.jsonl:42`.

- #ANS: answer first ("Yes", "No", "Start minimally"), 1–2 sentences, my blunt asset/workflow/verification voice. A rough real answer beats a polished generic one.
- #PUBLIC only if question + answer are safe to publish without name, org and date. When in doubt, #PRIVATE. Don't generalize private context to make it public.
- Bracketed corrections only when a stale fact would mislead.
```

<!-- 20 Dec 2026: Revise for new ChatGPT: https://claude.ai/duet?pane=tasks&task=uce4b9f29ffdcb4f07cb7790bb812bb6e -->
