---
title: Agent Queue
date: 2026-12-10T11:00:00+08:00
description: Spend expiring Claude / Codex quota on the next item in my agent queue
classes: wrap-code
tags: [agents, productivity]
shortcut: xagentqueue
---

```markdown
Run the next item in my agent queue: `~/Dropbox/notes/agent-queue.md`.

Check quota first: `~/code/scripts/ccusage --json` if you're Claude, `~/code/scripts/codexusage --json` if you're Codex.
Follow the "When to burn" rules in the queue. If they say stop, report the numbers and stop.

Pick the highest unchecked line tagged for you (@Claude or @Codex), skipping lines marked waiting.
Read its ledger `~/Documents/data/agent-queue/<task>.jsonl` and skip items already logged.
Process the next batch: 10 items, or fewer if 5h usage would cross 70%.
A new task (no ledger yet) gets exactly 10 items, then 3 cards on output quality, then stop.

For each item, append one JSONL line to the ledger (use `flock`; other agents may write too):
item (path or URL), status (done / skipped / failed / waiting), output (path), evidence (file:line or URL), time.

- Produce what the line's consumer reads: a case, test, eval, AGENTS.md, dataset row or card. No reports for me to read.
- Quote exact excerpts with locators. Mark guesses as guesses. Check actual results, not promises.
- Code: use a git worktree on branch `queue/<task>` and run the tests. Never push, merge, deploy, publish, send messages or change marks.
- Private data (transcripts, mail, WhatsApp, student data) stays in private paths on graphene / Plutonium.
- Use relevant skills.

At the end:

- Append ≤10 cards to `~/Documents/data/agent-queue/cards.jsonl` using the Swipe schema in `~/code/personal-apps/README.md` and `swipe_store.py` (validate). Only judgment calls an agent can't make, each with an actual example and two concrete options.
- Update the line's cursor (e.g. `Cursor: 412/1849`). Mark the line [x] when the corpus is exhausted.

Report in 5 lines: task, items done, assets produced, cards added, quota left.
```
