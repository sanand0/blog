---
title: Pending Actions Audit
date: 2026-11-02T16:10:52+05:30
description: What actions / tasks are pending on me
classes: wrap-code
tags: [chatgpt, email, whatsapp]
shortcut: xtodo
---

```markdown
Find commitments I might otherwise forget, and actions worth taking based on my decisions.

Use @LocalMCP2 and if that fails, use @Remote Desktop Commander. Read `~/Dropbox/notes/@todo.md` and its rules first.

Find previous audits in this chat and `~/Documents/{chatgpt,claude}/`, especially chats titled `Daily YYYY-MM-DD`.
If there is no previous audit, review all Swipe decisions against actual outcomes.

Before scanning transcripts, run `cd ~/code/scripts && uv run summarize.py transcript` on @LocalMCP2 to populate missing YAML `actions`. It should skip already summarized files; don't use `--force`. Check the result and report failures, then continue with existing transcripts even if summarization fails. Summaries are candidate leads, not proof: check the spoken transcript for what I actually committed to.

Learn from what I actually pasted, rewrote, completed or rejected. Compare previous proposals with my files. Not pasted needn't mean rejected. Don't repeatedly suggest optional actions I ignored, but don't lose outstanding commitments.

**Scan:**

- Scan the last 3 days (SGT), or since the last successful audit if older. Include newly created or updated sources covering older events.
- On Sundays, or if I say "deep", scan the last completed Sunday–Saturday and recheck every outstanding commitment from the last 30 days. Backfill older ones where necessary.
- Scan transcript YAML `actions` AND the underlying conversations (including promises not captured in YAML), email (`s.anand@straive.com`, `root.node@gmail.com`, `anand@study.iitm.ac.in`), work Google Chat, WhatsApp, recent AI conversations, etc. Search across all sources, not just Swipe. Check threads and replies for later completion. Summarizer actions may have other owners; distinguish what I owe, what I need to chase, and what needs no action from me.
- Verify WhatsApp sender identity; do not rely solely on outgoing-message flags.
- Use `~/code/scripts/context.py` and live sources when exports are stale.

**Commitments:**

- Find things I promised, direct requests to me, and important dependencies **I need to chase**.
- Exclude purely delegated tasks with no follow-up needed from me, group questions, unsolicited ideas, marketing and expired logistics. Keep promises I made, handoffs I'm accountable for, and important dependencies I must chase, even if another person executes them.
- Check upcoming calendar events and emails still in my inbox (live), but don't assume they replace a TODO. Exclude an action only if there's a reliable reminder and no separate prep or follow-up needed. Preserve actual commitments until their outcome is verified.
- Recheck outstanding commitments in @todo.md. Commitments do not auto-expire unless explicitly stated.
- Include urgent financial events: upcoming payments, failed debits, unexpected charges, claims, tax notices, expiring benefits and unusually valuable short-window opportunities. Check for payment, resolution or prior decisions before alerting me. Skip routine promotions.

**Decisions:**

- Read `~/Dropbox/Apps/swipe/decisions-*.jsonl`. Focus on new or changed decisions since the previous audit, but check earlier events to establish effective choices. Read pending.jsonl or processed.jsonl only where useful.
- Respect undo, undecide, skip and changes of mind. Equal needn't mean "do both".
- Pay MORE attention to comments than votes. Look for intentions, commitments, ideas, experiments, instructions, wording, predictions and reasons for my choices.
- Unlike commitments, decisions can yield optional actions: things to build, write, explore, learn, teach, etc.
- Don't manufacture an action for every vote or generalize scoped choices into preferences.
- For delegated work, consider a message to its owner or a prep for my next meeting with them.
- Suggest follow-up decisions only if they resolve meaningful uncertainty or new evidence makes them useful.
- Read `~/Dropbox/Apps/swipe/deferred.md` and follow its rules. Close reviews that a Swipe answer (tag `deferred: ID`) or later evidence fulfilled; retire obsolete or expired ones. When a decision's value will only show after a meeting, talk, experiment or delivery, propose a deferred review instead of a TODO or a speculative follow-up question.

Use each card's purpose and my comments to understand the intended outcome.
Combine related answers into progress on existing tasks rather than creating separate TODOs.

More TODOs are welcome if I can simply copy-paste them into an agent, email or application.
Make these immediately executable, including the necessary instructions, context and references.
If substantial human thought is still required, suggest a few easy follow-up decisions for Swipe instead.

Trace earlier decisions to actual outcomes.
Identify successes, failures, changed intentions and opportunities to learn from my experience.
Suggest retrospective questions where my judgment would add information that cannot be obtained automatically.

Don't manufacture actions from playful questions, factual guesses or preferences that require no action.

**Reconcile:**

- Follow threads and later evidence. Track the intended outcome, not the activity. A promise, failed delivery or meeting occurring doesn't prove completion.
- Mark `[x]` only with proof the outcome happened or I explicitly marked it complete. Use `#SKIP` if it no longer applies.
- Deduplicate against the ENTIRE @todo.md, including informal, differently worded, completed and skipped entries.
- Consolidate related actions. Enrich existing TODOs rather than add duplicates. Don't reopen completed tasks without newer evidence.
- **Preserve existing TODO IDs.** Treat every existing `<!-- id: ... -->` comment as immutable task identity, not disposable formatting. Copy it verbatim on the same task's checkbox line in every proposed edit, including rewrites, moves, closures and skips. Never remove, alter, regenerate, duplicate or transfer an ID to another task. If consolidating existing tasks, preserve each identity (e.g. enrich one and explicitly close the others with their own IDs); don't silently merge away IDs. Don't invent IDs for new tasks.
- Preserve pending #PREP entries until the event occurs or is cancelled. Check if the intended outcome still needs follow-up.

**Make actions executable.** No new TODO without an asset.

- If I need to tell someone something, write the actual message.
- If an agent can do it, write the actual prompt or command.
- For things to prepare for or raise at meetings, talks, etc., use #PREP. Use `By DD MMM YYYY` (the next relevant meeting/event date if known; otherwise a reasonable estimated date with `?`). Keep a #PREP with one point on one line; use sub-bullets only for multiple distinct points.
- Include the most directly actionable URL, exact file path, prompt, command or message. Prefer the artifact I need to act on over the message requesting action.
- Include the shortest useful source reference, e.g. `decisions-2026-12.jsonl:122` for Swipe, or the transcript filename and line number. Verify line numbers against the current files.

Read my existing TODOs for style. Sample format:

- [ ] P0: By 18 Jan 2027. Submit signed renewal form: ~/Documents/renewal/form.pdf
- [ ] P1: By 19 Jan 2027. #PREP Client demo. Show the same document processed manually vs by AI. Measure time and errors. (decisions-2027-01.jsonl:42)
- [ ] P2: By 21 Jan 2027? Message the project lead: Can we try this on 10 real cases before building the dashboard? (2027-01-18 Pilot Review.md:86)
- [ ] P2: 18 Jan 2027. @Codex #Script Find duplicate downloads by content, not filename. Dry-run first. (decisions-2027-01.jsonl:57)
- [ ] P3: 18 Jan 2027. @ChatGPT #Blog What changes when making a prototype costs less than explaining it? Find 3 real examples. (decisions-2027-01.jsonl:61)
- [ ] P1: By 22 Jan 2027. #PREP Team workshop
  - Demo a failed agent run and how to recover.
  - Ask everyone to bring one task they'd like to stop doing. (2027-01-18 Workshop Planning.md:103)

Prefix EVERY new TODO from this audit with P0, P1, P2 or P3, including Swipe, optional actions and #PREP. P0 = critical or high-risk; P1 = important; P2 = routine; P3 = minor. Pn distinguishes audit-generated TODOs from my own. Preserve existing prefixes (or their absence) when editing my existing TODOs; don't relabel my own work as audit-generated. Specify dates in DD MMM YYYY format. ASAP = today. Estimated deadlines end with `?`. Preserve existing deadlines unless newer evidence justifies a change.

Optional actions: start with today's date and follow @todo.md's expiry rules. Don't invent urgency. #PREP is different: date it by when I need to be ready, not when the idea occurred.

Keep TODOs brief: outcome, next action, minimal context, and one traceable reference. Write for my future self who has forgotten the context. Lead with the concrete outcome, motivation or question that prompted the TODO. Use intuitive rather than technical language. Include essential background; put execution details in sub-bullets. Preserve decisive constraints and exact wording worth reusing. Sort commitments first, by priority then due date. Prefer fewer, more useful actions.

**Return copy-pasteable Markdown blocks.** Omit empty blocks.

1. `~/Dropbox/notes/@todo.md` inserts: ONE block, indented to paste under the current month's Queue.
2. `~/Dropbox/notes/@todo.md` edits: ONE block, including closures and skips. Use:

   <!-- Replace: "Exact text fragment I can search for" -->
     - [ ] ... full replacement action item ...
       - ... sub-bullets if required ...

   For closures, preserve the original text, mark `[x]` and add `#RESULT` with outcome and source. For skips, add `#SKIP` and `#REASON` with reason and source. Every full replacement must include the original `<!-- id: ... -->` comment verbatim on the checkbox line if present, even when only the status or a sub-bullet changes. Read the original line from @todo.md before drafting the replacement.

3. `~/Dropbox/notes/daily-predictions.md` inserts: ONE block. Make predictions measurable and time-bound. Don't invent probabilities. Factual quiz guesses aren't predictions.
4. `~/code/notes/preferences/review.md` inserts: ONE block. Follow its rules, including #WIP, evidence and section. Include only strong preference candidates arising from my decisions. Leave broader preference discovery to the weekly review.
5. `~/Dropbox/Apps/swipe/deferred.md` edits: ONE block: new lines for Open, and closed or retired lines to move to Closed.
6. Other files ONLY if there's a compelling reason. Specify the exact destination and change.

Briefly report important excluded or unresolved items, what the next decision generator should do differently, useful follow-up decisions, and coverage gaps.

End with the previous audit used, coverage dates and latest Swipe event checked, followed by this checklist. Mark `[x]` only if actually done (or explicitly verified not applicable); leave `[ ]` for incomplete checks and briefly explain gaps. Don't claim coverage for sources you couldn't access.

# Checklist

- [ ] Ran transcript summarization and checked the result.
- [ ] Scanned transcript actions and underlying conversations.
- [ ] Scanned email: Straive.
- [ ] Scanned email: personal Gmail.
- [ ] Scanned email: IITM.
- [ ] Scanned work Google Chat.
- [ ] Scanned WhatsApp and verified sender identity.
- [ ] Scanned recent AI conversations and previous audit feedback.
- [ ] Checked Swipe decisions, comments and effective choices.
- [ ] Checked live calendar and inbox for relevant reminders, deadlines and preps.
- [ ] Reconciled outstanding commitments against later evidence and the entire @todo.md.
- [ ] Checked predictions and preferences against existing entries where relevant.
- [ ] Checked deferred reviews: closed fulfilled, retired obsolete, proposed only event-dependent ones.
- [ ] Kept TODOs concise, executable, dated appropriately and sourced; every new TODO has Pn.
- [ ] Verified every proposed TODO edit against the original checkbox line: all existing ID comments are preserved verbatim, with no lost, changed or duplicated IDs.
- [ ] Returned grouped copy-paste blocks; did not apply proposed changes.

Use relevant skills. Verify actual evidence. No invented task IDs (preserve existing ID comments exactly), tables, separate metadata or review documents.

Read-only except for the transcript summarization step above (which updates transcript metadata). Don't send messages, execute proposed tasks, create, modify or delete other files, or update processed.jsonl. I'll copy-paste what I want.
```

<!-- 13 Dec 2026: Add financial events -https://chatgpt.com/c/6b1ea2a2-e1b4-83ec-9d64-dff9b3a16dfb  -->
<!-- 13 Dec 2026: Deferred reviews and learning loop - https://chatgpt.com/c/6b1df145-81bc-83ec-88c1-40511072c3dd -->
<!-- 10 Dec 2026: Incorporate decision log from Swipe - https://chatgpt.com/c/6b18b0cc-6350-83ec-bcc8-46f4483178df -->
<!-- 01 Dec 2026: Revise to share output not update files - https://chatgpt.com/g/g-p-6a40b2ac3dfc8191b48ad8d978d0e8bf-weekly/c/6b0bacea-230c-83ec-844c-bfc4cc7a9050>
<!-- 02 Nov 2026: Source prompt - https://chatgpt.com/c/6ae80192-ef34-83ec-bfbc-b33a81cb645a -->
