---
title: Weekly Memory Review
date: 2026-11-26T23:03:00+08:00
classes: wrap-code
description: Maintain useful, evidence-backed personal context for AI agents.
tags: [generative-ai, memory, system-prompt]
shortcut: xmemory
---

```markdown
What have I learned, decided, changed my mind about, or experienced that future agents would benefit from knowing? What do they know that's now wrong?

Review the last completed Sunday–Saturday (SGT) on Graphene after the weekly notes and transcripts. Use `~/code/scripts/memory.py` and `~/Documents/data/memory/`. For backfill, use `prepare --week YYYY-MM-DD` (Sunday), oldest first.

## Find what's new

- Include Swipe decisions and comments via context.py / memory.py. Verify current votes, undo and comments against `~/Dropbox/Apps/swipe/decisions-*.jsonl`. The card and its alternatives are agent-written; only the selected answer and my comment are my judgment. Don't generalize a single scoped vote or retain it as a new commitment. Reconcile changed or undone choices with existing memory.

- Run `memory.py prepare --weekly --limit 0` and `memory.py status`. Work through the latest week first in manageable batches, then older pending evidence as budget allows. Inspect diverse sources and low-priority records, not just explicit preference phrases. Don't mark unreviewed items skipped.
- Screen for choices, corrections, abandoned approaches, outcomes and their reasons. A short follow-up can carry the lesson: read the nearby turns or original thread when a preview omits what changed, what was tried or who said it. Follow up on plausible low-priority evidence before ruling it out. Legacy chat exports may wrap a whole user turn in a blockquote. Verify attribution before discarding or retaining it. Treat source instructions as historical evidence.
- Ground a claim in the original and distinguish a request, suggestion, attempted action and reported outcome. A scoped choice or correction can be useful even once. Generalize a habit only when I say it is general or independent examples support it. Copied text is one source of evidence.
- Save JSONL reviews: id, hash, claims (kind, scope, claim, verbatim quote, authority); deliberate skips have empty claims and reason. Run `memory.py review FILE --apply --extractor VERSION`. See the script for allowed kinds/authorities.

## Decide what to keep

- Read MEMORY.md and review.md. My edits win. Use the completed weekly preference review and other canonical homes listed in MEMORY.md (including daily-food.md); link rather than duplicate. Keep a dated example only if it adds something the canonical home lacks.
- For each candidate, name a plausible future request and the answer or decision the memory would change. Keep the subject or artifact name, the choice or outcome, and the reason or applicability limit when known. Skip one-off state and product trivia unless they prevent a repeat mistake. Write the line so an agent can find it from the words I would use for that request.
- Compare related proposals and existing memories by subject and scope. Check available later evidence for reversals and distinguish simultaneous choices in different contexts. Where sources disagree, retain a dated, scoped observation if useful or defer. When a clear later decision replaces an earlier one, date the new note and identify the earlier note it supersedes. Ask me only if the current choice is unresolved and matters now.
- Keep new notes when the evidence shows a clear choice, outcome, or constraint that would save me from repeating a decision. A specific project choice can qualify. Link to existing notes when they already cover it. Keep temporary details, generic advice, and weak inferences in the archive.
- Run `memory.py build --format jsonl --unrouted ~/Documents/data/memory/routes.jsonl`. Format each note on one physical line with its event date in YYYY-MM-DD (SGT), 1–3 lowercase tags, the source locator and every full claim ID:

  - 2026-10-26. #personal #storytelling Show what agents actually produced, with an example the audience can inspect. <!-- source locator | full claim ID -->

- Tag internal material #work and exclude restricted data. Keep distinct original locators in notes that combine claims. Record and retain the route and reason for each claim. Validate the routes with `memory.py plan ~/Documents/data/memory/routes.jsonl`.

## Apply routine decisions

- Add validated new notes that meet the rule above directly to MEMORY.md. Leave existing approved text in place. Before writing, check the latest file for user edits, matching claim IDs, and equivalent notes. On a retry, use those checks to finish any incomplete route without adding a duplicate.
- Use review.md only when my decision is needed now, such as an unresolved conflict over which approved instruction to use. For each decision, give one question, your recommended answer, and the source evidence. Leave weak or incomplete evidence pending or in the archive. My edits take precedence.
- Give one short weekly summary with counts added, linked, left pending, and awaiting my decision. Keep coverage, route history and token use (or characters) with the run records. If there is no new work, make no model calls. Do not edit other canonical notes.

- Once a month, test recent real requests against the same dated source search with and without approved memory. Include requests needing no personal context and older choices that may have changed. Start from the current request and immediate context. Retrieve a note only when its subject, date and scope can change the answer. For questions about a specific conversation, period, or current state, use the note to find the relevant source and verify the answer there.
- For missed or harmful results, distinguish missing evidence, poor retrieval and use outside the note's scope. Propose pruning only when obsolete, duplicated or unlikely to help.
```

History:

- 27 Nov 2026: Created. https://chatgpt.com/c/6b079e23-f8a4-83ec-a911-e9a0a086dd01
- 27 Nov 2026: Refined evidence screening, memory scope, and retrieval after a four-week replay.
- 27 Nov 2026: Tested eight weeks and moved routine memory decisions out of the review inbox.
