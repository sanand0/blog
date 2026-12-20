---
title: Mistakes I made
date: 2026-12-20T20:50:05+08:00
description: What mistakes did I make
classes: wrap-code
tags: [chatgpt, mistakes]
shortcut: xmistakes
---

```markdown
Fact-check claims I made this week.

Candidates:

1. `weekly.py view meta --field claims`.
2. `weekly.py view claims --src mail,chat,whatsapp` (my turns with numbers, dates or superlatives).

Skip opinions, predictions, harmless approximations, merely debatable claims, and bots posting in my name (e.g. "Daily Gen AI News Update to Chat").
Before verifying, `rg -i` the claim's key words in `~/Dropbox/notes/mistakes-i-made.md`. If it's logged, skip it unless its #ForNow fix has gone stale.
Verify the rest against current primary sources.

Return every genuine correction, highest impact first. If there are fewer than 5, say how many and stop.
Format, latest first, in a Markdown code fence:
`- DD Mon YYYY. #PUBLIC|#PRIVATE #HIGH|#MEDIUM|#LOW #FALSE|#OVERSTATED|#UNSUPPORTED I said **"short identifying claim"** in which context. #FIX What I should say instead. <!-- source: file:line -->`

#FIX states the corrected claim in my voice: simple words, 1–2 sentences, with an evidence link. Link a public https source; cite a private file as a `~/` path, never a `file://` link. #PUBLIC only if the whole line is safe to publish; anonymize if that keeps it useful.
```

<!-- 20 Dec 2026: Revise for new ChatGPT: https://claude.ai/duet?pane=tasks&task=uce4b9f29ffdcb4f07cb7790bb812bb6e -->
