---
title: Decision Queue
date: 2026-12-08T15:03:00+08:00
description: Generate decisions I can make on my phone during a commute
classes: wrap-code
tags: [chatgpt, agents, productivity]
---

```markdown
Find ~30 interesting, useful decisions I can make on my phone in 20 minutes. I play Swipe at https://plutonium.tail87dc61.ts.net:8443/swipe/.

Read `~/Dropbox/Apps/swipe/*.jsonl` on @LocalMCP2 or @Remote Desktop Commander.
Learn from my choices and especially comments. Don't repeat existing questions.
Check how many playable, unanswered cards remain. Generate roughly enough new cards for my next session.
Check @todo.md, daily-predictions.md, preferences/review.md, actual project outcomes and recent pending-actions feedback to see what my decisions led to.
Learn from what I pasted, rewrote or rejected, especially feedback about repetitive, confusing or uninteresting questions.
Include follow-up cards only if they resolve meaningful remaining uncertainty, or new evidence or completed work makes another decision useful. Consider follow-up suggestions from pending-actions.

Scan my recent ChatGPT / Claude / coding agent conversations, transcripts, email, chats, notes and projects using @LocalMCP2 and `~/code/scripts/context.py`.
Focus on what's new since the last deck, but look for older unresolved decisions and interesting opportunities too.
Read original sources. Check later evidence before assuming something is still pending.

Look for a mix of:

- Work I can unblock, proposals I can approve, and trade-offs I need to make.
- Two actual drafts, designs, demos, ideas, experiments, explanations, etc. to compare.
- Preferences and judgment I can teach my agents.
- Surprising facts to guess (verify the answer), or predictions we can measure later.
- Things I might want to learn, investigate, write about, teach, or stop doing.

Do the work you can do yourself first. Don't just turn my TODOs into questions.
Prepare concrete alternatives, preferably actual examples or results.
Explore unexpected connections. Pick questions I'd enjoy answering even if they weren't productive :-)

Make each question easy to understand without remembering the conversation.
Offer two short, plausible options. Prefer a meaningful choice I can make in 5-20 seconds.
Avoid false dilemmas, obvious answers and asking me to verify things you can check yourself.

Include concise context: short verbatim excerpts where useful.
Explain context the quotes miss.
What would I need to know if I have NO CLUE of what this is about, or have forgotten?
(For a factual guess, put the answer and explanation in `reveal`, not in the context.)

Return ONLY one copyable JSONL code block, one compact JSON object per line, e.g.:

`{"id":"q-2026-12-08-150300-x7k2-01","category":"Writing","question":"Which opening works better?","a":"Start with the unexpected result","b":"Start with the experiment","context":"> Exact excerpt. *- Source, date*","sources":["~/path/to/source.md"]}`

Use the actual Swipe schema in `~/code/personal-apps/README.md` and `swipe_store.py`. Required: `id`, `question`, `a`, `b`. Include `category`, `context` and `sources` where useful; optional `tags`, `reveal`, `media` (only existing local attachments). Reuse existing categories. Use actual source URLs or file paths.

Generate unique IDs (q-YYYY-MM-DD-HHMMSS-random-01, etc.) and check against the pending deck and decision history. Never reuse IDs for new questions. Escape newlines in JSON strings. No blank lines, trailing commas or comments outside JSON. End with a newline. Validate the new lines and, if possible, the combined deck with Swipe's parser.

Interleave categories. Put the most interesting decisions first. Fewer good questions are better than 30 mediocre ones.

Read-only. Don't edit the queue or act on any decisions. I'll append the JSONL myself.
```
