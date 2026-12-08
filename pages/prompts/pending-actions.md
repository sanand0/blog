---
title: Pending Actions Audit
date: 2026-11-02T16:10:52+05:30
description: What actions / tasks are pending on me
classes: wrap-code
tags: [chatgpt, email, whatsapp]
shortcut: xtodo
---

<!-- 01 Dec 2026: Revise to share output not update files - https://chatgpt.com/g/g-p-6a40b2ac3dfc8191b48ad8d978d0e8bf-weekly/c/6b0bacea-230c-83ec-844c-bfc4cc7a9050>
<!-- 02 Nov 2026: Source prompt - https://chatgpt.com/c/6ae80192-ef34-83ec-bfbc-b33a81cb645a -->

```markdown
Identify outstanding commitments that I might otherwise forget using @LocalMCP2.

Scan the last completed Sunday–Saturday (SGT), and newer messages, across `~/Dropbox/notes/transcripts/`, email (`s.anand@straive.com`, `root.node@gmail.com`, `anand@study.iitm.ac.in`), work Google Chat, WhatsApp, etc. Verify WhatsApp sender identity; do not rely solely on outgoing-message flags.

Read `~/Dropbox/notes/@todo.md` first.
Carry forward and recheck every outstanding commitment in the last 30 days.
Backfill older outstanding commitments where necessary.

Find things I promised, direct requests to me, and important dependencies **I need to chase**.
Exclude tasks delegated to others, group questions, invitations, optional ideas, marketing, and expired logistics.
Exclude actions covered by upcoming calendar events, and emails still in my inbox. Check live calendar and inbox status.

Follow threads and later evidence; use `~/code/scripts/context.py` and live sources when exports are stale.
Mark `[x]` only with proof the **outcome** happened or I explicitly marked it complete, `[ ]` if I still need to act, or `#SKIP` otherwise.
A promise, failed delivery, or meeting occurring doesn't prove completion.
Reconcile against completed entries in `@todo.md`.
Don't reopen completed tasks without newer evidence.
Commitments do not auto-expire unless explicitly stated.

Use exactly this format, one line per action:

- [ ] P1: By 30 Nov 2026. Complete mandatory data privacy CBT: https://learnovate.straive.com/login/index.php

Rules:

- P0 = critical or high-risk; P1 = important; P2 = routine commitment; P3 = minor.
- Sort by priority, then earliest due date.
- Always specify a concrete due date in DD MMM YYYY format. Preserve existing deadlines, including estimated deadlines, unless newer evidence justifies a change.
  For new actions, ASAP = today's date. If no deadline is specified, assign a reasonable date with a question mark, e.g. `P1: By 30 Nov 2026?`.
- Start with a specific, concise, executable action.
- Always include the most directly actionable URL or exact file path. Prefer the artifact I need to act on over the message requesting action.
- Include source/context links or file paths with line numbers where useful. Use the correct account for email links.
- Verify references against original sources. Never invent links. Explicitly flag unavailable references.
- Deduplicate against the entire @todo.md, including informal / differently worded / previously skipped ones.
- No task IDs, verbose explanations, tables, or separate metadata fields.

Return three separate Markdown code fences:

- **OPEN**: Only new outstanding commitments not already tracked in @todo.md.
- **CLOSED**: Existing TODO entries to mark complete, as `- [x] exact original text #RESULT outcome and source`. Preserve the original text so I can locate it.
- **SKIP**: Existing TODO entries to remove or retire, as `- #SKIP exact original text #REASON reason and source`.

Do not include unrelated personal TODOs or optional ideas in OPEN.
Separately report excluded items that merit attention, and coverage gaps.

This is a read-only audit. Don't send follow-ups or create, modify, or delete any files.
```
