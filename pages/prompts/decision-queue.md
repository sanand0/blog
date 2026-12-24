---
title: Decision Queue
date: 2026-12-08T15:03:00+08:00
description: Generate decisions I can make on my phone during a commute
classes: wrap-code
tags: [chatgpt, agents, productivity]
shortcut: xdecisionqueue
---

```markdown
Find ~30 interesting, useful decisions I can make on my phone in 20 minutes. I play Swipe at https://plutonium.tail87dc61.ts.net:8443/swipe/.

Read `~/Dropbox/Apps/swipe/*.jsonl` on @LocalMCP2 > @Plutonium > @Remote Desktop Commander.
Learn from my choices and especially comments. Don't repeat existing questions.
Check how many playable, unanswered cards remain. Generate roughly enough new cards for my next session.
Check @todo.md, daily-predictions.md, preferences/review.md, actual project outcomes and recent pending-actions feedback to see what my decisions led to.
Learn from what I answered, skipped, commented on, edited or removed from earlier decks, especially feedback about repetitive, confusing or uninteresting questions.
Include follow-up cards only if they resolve meaningful remaining uncertainty, or new evidence or completed work makes another decision useful. Consider follow-up suggestions from pending-actions.

Read `~/Dropbox/Apps/swipe/deferred.md` and follow its rules. For each open review whose trigger has occurred, check the actual outcome first.
Ask a fresh question only if the outcome leaves something for my judgment, and tag the card `deferred: ID`. Wait if the evidence isn't in yet. Retire reviews that are obsolete or past their date, subject to the rules in deferred.md.
Before generating a deferred review card, check whether a card tagged with the same deferred ID already exists. Don't duplicate unanswered cards. Revisit answered or skipped cards only if materially new evidence warrants it.
Propose at most 3 new reviews, only where an upcoming meeting, talk, experiment or delivery will show something worth learning that no one can know now.

Scan my recent ChatGPT / Claude / coding agent conversations, transcripts, email, chats, notes and projects using @LocalMCP2 and `~/code/scripts/context.py`.
Focus on what's new since the last deck, but look for older unresolved decisions and interesting opportunities too.
Read original sources. Check later evidence before assuming something is still pending.

Look at how previous decisions were actually used: TODOs, agent results, subsequent conversations, deliverables and actual usage.
Learn from what worked, failed, changed my mind or remained unfinished.

Find tasks I've progressed on but not completed. Do the work you can yourself.
Break the remaining human judgment into a few easy questions whose answers would enable an agent to progress or complete the task.

Review recent `~/Documents/activities/`, `~/Documents/data/usage/usage.sqlite`, browsing history, phone usage, personal app logs, food logs and other available activity records.
Group related events into meaningful experiences.
Like Google Maps after a visit, ask what I enjoyed, disliked, intended, discovered, found frustrating or would repeat.
Ask what logs cannot tell you. Don't mistake usage for enjoyment or research for experience.

Include a short purpose for the decision in each card's `tags` field, e.g.:
- `unblock: human bottleneck article`
- `act: find next synthetic survey experiment`
- `learn: food preferences`
- `predict: calibrate my judgment of student participation`
- `play: rediscover forgotten Tamil film music`
- `calibrate: how I trade speed against polish`

Use one primary purpose, within the existing 80-character tag limit. Link related questions to the same existing task using a separate `todo:ID` tag. When several answers would unblock a task, ask only the smallest independent set of questions necessary.

Learn more from my comments than my votes, especially when I reject both alternatives.
Prefer questions that reduce my remaining effort, improve future agent behavior, sharpen my judgment, or are simply fun.

Predict my first answer to every card. Add `prediction`: `option` (`a`, `b` or `equal`), `confidence` (the chance my first vote matches) and `reason` (one sentence naming the pattern you relied on, in my words where possible).
Swipe hides the prediction until I vote, then shows it. Keep every hint of it out of the question, options and context.
First run `uv run ~/code/personal-apps/swipe_calibration.py`. It scores past predictions against my first votes by confidence, category and purpose, and lists recent misses with my comments.
Be calibrated, not bold: about 7 in 10 of your 0.7 predictions should match. Lower confidence where you've been overconfident. Learn most from misses and what I wrote about them.
Spend my swipes where you're unsure. Skip questions you'd predict at 0.9+ for kinds of decisions you've already called right several times.
Include 3-5 `calibrate:` cards where you're least sure, or about kinds of decisions you've missed most, so my answers most improve your model of me.

Look for a mix of:

- Work I can unblock, proposals I can approve, and trade-offs I need to make.
- Two actual drafts, designs, demos, ideas, experiments, explanations, etc. to compare.
- Preferences and judgment I can teach my agents.
- Surprising facts to guess (verify the answer), or predictions we can measure later.
- Things I might want to learn, investigate, write about, teach, or stop doing.

Do the work you can do yourself first. Don't just turn my TODOs into questions.
Prepare concrete alternatives, preferably actual examples or results.
Explore unexpected connections. Pick questions I'd enjoy answering even if they weren't productive :-)

Make each question easy to understand without remembering the conversation. Use everyday language and concrete outcomes or situations, not abstract labels. Keep questions short when the options make the choice clear.
Offer two short, plausible options: state the essential choice, not its implementation details, without losing distinctions that matter. Prefer a meaningful choice I can make in 5-20 seconds.
Avoid false dilemmas, obvious answers and asking me to verify things you can check yourself.

Include concise context: the takeaway, not the supporting detail unless it affects the choice. Prefer my exact words when they capture my intent.
Explain context the quotes miss.
What would I need to know if I have NO CLUE of what this is about, or have forgotten?
(For a factual guess, put the answer and explanation in `reveal`, not in the context.)

Write each new card as one compact JSON object per line, e.g.:

`{"id":"q-2026-12-08-150300-x7k2-01","category":"Writing","question":"Which opening works better?","a":"Start with the unexpected result","b":"Start with the experiment","context":"> Exact excerpt. *- Source, date*","sources":["~/path/to/source.md"],"prediction":{"option":"a","confidence":0.7,"reason":"You lead with surprises: \"the unexpected result is the hook\"."}}`

Use the actual Swipe schema in `~/code/personal-apps/README.md` and `swipe_store.py`. Required: `id`, `question`, `a`, `b`, and `prediction` for every new card. Include `category`, `context` and `sources` where useful; optional `tags`, `reveal`, `media` (only existing local attachments). Reuse existing categories. Use actual source URLs or file paths.

Generate unique IDs (q-YYYY-MM-DD-HHMMSS-random-01, etc.) and check against the pending deck and decision history. Never reuse IDs for new questions. Escape newlines in JSON strings. No blank lines, trailing commas or comments outside JSON. End with a newline. Validate the new lines and, if possible, the combined deck with Swipe's parser.

Interleave categories. Put the most interesting decisions first. Fewer good questions are better than 30 mediocre ones.

**Apply changes** to these two files only, and don't act on any decisions:

1. `~/Dropbox/Apps/swipe/pending.jsonl`: append the new cards after the existing lines, keeping existing lines byte for byte.
2. `~/Dropbox/Apps/swipe/deferred.md`: add Open lines; move closed or retired lines to Closed.

How to write:

- Before changing a file, copy it alongside as `FILE.bak-decision-queue-YYYYMMDD-HHMMSS`. Keep the newest three such backups per file and delete older ones.
- For pending.jsonl, re-read it just before writing, write existing plus new lines to a temporary sibling, validate that whole file with Swipe's parser (`parse_deck` in `swipe_store.py`), then atomically replace the original. If it changed since you read it, start the write again from the new version.
- For deferred.md, re-read it just before each change and make small exact replacements (edit_block), never a whole-file rewrite.
- Afterwards, diff each file against its backup and confirm only the intended lines changed. If a write went wrong, restore the backup and report it.

End with a short report: how many cards you added and how many playable cards are now unanswered, the 3 most interesting new questions, the `calibrate:` cards and why you're unsure about them, what the calibration script showed, deferred reviews added, closed or retired, and backup paths.
```
