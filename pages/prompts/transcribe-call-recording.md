---
title: Transcribe call recording
date: "2025-09-10T07:05:28Z"
lastmod: "2026-11-12T15:30:00Z"
classes: wrap-code
description: Transcribe call recordings guessing speaker names, including timestamps, translation, bolds key phrases, cleans up verbal tics.
tags: [google-ai-studio, transcription, prompt-engineering, audio-analysis]
shortcut: xcalltext
---


Append all speakers, and who spoke when, for context.

```markdown
Transcribe this call recording with Anand (LLM expert, Straive/Gramener).
DO NOT MISS ANY PART OF THE CONVERSATION.
Drop verbal tics and fillers (um, uh, etc).
Correct spelling and grammar but otherwise don't modify the original words.
Add English translations to any non-English parts.
Mark inaudible or unclear segments as "[inaudible]". Mark uncertain words with like "[word?]" or ambiguous possibilities like "[word1? word2?]".
Break it into LOGICAL paragraphs, each paragraph with a **Speaker**: [Timestamp] content ...., e.g. **Anand**: [00:13] When did ...
Guess speaker names. If unsure, use **Unsure**: ...
**Make key points / takeaways / memorable statements bold**.
**I repeat: Transcribe EVERY part of the conversation. Don't miss any turns.**
Reply with ONLY the transcript, starting directly with the first speaker line. No title, introduction, notes, plan, draft, summary or reasoning.
```
