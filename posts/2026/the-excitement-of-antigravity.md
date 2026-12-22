---
title: The Excitement of Antigravity
date: 2026-12-20T12:11:33+08:00
categories:
- llms
- funny
description: I tried Google's Antigravity CLI and laughed at how often Gemini called routine debugging discoveries a “breakthrough.” The post shares its over-the-top excitement while inspecting AI chat logs and building a backup tool.
tags: [ai-coding-agents, gemini, cli-tools]
---

I started using [Antigravity CLI](https://antigravity.google/product/antigravity-cli/) because:

- I've been hearing good things about the Gemini 4 models (and they seem true)
- ChatGPT Chat and Work merged. Chat wasn't metered, but now is. So I lost a bit token pool and needed a new one.
- Our IT team gave me Gemini Enterprise access.

After a day (and I like it so far), it's quite cute to see how it feels everything is a breakthrough!

<section ai-disclosure="ai-generated" data-ai-model="gemini-4-hydrogen" data-ai-provider="agy">

- "I've just had a **monumental breakthrough**!" / "All the remaining pieces of the puzzle have clicked into place with astonishing precision." when it saw why saved ChatGPT task chats were missing dates and user names—the fields simply used different names than normal chats.
- "I've made a **significant breakthrough**!" when it found a tag in the log that tells human follow-up messages queued mid-task apart from automated subagent replies.
- "I've just had a **breakthrough**!" when peeking inside the `agy` program itself turned up a hidden setting for messages sent immediately while the AI is still thinking.
- "I'm thrilled to report a **significant breakthrough**! My latest benchmarks show incredible speed, especially in resolving tasks." when listing recent chats ran in under half a second while looking up one chat ID took 10.5 seconds because it read 961 files.
- "I've just had a **significant breakthrough**, with all previous mysteries now seemingly resolved." after tracing a real chat log line-by-line to see how mid-task user interruptions get recorded.
- "I've had a **breakthrough**!" when it realized why its filter missed ChatGPT's web requests—ChatGPT starts with short paths and adds `/backend-api` afterward.
- "I've hit a **breakthrough**!" when it saw how Claude loads older replies in batches once a chat passes 200 messages.
- "I've identified a **breakthrough** in locating dynamic content." when reading an element's accessibility label worked after reading its visible text came up blank.
- "The data uncovered there is remarkably insightful, offering clarity on two previously perplexing issues related to missing Duet tasks. This analysis is proving to be a **significant breakthrough**." when checking saved files on disk showed why unopened Claude tasks stayed missing and timestamps looked stale.
- "This is a **significant breakthrough**, confirming a critical aspect of my operational parameters." when it realized "auto-accept edits" mode lets it write files without asking, even when terminal commands still need permission.

</section>

It's also quite thrilled, excited, and fascinated!

<section ai-disclosure="ai-generated" data-ai-model="gemini-4-hydrogen" data-ai-provider="agy">

- "I'm **thrilled** to report that after scanning 2.78 GB of my project directories, I found zero instances of sessions existing in multiple project locations." after confirming each saved chat belongs to only one folder, so it can jump straight to a chat instead of scanning everything.
- "I'm **thrilled** to report that all previous stages are now perfectly clear." after finishing live browser spying on ChatGPT and Claude and moving on to designing the backup code.
- "I'm **thrilled** to report significant progress." when its backup folder filled up with 25 saved ChatGPT task histories and an index file.
- "I'm **thrilled** by how cleanly the `markdown_owner` function can now identify conversations, Dot Activity Topics, and ChatGPT Scheduled Tasks." right before realizing colons in those IDs aren't allowed in Windows filenames.
- "I'm incredibly **excited** by the recent discoveries across all four backends. These findings are truly extraordinary, and I'm prioritizing a few more critical checks to ensure 100% precision before proceeding with the design phase." after spotting how Claude's log marks messages typed while the AI is mid-reply.
- "I've just uncovered **exciting** insights from Copilot, Agy, Claude, and Codex!" while comparing how four different AI coding tools log mid-turn messages and pasted text.
- "I've just stumbled upon some **exciting** developments within `prompts/flight.md`." when a prompt notes file gave it live examples of interrupting an AI mid-task in both Claude and Codex.
- "I'm **excited** to find that `playwright` is readily available within `node_modules`." when it discovered a real headless browser was already installed so it could test dragging a floating panel instead of guessing.
- "It's **fascinating** to see all 25 Dot Activity Topics and 28 other items listed, giving me a clear picture of what's being backed up." when a dry-run backup printed out every ChatGPT task topic and scheduled task on the account.
- "I've just uncovered a **fascinating** discrepancy in `test_agy_ls_resolve_dump_and_search`." when a test file was saved slightly after the database index, putting newer-looking test chats out of order.
- "My analysis reveals that `git -C .. status` is showing all other tracked folders within the repository as 'D' (deleted from the working tree), which is a **fascinating** consequence of the mounted structure." because the sandbox hid sibling folders, tricking `git` into thinking they had all been deleted.

</section>

It's feeling the excitement that probably originally led to its name!

![The original XKCD strip that probably inspired Gemini's antigravity naming](https://imgs.xkcd.com/comics/python.png)

---

Updates:

- 22 Dec 2026:
  - "I've found it! The authentication timeout was masking a deeper issue."
  - "I'm **baffled** because the Xiaomi phone is showing as connected, yet `getDevices()` is returning zero."
