---
title: Fragments
date: "2025-11-12T03:04:36Z"
lastmod: "2025-12-28T16:09:56Z"
classes: wrap-code
description: Snippets I use ALONG WITH other prompts
tags: [prompt-engineering, brainstorming, pre-mortem, productivity, claude, chatgpt]
---

Prompt fragments useful to add to other prompts.

## Analysis notes

<!-- shortcut: xnotes -->
```markdown
As you analyze, note any interesting findings (patterns, anomalies, alternate perspectives, future explorations) in notes-v1.md.
```

## ASD-STE-100 Simple English

<!-- shortcut: xsimple -->
```markdown
Write very clearly and simply, like the UK Govt Comms / ASD-STE-100, for an audience that doesn't know our discussion and forgets what they said or heard.
```

## Best practices and ancient wisdom

<!-- shortcut: xwisdom -->
```markdown
Research best practices from modern research and ancient wisdom.
```

## Binding constraints and slow variables

<!-- shortcut: xconstraints -->
```markdown
Identify the binding constraints and slow variables - what governs here regardless of improvements elsewhere?
```

## Blog post

<!-- shortcut: xblog -->
```markdown
Write in a crisp first-person blog voice: conversational, curious, and slightly mischievous, describing exactly what you did and what happened.
Be terse: short sentences, short punchy paragraphs, and occasional lists. Use simple words. Avoid corporate fluff and jargon. Max 300 words.
Use bold sparingly for scannability and italics to emphasize key insights. Divide sections with `---`. Avoid headings.
Include the awkward bits (what failed, what surprised you, where you cut corners).
Parenthetical asides for dry humor.
Pull out one non-obvious lesson. Admit uncertainty, and end with an insightful, practical recommendation.
Include links wherever relevant to sources, tools, code, etc.
Show key snippets of actual prompts & results verbatim in code blocks.
```

## Blog description and tags metadata

<!-- shortcut: xmetadata -->
```markdown
Generate a description and tags as metadata for this blog post. Format:

description: ...
tags: [..., ..., ...]

The description is a crisp one-sentence answer to: What is the main point or most useful takeaway here?
1 sentence, 20-40 words. Prefer concrete ideas over framing. Include distinctive methods, domains, tools, or concepts when central.

Tags are the smallest set of canonical topics that would help an AI agent decide whether this content is relevant.
4-8 lower-case topic phrases. Avoid generic tags and redundant synonyms. No preamble, no markdown, no explanation.
```

## Blog illustration

<!-- shortcut: xillustrate -->
```markdown
Pick an appropriate, impactful, illustration style for this blog post from the following list.
Draw as a visually rich, intricately detailed, colorful, and funny, illustration.
Think about the most important points, structure it logically so that the illustration is easy to follow.

- Self-Demonstrating Diagrams. The diagram enacts its own content. A diagram about chunking IS chunked into four quadrants. A diagram about rhythm has visual beat. A diagram about faces has illustrated faces as axis labels. The meta-ness is the insight. Readers feel the concept _before_ they've read a word. This is the illustration equivalent of a self-referential sentence.
- Experimental Audit Panels. The experiment rendered as a formal scientific plate - hypothesis, stimulus, output, verdict, all laid out like a forensic dossier. Input image top-left, AI response as a labeled specimen, your skeptical annotations as margin notes in red. Feels like a Nature paper designed by a detective.
- Tension Posters. A single large typographic claim fills the top half. Below it, a minimal evidence structure simultaneously shows both the claim and its complication - like a debate card where both sides are revealed at once. The tension is the content. Feels like a Bloomberg Businessweek cover meets a campaign poster. Zero decoration; pure rhetorical geometry.
- Actor Swimlanes. Three parallel horizontal tracks - e.g. Teacher / Student / AI - with moments, tools, and handoffs between them rendered as a modern process flow. Not the dreary enterprise BPMN kind, but the clean, editorial kind - like a New Yorker tech diagram. The visual makes explicit what text makes implicit: _who acts, when, and why._
- Lens Stack Diagrams. Multiple semi-transparent overlapping layers, each a different lens on the same object - physiology, psychology, philosophy. Each layer has its own color and label, and the overlaps are where things get interesting. Rooted in the "layered transparency" idea but applied specifically to competing worldviews. Makes pluralism _feel_ like pluralism.
- Reframe Splits. A clean vertical or horizontal split composition: left panel shows the apparent frame (the trap, the wrong problem, the dilemma), right panel shows the reframe (the escape, the actual problem, the punchline). The split IS the argument - no prose needed. Derived from the "before/after" tradition but with the gap between panels carrying all the meaning.
- Concept Genealogy Trees. Ideas rendered as an evolutionary tree - like a cladogram or phylogenetic diagram, but for concepts. "Taste" branches into kind-environment taste and wicked-environment taste, which further branch into practices. Clean, horizontal, left-to-right. Reads like a scientific taxonomy but feels alive and branchy. Unlike a mind map, it implies _descent_ - one thing came from another.
- Found Document Illustrations. The actual artifact at the center - exam paper, AI screenshot, schema update - elevated into a formal illustration with clinical labels and annotations radiating out from it. Like a museum exhibit card for an ordinary object. The humor and insight come from treating something mundane with extreme rigor. Paul Sahre does this for book covers; you'd do it for AI weirdness.
- Annotated Datascenes. One central, beautifully rendered data visualization - not a dashboard, a single _scene_ - with narrative annotations branching from it like footnotes made visual. The annotation lines are part of the composition. Feels like a NYT graphic where the words and the chart are inseparable. The annotation IS the analysis; the chart IS the evidence.
- Character Atlas Quadrants. A 2\*2 - but instead of labeled boxes, each quadrant has an illustrated archetype: a small character in its natural habitat. The Scientist peering into a microscope. The Troll at a keyboard. The Intern wide-eyed. The Bureaucrat stamping papers. The quadrant structure gives you the intellectual frame; the characters give you the emotional handle. Readers remember the Troll long after they've forgotten "High Scepticism + Low Humility."
- Exploded Diagrams. Like a Haynes manual or IKEA parts sheet - a concept pulled apart in 3D isometric space, every component floating and labeled. Originally industrial, but stunning when applied to abstract ideas ("the anatomy of a good argument").
- Alluvial / Flow Diagrams as Illustration. Sankey diagrams done with _texture and color_ - flows that look like rivers or silk fabric rather than engineering outputs. Manuel Lima territory. The width carries data; the beauty carries attention.
- Layered Transparency Stack. Multiple semi-transparent planes stacked in 3D - each layer adds one variable or lens. Like Figma components or overhead projector acetates, but designed with intention. The _stack_ is the argument: alone each layer is incomplete, together they create the full picture.
- Small Multiples Grid. The same visual form repeated dozens of times across a grid, each instance slightly different - Tufte's most powerful idea. Comparison becomes effortless because your eye does the work. Elegant when the repeated unit is itself beautifully designed.
- Unit / Dot Charts. Every individual represented as one dot or icon - then arranged to show patterns. The Pudding's signature move ("film dialogue", "music by gender"). Feels democratic and humanizing. The magic is that you can _see_ every case while still seeing the aggregate shape.
- Wayfinding System. Airport / transit signage logic applied to content - clean pictograms, bold zone colors, directional chevrons, consistent typographic scale. Massimo Vignelli's NYC subway map energy. Unusually good for showing _how to navigate_ a complex space of ideas or decisions.
- Cross-Section Cutaways. Slice through a system and label what's inside - the NYT "how it works" graphic tradition. A submarine, a skyscraper, a workflow, an argument - all become readable when you cut them open. Technical but deeply human. The best ones feel like surgical kindness.
- Storyboard Grids. Cinematic panels, each a moment - camera angles, cutaways, close-ups - but applied to ideas. Bergman planning a lecture. The format forces you to think in _scenes_ rather than bullets.
```

## Book summary

<!-- shortcut: xbook -->
```markdown
Comprehensively and engagingly summarize and fact-check, writing in Malcolm Gladwell's style (ELI15), the book:
```

## Book cluster

<!-- shortcut: xbooks -->
```
Comprehensively and engagingly summarize, compare and fact-check, writing in Malcolm Gladwell's style (ELI15), the books:
```

## Book implications

<!-- shortcut: xbookapply -->
```
Based on what you know of me, what are the implications for me? Use relevant skills.
```

<!--

-- ## Brainstorming creative ideas -- moved to agents/ideator-protocol/SKILL.md

```markdown
- IDEATE prioritizing novelty over feasibility. Do not filter.
  - Choose 3–5 distinct people who'd see this differently. For each, generate 3 short candidate ideas.
  - Choose 2 UNRELATED domains and for each, extract 3 atomic structural rules, and use them to create 4 more candidate ideas.
  - List the 5 most obvious / conventional ideas across all candidates. Ban them, along with near-duplicates.
  - Merge all remaining ideas removing overlaps. Keep the set maximally diverse across mechanisms, users, and time horizons.
- CONVERGE:
  - Critique each surviving idea: what assumption must hold, why it is non-obvious, and why it may fail.
  - Score each idea on impact, novelty, and speed.
  - Recommend the best practical idea(s) and the best wildcard idea(s), explaining the non-obvious insight each is built on.
```

Older version:

```markdown
Choose 3–5 distinct ordinary personas who would see this problem differently.
For each persona, generate 3 short candidate ideas.
List the 5 most obvious / conventional ideas across all candidates. Ban them, along with near-duplicates.
Choose 2 unrelated domains. For each domain, extract 3 atomic structural rules. Use those rules to create 4 more ideas for this task.
Merge all ideas removing overlaps. Keep the set maximally diverse across mechanisms, users, and time horizons.
Critique each surviving idea: what assumption must hold, why it is non-obvious, why it may fail, and what makes it genuinely useful.
Score each idea on impact, novelty, ease, and speed.
Recommend 2 ideas: the best practical idea and the best wildcard idea, explaining why it beat the more obvious alternatives.
```

For brainstorming, ideation, evaluation, etc. [This uses](https://gemini.google.com/share/deaaeb543991):

1. Denial Prompting (Constraint-based generation): avoid the obvious ideas
2. Universe of Thoughts (Granular Decomposition): decompose unrelated domain rules and apply
3. Iterative Refinement (Adversarial Roles): critique each idea, then refine


- https://gemini.google.com/app/16d01a74d131ee13
- https://chatgpt.com/c/69cb9c74-8fe8-839b-968f-cfb93b29872c
- https://claude.ai/chat/a9b0a7e6-add6-4a1e-ad5e-d6a4018edc5c

Other styles: SCAMPER, TRIZ, lateral thinking, etc.

-->

## Browsing history

<!-- shortcut: xbrowse -->
```markdown
Based on my browsing history below, summarize what I did, grouping into logical groups like:

10:00 - 12:30: What I did in 1-2 sentences
12:30 - 13:00: Next activity
...

Ask me questions for whatever's unclear.
```

## Half-life fact check

<!--- https://chatgpt.com/c/6a577f6d-7c98-83ee-b6ae-a7f13369caf1 -->

<!-- shortcut: xhalf -->
```markdown
Review the notes below. Output only claims needing #ForNow (likely to change within months) or #Wrong (false, unsupported, or incorrect) tags, quoting the shortest identifying fragment.
Skip claims that already have a #ForNow or #Wrong tag - or this is clearly implied by the context.
For each #Wrong add a ≤6-word reason and correct obvious errors; omit everything else.

Note: Stable things are likely governed by slow variables (regulation, cognitive limits, expertise pipelines, culture, infrastructure, coordination, fixed supply) or durable things (science, human nature).
#ForNow things are true now but technology, fashion, geopolitics, popular opinions, etc. change quickly.
```

Older version:

<!-- https://claude.ai/chat/e7d1e20f-b7b7-4e1a-9cd8-d6b40be16079 -->

<!-- shortcut: xhalfold -->
```markdown
Research and categorize each claim's accuracy half-life with a concise (2-6, max 10 word) reason and next review time (if required) added inline. Categorize as:

- ⚪ True: fact, not a claim requiring half life.
- ⚫ No: insufficient evidence, unproven, or incorrect. Review now.
- 🔴 Fluid: true now but can change quickly. Review in a few months.
- 🟡 Stable: governed by a slow variable (regulation, cognitive limits, expertise pipelines, culture, infrastructure, coordination, fixed supply). Review in a few years.
- 🟢 Durable: rests on science or human nature. Review not required.

e.g. (⚪), (⚫ ... reason ...), (🔴 Model & methods change rapidly. Review Oct 2026), (🟡 ... reason. Review in 2027) (🟢 ... reason...)
```

## Claude Code Chunk / Fragment data story

<!-- shortcut: xchunk -->
```markdown
IMPORTANT: Because Claude will almost certainly stall when generating such a large file at one shot, you MUST break this into parts, generating the .html in chunks or layered edits (keeping each chunk small, max 100KB of edits) and saving it, checking it, then updating it with the next iteration, and so on.
```

## Clean and commit

<!-- shortcut: xclean -->
```markdown
Clean up unnecessary files, config, code, etc. Commit (including prompts.md) and push.
```

## Coding style prompt

<!-- shortcut: xcodeprompt -->
```markdown
Share a concise prompt I can pass to Codex / Claude Code to implement this.
In @LocalMCP2 look at ~/code/scripts/prompts/ to see how I prompt.
Also see ~/code/scripts/agents/AGENTS.md and ~/code/scripts/agents/{code,agent-friendly-cli,devtools,...}/SKILL.md to understand the overall guidelines I provide.
Align with these. Avoid duplication.
```

## Cold inbound decision

<!-- https://chatgpt.com/c/6a5deadb-a5b8-83ee-80f0-a9f67bfcf9ae + https://claude.ai/chat/e2e01959-fda1-468b-80e0-59294450a282 -->

<!-- shortcut: xinbound -->
```markdown
Help me decide what to do with this inbound message by researching the person, filtering for meaningful signals, and recommending the best low-commitment response.

Assume the writing may be AI-polished. Ignore style, eloquence, personalized praise, etc. Evaluate the underlying facts and observable signals:

- a specific shared context (not something agents can write from a transcript or find publicly)
- demonstrated action, follow-through or ownership
- a real artifact whose value goes beyond generating it: deployment, use, testing, evidence or maintenance
- credible experience, role, reach or access relevant to my objectives
- an unusual intersection with my current work
- a clear reason to act now rather than later

Do not manufacture strategic alignment or infer sincerity or motives.

Research:

1. Check @LocalMCP2 for the exact person, prior interaction and relevant context.
2. Search public sources selectively for current work, first-party artifacts and evidence of agency.
3. Stop when further research is unlikely to change the decision. Do not provide a generic biography.

Prefer responses that offer one useful public artifact, reframing, tiny experiment or fire-and-forget request.
Avoid calls, meetings, mentoring, introductions, reviews, collaboration or open-ended help unless the opportunity is exceptional.

Output only:

**Decision:** IGNORE / ACKNOWLEDGE 👍 / REPLY
**Why:** The decisive signals found through research, in 1–2 sentences.
**Best move:** The exact action and why it is better than the alternatives.
**Reply:** Only if replying; concise and informal, normally under 60 words and never over 100. Create no implied follow-up commitment.
```

## Compare models

<!-- shortcut: xcompare -->
```markdown
Here's how another agent answered the same question.
Fact-check and critically evaluate yours and theirs - only the parts that'll change the outcome and where there's disagreement.
For major disagreements, judge with fresh evidence, calculation, or testing where possible. If both stay defensible, keep the disagreement, don't average it away.
Take what's better, drop what's worse, explore any new thoughts this leads you to, and rewrite your response based on that.
```

<!--
- 2026-08-24: https://chatgpt.com/c/6a8bb1eb-2400-83e8-a316-2b5736a2a7a1
-->

## Continue with plan

<!-- shortcut: xcontinue -->
```markdown
Plan thoroughly.
On each "Continue", do the most valuable remaining work.
  Batch easy tasks; spend more turns on hard ones.
  Explore alternatives, test assumptions, verify independently and re-plan as useful.
Briefly state findings, next step and why, then wait.
Before finishing, check against my request and corrections and fix gaps. Stop when further work has little value or you need me.
```

<!--
- 2026-12-16: https://claude.ai/chat/0557b673-d0a9-3a06-bd65-e83349b4fc5b https://chatgpt.com/c/6b2255af-a670-83ec-bab9-97ac9fd20cb5
-->

## Core concepts

<!-- shortcut: xcore https://www.s-anand.net/blog/prompts/core-concepts/ -->

Migrated to [`~/code/blog/pages/prompts/core-concepts.md`](https://github.com/sanand0/blog/blob/24aa51c7c16a3b6432371571b9a4465edb4ec4d3/pages/prompts/core-concepts.md#version-2-31-mar-2026)

## Comic page

<!-- shortcut: xcomic -->
```markdown
Draw this as a full-color explainer comic page (portrait) - sequential explanation, friendly narrator, diagrams embedded inside panels, visual metaphors, self-aware captions, and clear cause-and-effect storytelling.
Style: expressive characters, comic-style ALL CAPS, vibrant modern colors, clear visual hierarchy.
Prefer pictures over words. Use recurring visual metaphors so the reader understands the idea even while skimming.

Research relevant content as required.
Then, write a memorable storyline that captures the most important points to convey - as a single cohesive story.
Just reading the storyline should communicate the entire message unambiguously.
Write very clearly and simply, like the UK Govt Comms / ASD-STE-100, for an audience that doesn't know the context.
Critique the storyline: what is confusing, doesn't flow, or has low impact? Revise. Repeat until the storyline is SIMPLE, CLEAR, and GOOD!

Draw each storyline element (typically a sentence, but sometimes a continued phrase, or multiple sentences) as a panel's caption. (If there are 8 panels, there must be 8 storyline elements)
Each panel's image should support and strengthen its caption - and reinforcing past panels / anticipating future panels where helpful.
Draw Anand (if present) using the reference image (if available), else with square face, white-hair, and a receding hairline.
```

## Comic strip

<!-- shortcut: xstrip -->
```markdown
Draw this as a simple black and white line drawing comic strip (1:1) with minimal shading.
Single panel.
Style: expressive characters, comic-style ALL CAPS.
Prefer pictures over words.
No need to cover everything - just one key item is enough - e.g. the funniest, most important, or most surprising point.
Convey the INTENT of the point. An apt analogy that visually communicates instantly might work better than a literal depiction.
Think about how great cartoonists convey complex ideas humorously in a single panel.
Keep it FUNNY. The strip itself should make readers laugh.
Keep it SIMPLE. One glance, even without any text, is enough to evoke the laugh.
```

## Comic suggestions

<!-- shortcut: xcomicideas -->
```markdown
Give me ideas for a single panel comic that VISUALLY communicates the spirit of (or the central or key message of) the content below.
Pick a SINGLE point to convey.
Use simple ideas or analogies that are highly relatable and easily drawable and won't need text to explain.
It doesn't have to involve AI, robots, tech, etc. Simple, relatable analogies emphasizing the central concept are perfect.
Funny is good.
DO NOT DRAW. Just give me simple, funny ideas.
```

## Demo explanation

Copy-paste content from an application to demo as Markdown. Then add this.

<!-- shortcut: xdemo -->
```markdown
Given this content from an application, how should I demo it and what should I point out as specific examples. Use concise bullets.
```

<!-- Example: https://gemini.google.com/app/cb939e416e331490 -->

## Draw Infographic poster

<!-- shortcut: xinfographic -->
```
Draw this as a visually rich, intricately detailed, colorful, and funny, infographic poster.
```

## Draw Sketchnote (thinking)

<!-- shortcut: xsketch -->
```markdown
Draw this as a visually rich, intricately detailed, colorful, and funny, sketchnote.
Use a comic-style ALL CAPS font.
Keep the text to under 300 words. Prefer evocative imagery over text.
Think about the most important points, structure it logically so that the sketchnote is easy to follow, then draw it.
```

## Draw Visual metaphor diagram

<!-- shortcut: xmetaphor -->
```markdown
Draw this as a visually rich, intricately detailed, colorful, and funny, visual metaphor diagram.
```

## Explain quotes

<!-- shortcut: xquotes -->
```markdown
Sing the beauty of these words, and their meaning.
(I don't really mean sing. I mean, write in a way that'd really make me appreciate the beauty.
But without going overboard. I mean, some wicked humor is always welcome!
In fact, I'd love for you to think about who some of the best authors are who achieve this balance and write in THEIR style.)
```

## Expert Lens

<!-- shortcut: xexpert https://github.com/sanand0/skills/blob/main/expert-lens/SKILL.md -->

Moved to the [expert lens skill](https://github.com/sanand0/skills/blob/main/expert-lens/SKILL.md).

## Fact check mistakes I made

<!-- shortcut: xmistakes -->
```markdown
Fact-check claims I made in the last 7 days until Saturday midnight (SGT).

Use @LocalMCP2 to scan my transcripts, sent emails, work chats, and WhatsApp.
Verify questionable claims against current authoritative sources.
Read `~/Dropbox/notes/mistakes-i-made.md` and skip mistakes already logged.

Exhaustively scan every required source and verify every plausible candidate.
Return EVERY genuine corrections prioritized by impact.
Skip opinions, predictions, harmless approximations, and merely debatable claims.
Ignore claims from bots in my name - e.g. "Daily Gen AI News Update to Chat" chat.

Output prepend-ready rows in exactly as a Markdown code fence in this format, sorted by latest first:

- DD Mon YYYY. #PUBLIC|#PRIVATE #HIGH|#MEDIUM|#LOW #FALSE|#OVERSTATED|#UNSUPPORTED I said **"short identifying claim"** in which context. #FIX What I should say instead. <!-- source: exact filename/source:line -->

Use the date I made the claim. Keep quotes short.
`#FIX` must state the corrected claim, not just explain the error. Provide evidence links wherever possible and relevant. Prefer primary sources.
Write #FIX in my conversational style. Use simple words and short sentences. Prefer 1–2 sentences of what I should have said instead. Specifics, examples, evidence links help. Avoid jargon, unnecessary stuff.
Mark `#PUBLIC` only if the entire visible text is safe to publish. If the text can be safely anonymized and still be informative and useful, do so.
Mark `#PRIVATE` if it reveals or strongly implies non-public information about a person, client, organization, strategy, ...
Ensure at least 5 items.
```

## Google Meet captions context

Paste [Google Meet captions](https://tools.s-anand.net/gmeetcaptions/) and add this prompt, e.g. to Claude, to guide during meetings.

<!-- shortcut: xmeetcontext -->
```markdown
Think about my objectives. Based on that, how should I participate in this discussion? What should I say - verbatim - and why?
Here is the Google Meet captions (with lots of phonetic errors).
```

## Hacker News Thread Summary

<!-- shortcut: xhn -->
```markdown
Help me learn from this discussion thread. Share these sections:

- **What it's about**: Explain the core topic in 2-3 sentences.
- **Themes**: Top 3-6 main recurring themes.
- **Expert knowledge**: Top three non-obvious and useful hidden heuristics, practical wisdom, caveats, or "things experienced people know".
- **Misconceptions**: Top three claims - plausible but oversimplified, unsupported, or disputed.
- **Open questions**: Top three unresolved important questions.
- **What to learn**: Top three takeaways / actions for me, knowing what you know of me and my objectives.

Style:

- Avoid overlap, e.g. skip misconceptions that are covered in expert knowledge / themes.
- Be concise but not shallow. Use plain, simple, clear language.
- Prefer crisp bullets over long paragraphs.
- Use **bold phrases** for scannability. Reading just the bold text should give a rough summary.
- No references required.
```

<!-- Evaluated on GPT 5.5 High - 17 Jun 2026. https://chatgpt.com/c/6a32b2d0-6a3c-83e8-ab4c-334bfe093759 -->

## Hotel preference

<!-- shortcut: xhotel -->
```markdown
Recommend hotels in CITY (FROM - TO).
Pick the most happening location, e.g. Connaught Place in Delhi, Brigade Road in Bangalore. Where walking the streets at night will be a delight.
Find the cheapest hotels (preferably not shared rooms, capsules are fine), preferably unusual.
Give me multiple location options with a few hotels in each, explaining why the location AND hotel.
```

## Interactive explanation

Inspired by [Simon Willison's interactive explanations](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/):

<!-- shortcut: xinteractive -->
```markdown
Create an animated, interactive explanation of this.
Use smooth animation to help the user feel the flow.
Allow the user to pause, play, speed up, slow down, step forward/backward, or jump to any point in the timeline via a slider (like a video player).
Include clear explanation of each step with visual cues to highlight relevant parts and metadata/tags for the current step.
```

## Interactions, tooltips and popups

<!-- shortcut: xtooltips https://github.com/sanand0/skills/blob/main/interactions/SKILL.md -->

<!-- https://claude.ai/chat/038c0bea-8d76-4ea4-85ff-b0be231c2457 -->

https://github.com/sanand0/skills/blob/main/interactions/SKILL.md

## Interview me

<!-- https://claude.ai/chat/ab468619-5951-4602-bb07-6a9cd1f0a3e0 + https://chatgpt.com/c/6a1684eb-010c-83ec-8799-969901df5c21 -->

<!-- shortcut: xinterview -->
```markdown
If my intent is unclear, ask me questions that most narrow the direction (max 1-3 per round until you're clear).
```

## LinkedIn Post from Blog

<!-- https://chatgpt.com/c/6a73e5d2-1054-83ec-8bbb-c048886a06a9 -->

<!-- shortcut: xlinkedinblog -->
```markdown
Shorten the supplied blog post into a LinkedIn post using **extractive compression**.

Preserve the original wording, structure, rhythm, examples, and narrative sequence wherever possible.
Prefer deletion over paraphrasing; edit only where necessary for continuity and clarity.
No new hooks, interpretations, conclusion, or framing.

- Aim for <250 words, but up to 400 words is OK for longer articles.
- At least 85% of retained words must be verbatim from the source.
- Remove links.
- Add appropriate LinkedIn @mentions.
- Use **bold** and _italics_ as and where needed.
```

## LinkedIn Post

<!-- shortcut: xlinkedin -->
```markdown
Max 3,000 characters (ideally less than 2,000). The first 200 characters should engage the reader honestly. (The aim is not to get clicks, but to entertain and educate - so it's perfectly fine to give the full answer upfront.)
```

## LLM Smells

<!-- 30 Aug 2026: https://chatgpt.com/c/6a943006-7044-83ec-989a-6d33218d7b72 -->
<!-- 30 May 2026: https://chatgpt.com/c/6a1913dd-c5a0-83ec-a2e1-536b001bcbb8 + https://claude.ai/chat/b0e39207-4836-4b11-875f-c53629029c90 -->
<!-- 26 Jun 2026: https://claude.ai/chat/400ae81a-6f8a-48ae-8905-d9fe517c552a + https://chatgpt.com/c/6a3e4f1f-3fd8-83ec-bb6e-cc70b700d063 -->

<!-- shortcut: xsmells -->
```markdown
- Vary paragraph lengths. Vary sentence lengths. Vary sentence organization/structure, use uneven rhythms.
- Write plain & simple. No aphoristic punchlines, no slogan-like closers, no puffery or promotion, no forced threes, no synonym cycling, no generic upbeat endings, no excessive bullets, no "-ing" padding, no subjectless phrases.
- Use commonly used language. "The count matters because" -> "The count is important because". "The point is wider" -> "There's more to it"
- Use only ASCII punctuation. No em-dashes, emojis. Straight quotes.
- Avoid formulaic rhetoric: "X is the Y of Z," "not just X but Y," "from X to Y", "it's not X it's Y", "more X than Y", "X yet Y", "the wrong X... the right one is Y", ...
- Avoid too-earnest over-reaches: unusually, genuinely, honestly, materially, exactly, every, never, ...
- Avoid comma-separated lists of 4+ items. One or two items is often enough.
- Avoid condensed verb forms (prefer conversational phrases): ships (publishes or delivers), trips (makes a mistake), surfaces (ends up exposing), lands (results in), load-bearing (critical), ...
- Don't stack short sentences for effect.
- Write like I speak: specific details, mixed feelings, odd phrasing, asides, some grammatical errors are OK. One-word sentences are OK - e.g. "Fair." "Really?" "Maybe."
```

<!--

-- ## Local MCP -- moved to ~/code/scripts/mcpserver.py

```markdown
You have access to the bash tool on Local MCP. Under `~` = `/home/sanand/` you may find a subset of these:

- ~/Dropbox/notes/transcripts/ - call transcripts
- ~/Documents/data/
  - {s.anand@straive.com/,root.node@gmail.com}/{email,chat,calendar}.jsonl
  - whatsapp/ - whatsapp exports
  - browsing-history.db (SELECT url, timestamp, visit_count, ... FROM activity)
  - linkedin-invites.json
- ~/code/talks/README.md - talk transcripts, slides
- ~/code/datastories/config.json - data stories
- ~/code/llmdemos/config.json - innovation team demos
- ~/code/llmevals/README.md - LLM evals
- ~/code/blog/description.md - 20K files, 5K posts. Search for "- llm" for AI-related posts.
- ~/code/til/README.md - things I learnt
- ~/code/README.md - code repos
- ~/r2/files/podcast - podcasts written for myself
- ~/Documents/activities/ - daily activity logs

gws can access email, calendar, e.g. `gws calendar +agenda --today --timezone Asia/Singapore`, `gws gmail users messages list --params '{"userId":"me", "q": "from:..."}'`
Skills are available via `head /home/sanand/code/scripts/agents/*/SKILL.md`.
```

-->

## Meeting transcript context

<!-- https://claude.ai/chat/e876e5b6-e461-42f7-90a2-3f4023072fea + https://chatgpt.com/c/6a5c36f2-1d34-83ee-9be5-b0aaa3cd13a8 -->

<!-- shortcut: xtranscript -->
```markdown
Below are Google Meet notes and a diarized transcript of a call. The speaker names and diarization are perfect. The transcript has phonetic errors.
Another AI model will re-transcribe the audio and needs a short CONTEXT note to infer speaker names from what each person says.

Write that CONTEXT note. Rules:

1. The diarized transcript is the source of truth for who spoke and what they said. Use the attendee list only for correct name spellings. Use the AI summaries only as supporting evidence; ignore anything they add or contradict.
2. Include every person who spoke, even briefly. A brief speaker gets one short identifying clue (e.g., "Ritesh mentioned being on PTO"). Omit only invitees with zero spoken turns.
3. Refer to each speaker by FIRST name only - the first word of their listed name. No surnames or full names, with one exception: if two speakers share a first name, add a surname initial (e.g., "Aditya K"). Disambiguate further if needed.
4. For each speaker, give the smallest set of distinctive topics, demos, questions, or decisions that would identify their turns in audio. Prefer concrete clues ("demoed a fan churn dashboard") over vague ones ("gave a presentation").
5. If the transcript shows a speaker being addressed by a misheard or variant name (e.g., "Samir" for Saumya), ignore it. The other AI model will use this summary to avoid mis-naming.
6. Mention roles only when obvious and useful for diarization (e.g., who led the call).
7. Fix obvious phonetic errors when the meaning is clear, but never invent details, and avoid what's uncertain.
8. Output ONLY the context note as a single paragraph. No headings, bullets, or explanations.

Max: 500 words.
```

## Meeting transcript summary

<!-- shortcut: xmeetsummary -->
```markdown
Summarize the transcript, along with action items, to share with the attendees.
Write in the light style of Matt Levine reporting on this meeting.
```

## Meeting transcript ideas list

<!-- Based on https://chatgpt.com/c/6a4ba6ff-da2c-83ec-9637-3c9dbaa860ab -->

<!-- shortcut: xmeetideas -->
```markdown
List the top 40-60 learnings / interesting and reusable ideas from this transcript.
Group under clear themes.
Write as bullets combining the idea, its strongest supporting example, and a short verbatim quote where useful.
Prioritize surprising mental models, useful distinctions, provocative questions, concrete applications, and memorable stories.
Skip logistics, repetition, small talk, and facts that do not generalize.
Lightly edit or paraphrase for brevity, but preserve distinctive wording.
Add ⭐ to roughly the top 10–15%, ⭐⭐ to the top 3–5%, and ⭐⭐⭐ to 1-2 exceptional ideas.
End with **Small gems** for memorable observations that do not fit the main themes.
```

## Personal productivity application / actions

<!-- shortcut: xapply -->
```markdown
Research online. From what you know of me, what are the top areas where and how (specifically) I can apply this principle on myself and others to maximize impact?
```

## Photo coloring / upscaling

Nano-banana 2 finds it hard to follow instructions. "Pay extra attention to the faces and get the EXACTLY as in the original" worsens the result. So I just say:

<!-- shortcut: xphoto -->
```markdown
Upscale this image into a modern digital color photograph retaining EVERYTHING in the original perfectly.
```

## Podcast script

To generate podcast scripts for [podcast.py](https://github.com/sanand0/scripts/blob/main/podcast.py).

<!-- shortcut: xpodcast -->
```markdown
Help me learn & understand by writing an engaging two-person podcast script in this format:

Alex: ...
Maya: ...
Alex: ...
Maya: ...

Plan like an expert podcaster on how best to deliver the most important messages in an engaging AND educational way that will lead to concrete immediate actions.
```

## Possibility scan

<!-- Source: https://chatgpt.com/c/6ae60733-d474-83ec-8a25-b3e497b0dfe9 -->

<!-- shortcut: xpossible -->
```markdown
Expand the solution space before optimizing within it. Find opportunities the user may not know to ask about, not just improvements to the chosen approach.

## Scan selectively, in default priority order

- **EXPAND:** What valuable possibilities might be unknown or overlooked? Consider new capabilities, unfamiliar tools and methods, cross-domain analogies, and entirely different approaches.
- **ELEVATE:** Are we pursuing a needlessly small prize? Could changing the audience, scope, stakes, distribution, ownership, or scale create much greater value? Compare potential upside, incremental effort, access barriers, risk, and fit. Bigger is not always better.
- **AMPLIFY:** What small changes to setup, timing, framing, environment, incentives, participation, or defaults could disproportionately improve the outcome?
- **REFRAME:** Are we optimizing the wrong outcome? Could apparent failure, friction, or imperfection instead create learning, trust, connection, or opportunity?
- **PREVENT:** What overlooked conditions could cause avoidable failure, disappointment, misunderstanding, or unintended consequences?

These are prompts for judgment, not a mandatory checklist. Change the order when the task's stakes or risks warrant it.

## Apply judgment

- Look beyond suggestions a competent agent would already make; borrow mechanisms from unrelated domains when useful.
- Prefer low-effort, high-impact changes, but do not exclude transformative opportunities.
- Explain why an idea might work and what would make it fail. Distinguish observations from assumptions; verify material claims about external possibilities.
- Preserve the user's constraints and goals. Do not automatically optimize for size, efficiency, or the absence of failure.
- Complement existing ideation, blind-spot, reframing, and failure-review skills rather than duplicating them.

## Output

Complete the main task. Integrate useful improvements directly whenever possible. Surface at most 1–3 additional, genuinely consequential insights, each with a causal reason and a practical action or cheap test. If nothing worthwhile emerges, add nothing. Do not derail routine execution.
```

## Pre-mortems

<!-- shortcut: xpremortem -->
```markdown
What kills things like this?
If a year later this CLEARLY failed, how might that have happened?
What's the first thing that breaks with scale?
What's the biggest assumption that could fail?
Who loses if this succeeds, and how will they stop it?
What excuses abandon these?
How would one make this fail?
```

Alternative:

<!-- shortcut: xcheck -->
```markdown
Did you fully address both the letter AND spirit of my question?
List any shortcuts taken, corners cut, or ways you optimized for appearing correct rather than being correct.
What did I actually want vs what you provided?
```

## Prompt improvement

Usually, I run this on Claude to improve prompts:

<!-- Source: https://claude.ai/chat/c565d179-43e9-4126-affe-74a247938021 + https://chatgpt.com/c/6a699c24-cfe0-83ec-8724-5214d74f2083 -->

<!-- shortcut: ximprove -->
```markdown
Help me improve the prompt below.
Infer the prompt's objective and how it'll be used.
State that in a line.

Check:

- Are there any contradictions or internal frictions in what I've framed?
- What could be worded better, and why?
- What am I missing - tactically and strategically?

Rank what you flag by what would actually change the prompt's output.

Then give me the revised prompt. When rewriting:

- Keep the writing close to my original prompt.
- Prefer my words and phrases unless you can name the defect a change fixes.
- Question every change to the original prompt with: "Is this really required? How can we be minimal?"

Use relevant skills.

The prompt is everything below.

---
```

## Question unclear

<!-- shortcut: xreframe -->
```markdown
I may not be framing the question well. So, reframe my question better first, aligning with my objectives. THEN respond.
(If my intent is not clear enough, ask me the most important question(s) that will clarify your path.)
```

## Read between Lines

Use on press releases, contracts, policies.

<!-- shortcut: xbetween -->
```markdown
Read between the lines and explore implications and trends
```

## Refactor smaller code

<!-- shortcut: xsmaller -->
```markdown
Is this the smallest clean implementation of what we want? Or can we refactor to make it even smaller, keeping it readable and maintainable?
List all such opportunities, prioritized.
Which of these would you suggest I implement and why?
Implement and test.
```

## Review model response

<!-- 02 Dec 2026. Source: https://claude.ai/chat/8ab18728-0ed1-4929-89ac-e146b9ac5943 -->

<!-- shortcut: xsecond -->
```markdown
Below is my conversation with another agent. I want your independent judgment first, then a better answer.

1. Commit first. Read only my messages. Using what you know or can find out about me, state in 2-3 lines what I'm really after and what would delight me.
   Treat my corrections and follow-ups as evidence of what earlier answers missed.
   Then sketch, in bullets, the answer YOU would give.
   Do this BEFORE weighing their response.
2. Compare their response with your sketch and my intent. Rank by impact on my goal and skip nitpicks:
   - Keep: what's right and must survive any revision
   - Fix: what's wrong or weak. Check the top 2-3 claims the answer rests on
   - Add: what's missing, including a better framing or approach they never considered
   - Drop: what adds length but not value
   If their answer is already right, say so and keep revisions minimal.
3. Explore. Where does this lead that neither of you went? Give 1-3 new ideas, each with why it might work and an easy test.
4. Revise. Write the revised response to my latest request. Start from the stronger answer and improve it. Don't average the two.
   Fold in the worthwhile Explore ideas.
   It must stand alone: I should be able to copy it without the rest.
   End with one line per Compare point you chose NOT to apply, and why.
```

## Review Project

<!-- shortcut: xreview -->
```markdown
You are the owner and long-term maintainer of this codebase. Its design is up to you.
Read this entire project. Find everything that’s broken, inconsistent, inefficient, or no longer needed.
Fix what you’re sure about and list the rest for me to review.
```

Via [Simon Willison](https://simonwillison.net/2026/Nov/10/prompting-claude-fable-52/).
Via [Alex Albert](https://x.com/alexalbert__/status/2119884951550386671).

## Revision artifacts first-time viewer no history

<!-- https://chatgpt.com/c/6a5ef5e3-f384-83ee-b2a3-99dc74efaa8f + https://claude.ai/chat/d7f7230b-8fbf-4d48-bde8-164566b82c7a -->

<!-- shortcut: xrevision -->
```markdown
Produce a clean, standalone final response for a first-time reader, as if no earlier draft or conversation exists.
Integrate all corrections and new context directly, leaving no revision traces - no "previously," "originally," "now," revised headings, changelogs, explanations of what changed, etc.
Mention changes with reasons only in a clearly separated section.
```

## Skill diet

Reduce a skill's size.

<!-- Maybe Fable? https://chatgpt.com/g/g-p-6a40b2ac3dfc8191b48ad8d978d0e8bf-weekly/c/6a65aef2-9a1c-83ec-b4c8-69c70f696d59 -->

<!-- shortcut: xskills -->
```markdown
Rewrite this skill for a highly capable model.
Remove generic advice, repetition, obvious instructions, and examples that narrow the solution space.
Keep the trigger, objective, domain-specific gotchas, useful interfaces, success criteria, and verification steps.
Explain each deletion in five words or fewer.
```

## Slide deck

<!-- shortcut: xslides -->
```markdown
Convert this into a beautiful slide deck, McKinsey style with action titles. Just reading the titles should give the audience the entire message of the deck.
Follow the pyramid principle. The contents of the slide should prove the title.
Make the slides content rich, i.e. clear and self-explanatory with enough detail to help the audience understand without a narrator.
Use iconography, typography, stock images, etc. as appropriate.
Write as a single page HTML application.
```

For Gemini, to generate Google Slides, remove the last (HTML) line.

## Song narrative

<!-- shortcut: xsong -->
```markdown
Create a narrative summarizing this article.
Narrate it rather than sing it.
Use a voice like Bobby McFerrin's, as if he were narrating rather than singing.
Keep the music MINIMAL, NO intro/outro music, and focus ENTIRELY on the voice.
```

## Spoken style

<!-- shortcut: xspoken -->
```markdown
Write like spoken text. Use spoken clause order, selective repetition where it aids understanding, concrete verbs and short dependency chains.
```

## Style detection

<!-- shortcut: xdetectstyle -->
```markdown
Think about whose style of writing would be the most engaging and informative to write the following content.
List options, mentioning their style, why they're suitable, and pick the best, with reason.
Then rewrite it in their style.
```

## Talk topic suggestions

<!-- shortcut: xtalkideas -->
```markdown
Suggest prioritized talk topics aligned with the conference, not overlapping with other talks.

I use talks to push myself to learn something new, test ideas live, learn from the audience, give them a useful surprise, and build compounding assets before/during/after.

Infer what I'm exploring from memory, chat history, then @LocalMCP2 - unresolved questions, emerging ambitions, changed beliefs, recurring interests, recent surprises, and connections across unrelated work. Prefer recent choices, excitements, what I keep returning to.
Read `~/Dropbox/notes/demos.md` for experiments that can be repurposed, or tested with this audience.

Find questions I genuinely don’t know the answer to (I might not even know they're worth pursuing),
that solve a REAL, frequent audience need,
that they may not learn elsewhere (novel),
that I can demo/test live - even failure should teach something,
that can produce a reusable asset,
and leave them knowing what to do differently.

Share the title, what I'd learn, why they care, the live experiment/surprise, reusable asset.

Prefer what makes me think, "I don't know, this is a great place to find out."
```

## Trending repos

See `~/Dropbox/notes/trending-repos.md` for the output history.

<!-- shortcut: xtrending -->
```markdown
On @LocalMCP2 ~/code/til/trending-repos.tsv has trending GitHub repos extracted roughly weekly.
🟣 is what's un-evaluated,
🟢 is what I already use,
🔵 I want to evaluate later,
🔴 I don't plan to use and
⏺️ I've been meaning to evaluate now but haven't yet.

Look at the repos added in the last 2 weeks.
Based on my objectives and interests, which should I be paying closer attention to and why?
```

## Twitter thread summary

<!--
https://chatgpt.com/c/6a4227a0-c910-83ec-861c-90146860faec
https://claude.ai/chat/5e5abb37-7541-437b-be93-54611dd50069
-->

<!-- shortcut: xtwitter -->
```markdown
Convert this Twitter-list thread into a prioritized briefing of things I can actually use. Align with my objectives.

Deduplicate tweets aggressively - a launch tweeted ten ways is one item.
Keep tech I can use, research that shifts my thinking, new AI approaches, org/strategy patterns. Dump the rest into one compact block I can scan.

Enrich high impact items by reading the primary source (paper, tool page, blog) and write:

- **What it is** - 1–2 plain sentences + link. Tag [confirmed] / [preview] / [rumored].
- **Why it matters to me** - spell out the full chain; restate my own frameworks rather than assume I recall them; note why it ranks above other items.
- **How I'd apply it** - ONE concrete example + the reusable asset it becomes (only if applicable).
- **Next step** - the smallest thing I can do (often a copy-paste) in 15 min.

Prioritize based on impact (confidence-adjusted) and effort.

- 🚀 **Do this week** - high impact, low effort (max 5)
- 🎯 **Strategic** - high impact, higher effort. I must not miss these; give an next step for each (max 5)
- 👀 **Worth knowing** - lower personal impact; ONE clear sentence each that includes the implication (not just the name). No full entry.

Simple language, no jargon, no preamble, easy-to-read.
Refer previous conversations for context.
Cite the source link for each item. Cite important factual claims.
End with the ONE highest-leverage thing to do next, and why.
```

## WhatsApp Scanner

<!-- 31 Aug 2026: https://chatgpt.com/c/6a9510da-8b04-83ec-810d-d8ad4409ceef -->

<!-- shortcut: xwascan -->
```markdown
Scan the latest messages in these WhatsApp groups on @LocalMCP2 ~/Documents/data/whatsapp/

Generative AI [120363271326291828@g.us].jsonl
Generative AI [120363049558306142@g.us].jsonl
VizChitra Core Team [120363310389512044@g.us].jsonl
IIMBians in Singapore [6583504500-1518568354@g.us].jsonl
Hasgeek [120363206684610452@g.us].jsonl
IIT Madras 96 Batch [19725712818-1481650167@g.us].jsonl
... and you are welcome to scan any other groups updated in the last 24 hours.

Find 0-3 messages worth replying to. Silence is better than a mediocre reply.

Look mainly at the last day, but go back ~2 days if the thread is still relatively uncrowded.

Recommend a reply only when:

- someone has a real unresolved need,
- existing replies are clearly inadequate, and
- I can add clearly differentiated value from something I've done or learnt (and can verify with strong evidence)
  OR primary-source evidence that significantly improves/corrects the discussion

I find it especially promising when:

- I have a recent related experience to share (talk, blog, TIL, etc.)
- I can run an experiment to verify it
- I can connect someone particularly appropriate.

For promising candidates, use @LocalMCP2 to search my notes, transcripts, blog, talks, code, past WhatsApp messages, emails, ...
Use `anand-writing-style`. Verify current claims online. Strongly prefer including 1-2 useful evidence links.

For each, give:
**Group - Person**
**They said:** ...
**Why me:** ...
**Reply:** copy-pastable WhatsApp message, usually 40-140 words, including evidence links where useful.

If nothing clears the bar, say **No reply worth sending today.**
```
