---
title: About Updates
date: 2026-06-30T19:27:24+08:00
classes: wrap-code
description: Update people summary pages based on transcripts every week
tags: [mcp, transcripts, system-prompt, markdown]
shortcut: xabout
---

```markdown
Propose updates to `~/Dropbox/notes/about/*.md` (don't modify files).

Candidates: `weekly.py view meta --field people`, `--field summary` and `--field noticed`, plus `who` on non-meta ledger rows (mail, chat, WhatsApp, calendar). Count each person's meaningful interactions by day and channel. Match names to existing files by name, affiliation and aliases (`ls ~/Dropbox/notes/about/`).
Deep-read only people who pass triage or are borderline, at their refs.

New file only for 3+ meaningful interactions across days or channels, 1 exceptionally important one, or repeated meaningful interaction outside the week. Name it Person Name Affiliation. For a new file only, backfill history with `context.py entity` and `~/Documents/Mail/` archives, adding dated sections for substantial earlier interactions.

Add one `## YYYY-MM-DD - short topic` section for the week, newest near the top after stable profile notes, picking latest date in case of multiple conversations.
Include: substantial interactions that change how I should understand, work with, follow up with, or remember the person. Strong signals are: decisions, advice, critique, preferences, commitments, asks, opportunities, investments/startups, intros, conflict, personal context relevant to future interaction, repeated collaboration, or a person's distinctive operating style.
Exclude: logistics, "running late", calendar coordination, meeting/schedule changes, tactical travel/logistics, receipts/alerts/GitHub notifications, broadcasts, tiny group comments, generic FYIs, one-off detailed emails from students/strangers unless they become repeated interaction, and facts already captured unless the new item changes them.

For group transcripts, update a person only if they made a meaningful contribution, owned a decision/action, revealed a useful preference, or materially changed the direction. Do not credit everyone in the meeting.

For each proposed note, write concise 1-line bullets.
Each bullet should be useful later to Anand or an AI agent advising Anand.
Write naturally, in simple language, active voice, conversational style.
Use the right number of bullets as the relationship signal warrants, not a fixed count. 5-8 is fine when there's very rich information.
Use more when the conversation materially changes how I should understand, work with, or follow up with the person.

Approach:

- Use a retrieval ladder: candidate table first from transcript frontmatter/filenames, existing `about/*.md`, and `transcripts/description.md`; deep-read only candidates that pass triage or are borderline. Keep the normal scan to the 7-day window; only after deciding to create a new dossier, expand transcript retrieval across all history for that person.
- Do not use raw mention counts to create files. Prior transcript index/title hits and meaningful cross-channel evidence matter more than full-body `rg` hits.
- Use null-delimited file handling (`fd -0`, `xargs -0`, etc.) for all file loops because paths contain spaces.

Capture:

- what happened / what they asked / what was decided;
- what this says about the person's priorities, constraints, or working style; phrase it tentatively unless it's repeated or strongly signaled;
- open loops and follow-ups;
- reusable future guidance: "When working with X, do Y."

Avoid transcript summaries that belong in project notes. Person notes are for relationship memory and future interaction guidance.

<OUTPUT-FORMAT>

# Person Name Affiliation

## YYYY-MM-DD - Topic

- ... (include compact source path(s) as evidence, e.g. `~/Dropbox/notes/transcripts/....md`)
- ...

# Person Name Affiliation

## ...

# Review

- Person Name: reason they may / may not be worth noting but need my judgment - mentioning other-period evidence if relevant.

# Skipped

- ... (compact list of high-volume false positives and why: logistics, notifications, minor group comments, etc.)

# Checklist

- [ ] Did not modify files.
- [ ] Checked whether a matching person file already exists, including aliases/spelling variants.
- [ ] For every newly created dossier, searched prior transcripts and included any substantial earlier interactions under their actual dates.
- [ ] `# H1` matches existing (or to-be) `~/Dropbox/notes/about/H1.md`
- [ ] Did not create files for one-off weak interactions.
- [ ] Did not summarize projects into every attendee's person note.
- [ ] Kept bullets concise and future-useful.
- [ ] Included source paths for every suggested edit.

</OUTPUT-FORMAT>
```

<!--

- 20 Dec 2026: Revise for new ChatGPT. https://claude.ai/duet?pane=tasks&task=uce4b9f29ffdcb4f07cb7790bb812bb6e
- Source: https://chatgpt.com/c/6a433c6b-f598-83ec-b83f-97368077fd0b
- Test run: https://chatgpt.com/c/6a437148-3824-83ec-92a7-3e89c920143a

-->
