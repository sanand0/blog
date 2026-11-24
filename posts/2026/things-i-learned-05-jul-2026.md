---
title: Things I Learned - 05 Jul 2026
date: 2026-07-05T00:00:00+00:00
categories:
- til
description: I learned that practice beats explanation in teaching, attachment builds connection, and Claude Code rules and sub-agents can improve workflows. I also tested offline archiving and noted new AI tools, models, and MCP features.
tags: [llms, coding-agents, rss-feeds, prompt-injection]
---

This week, I learned:

- ⭐ How to teach so people learn better. <!-- https://chatgpt.com/c/6a48d8ac-4450-83ec-9fd9-13e30456215f -->
  - Make them do > Show > Tell. Workshop > Demo > Slides.
  - Let them ask, try, struggle, and commit first; explain next; help last. But only when they know enough to get part-way.
  - Make problems CONCEPTUALLY hard (not in language, visual, or procedure). But make sure instructions are clear.
  - Test their learning with a NEW case, immediately.
  - Measure learning. Can they recall it LATER, apply it ELSEWHERE, explain WHY, and know when they may be WRONG?
- Vogue runs an "In the bag" series where people pull stuff out of their bag, and audiences watching feel they KNOW the person. Depending on the setting, we might be able to help people "know" each other by curating several items. Here are a few ideas. <!-- https://claude.ai/chat/79ccb543-0c14-4519-8427-084203ccace7 -->
  - Physical: Bag, Wallet, Fridge, Drawer, Keychain, Remembered phone numbers
  - Mobile: Battery usage by app, Recent emojis, Text prediction for "Honestly, I just want to...", Autocorrect dictionary, Alarm labels / reminders, Saved Wi-Fi, Blocked/muted contacts, Contact favorites, Contact names, e.g. "Mom ❤️" vs "DO NOT PICK UP", Device / Wi-Fi names
  - Laptop: Open tabs (count, age), Recurring calendar events, /Downloads, Photos, Email drafts, Subscriptions, Kindle highlights
- Ownership and connections come from attachment, which can be created. If you name something, touch something, contribute to something in any way, it becomes yours. When people contribute to someone else's work and discuss it, they build a connection.
- According to both Claude and ChatGPT, if you had to pick one model for ideation / brainstorming, it _might_ be GPT 5.5. It's better for **divergent** generation: the broadest, most exhaustive pool of usable ideas. Fable 5 is better for deep creative judgment: reframing, finding structural flaws, recombining ideas. Opus 4.8 for responsive collaboration: a practical interactive partner, but not the demonstrated creativity leader. <!-- https://chatgpt.com/c/6a48a849-7dcc-83ec-bf72-07dec60bcc6f + https://gemini.google.com/app/70947d8b2e4ed9c6 + + https://claude.ai/chat/dee98172-76c7-44f6-aeed-6f69f2737248-->
- Claude Code supports [rules](https://code.claude.com/docs/en/memory?#organize-rules-with-claude/rules/) which are _exactly_ like a CLAUDE.md but support a `paths:` YAML metadata - so they'll be read only when Claude Code is reading those paths.
- If you have a SKILL.md that explains how to do something and you _only need its outcome_, then move it to a sub-agent (e.g. fake data generation, tool failure logging). Use SKILL.md for instructions that need to be woven into a task, e.g. memorable explanations.
- The key bottlenecks in running an agent `/loop` are (a) imagining higher order problems and (b) defining a measure of success / progress.
- Long tail -> sell options. Black swan -> Buy options. That's a roughly accurate summary. The trouble is, we don't always know which tail we're in. So, sell only if you can afford one hit. <!-- https://claude.ai/chat/edd6626f-6863-4a9e-857e-6503e6a619f1 + https://chatgpt.com/c/6a448350-2ae8-83ec-981c-36e6401a98b5 -->
- [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) lets you view pages / RSS feeds offline. `uvx --from git+https://github.com/ArchiveBox/ArchiveBox.git@dev archivebox` works, and config / tools are stored in `~/.config/abx/`. The installation didn't go very smoothly and the whole thing felt bloated, so I abandoned it.
- I use [`monolith -I -e $URL`](https://github.com/y2z/monolith) to download a page as an offline single-page HTML. That's a good alternative to MHTML. Combined with [`uvx feed2exec fetch`](https://gitlab.com/anarcat/feed2exec) I can archive RSS feeds for offline reading. That's easier than having to open [Feedly](https://feedly.com/) - I just mark read files with a `x` at the front and keep reading. The downloads are slow (~3 min/feed) and large (5 GB for 15 feeds, 5MB median feed size) because they embed videos and _all_ images/files, but I can safely delete what I've read or will ignore. [ChatGPT](https://chatgpt.com/share/6a447d52-9dbc-83ec-a025-93de680fc083) <!-- https://chatgpt.com/c/6a4457bd-48a8-83ec-8a5d-0bcc7c3be582 -->
- [Project Injection as Role Confusion](https://role-confusion.github.io/) is a _very_ well written paper (blog-post style) that says the key to tricking LLMs is to confuse them about WHO wrote a line. Just adding a "User: " in front of a line makes it more likely that LLMs think it's a user. Even when test is written in the _style_ of their system instructions, they fall for it - irrespective of where the content came from. This makes [GEO](https://en.wikipedia.org/wiki/Generative_engine_optimization) more effective, too. Also, the last section "8. Open Ideas for Roles Research" is a fantastic read on LLM psychology (or rather, neurology).
- On [The AI Compass](https://bambamramfan.github.io/ai-compass/) I am [The Podcast Bro](https://bambamramfan.github.io/ai-compass/). Patron saint: Lex Fridman. "You listened to a three-hour interview with an AI researcher and now you have opinions. Strong ones. You're long on compute and short on regulation, and you've said 'exponential' more times this month than a calculus teacher. Love is the answer, and also AGI." Impact: +5.9. Valence: +4.1.
- Since [Nano Banana 2 Lite](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-omni-flash-nano-banana-2-lite/) isn't as good as Nano Banana 2 and about half the price, I wouldn't switch yet.
- [Claude Sonnet 5 is out](https://www.anthropic.com/news/claude-sonnet-5). [Fable 5 will be released soon](https://x.com/anthropicai/status/2072106151890809341). [GPT 5.6 is still on probation](https://x.com/sama/status/2070607488274358364).
- Codex has a [Record and Replay](https://developers.openai.com/codex/record-and-replay) feature for Mac that lets you do something, records it, and learns from it. Very useful for non-developers. It's like recording Excel macros, which unleashed a lot of power for me when I didn't know Visual Basic.
- [Claude Code Artifacts](https://claude.com/blog/artifacts-in-claude-code) lets Claude Code live-publish a web page and share it securely. The "live-publish" part is the interesting thing. Claude in a `/loop` can now become the app that updates a "dashboard", a live feed/story, a self-evolving app, ... and so much more. (This feature is only available for Team/Enterprise but the idea is universal.)
- [Tau](https://twotimespi.dev/), like [Pi](https://pi.dev/), is a minimal coding agent. τ = 2\*π. It shows what it does very transparently, making it easy to learn how agents work. `uvx --from tau-ai tau` works seamlessly. Configs, logs, and sessions are stored in `~/.tau` and you can log in via your Codex/ChatGPT subscription.
- [Skills for Design Engineers](https://github.com/emilkowalski/skills) has a useful [animation vocabulary](https://github.com/emilkowalski/skills/blob/main/skills/animation-vocabulary/SKILL.md) skill that converts vague animation prompts to precise animation terminology.
- [X has an MCP Server](https://docs.x.com/tools/mcp) but it's meant for development/coding than general users. Setting it up for ChatGPT / Claude requires creating tunnels.
- OpenAI supports [Secure MCP Tunnels](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels) that let ChatGPT connect to your machine securely. A very powerful feature. Unfortunately, this seems to need an organization - and even though personal accounts can still access it, it's proven a bit more messy than I'd like to use.
- [notebooklm-py](https://github.com/teng-lin/notebooklm-py) is a CLI for NotebookLM. Unofficial and potentially unsupported, but it's amazing how AI makes reverse-engineering APIs so easy.
- If you start a [temporary ChatGPT chat](https://help.openai.com/en/articles/8914046-temporary-chat-faq) and close it, it still runs in the background - but you have no way of going back to it (not even the back button) or seeing what it said/did. I know this because it was accessing my MCP server even after I navigated away from the chat accidentally.
- The code refactoring industry can go full swing now. "As an example of what AI can accomplish, Claude Opus 4.7 substantially reimplemented gotree - a bioinformatics toolkit with about 16,000 lines of Go and 40+ commands. We believe this same task would take a human engineer without AI assistance 2–17 weeks. Opus 4.7 solved it in 14 hours, passing 2,000/2,001 tests (99.95%), at a cost of $251." [MirrorCode](https://epoch.ai/MirrorCode)
- A useful rule of thumb: Cloudflare tunnels are for links to share with others. Taiscale is for services (even non-HTTP) only your devices should see. [ChatGPT](https://chatgpt.com/share/6a40b186-9654-83ec-8b1d-e8f5614a9a87) <!-- https://chatgpt.com/c/6a40aea9-b774-83ec-b382-d922267730b2 -->
- `date -d (date +-%wday) +%F` is the most compact way to round down to the nearest Sunday. Avoid `date -d "last sunday" +%F` which, on a Sunday, returns the _previous_ Sunday, not today. [ChatGPT](https://chatgpt.com/share/6a40788f-c904-83ec-8750-6f507e37b9bc) <!-- https://chatgpt.com/c/6a407687-43b4-83ec-8307-1935ea28182a -->
- A useful way of controlling AI verbosity is word count. To do that, I need an intuitive sense of how much to ask for. Here's my rule of thumb: one page of paragraph text on ChatGPT is 200-300 words. 150-200 if it's mostly bullets. I can typically read 1-2 pages of output. So, 300-600 words is my limit.
- Google Labs launched a [DESIGN.md](https://github.com/google-labs-code/design.md) spec to guide agents on a consistent design. The good part is that it aligns with the proposed [W3C design tokens spec](https://www.designtokens.org/). But beyond that, I'm not convinced of the benefit. Atlassian's [DESIGN.md](https://atlassian.design/DESIGN.md) had [mixed results](https://www.atlassian.com/blog/how-we-build/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice). [Claude](https://claude.ai/share/2a64a7fe-1939-46b4-af32-e5efdc03fb70) feels it could go either way. I'll give this a miss for now.

## Questions I was asked

[Week ending 05 Jul 2026](https://www.s-anand.net/blog/questions-i-am-asked/#week-ending-2026-07-05)

- **Question**: What skills are AI-proof?\
  **Answer**: Don’t memorize a fixed list. Delegate maximally and watch what remains; today relationships and accountability are strongest, while taste, judgment, and verification are temporary advantages.
- **Question**: When should we kill an AI-generated chart rather than fix it?\
  **Answer**: Kill it if the chart could cause harm, is fundamentally wrong for the audience, or needs to be recreated from scratch. Curation includes refusing to publish, not just polishing.
- **Question**: How does a junior learn and grow if AI does most of the execution?\
  **Answer**: Pair them with experts and real clients; let them produce artifacts fast, absorb feedback, and build specification, taste, synthesis, and verification. Don’t make them rehearse every manual step AI already does.
- **Question**: What form should AI engagement assets take so another team can actually reuse them?\
  **Answer**: Store them as recombinable atoms—domain context, tools, skills, golden datasets, and telemetry. The platform assembles, verifies, deploys, and learns from them for each new engagement.
- **Question**: How do we make this the way teams work, not a one-off experiment?\
  **Answer**: Ask, “Show me where you’ve done this.” Requiring visible evidence creates the behavior; the strongest teams deliver and the rest learn from them.
- **Question**: What does “Improve” mean after an AI workflow is deployed?\
  **Answer**: Monitor whether it still works as new data arrives. Then improve the model, add better data, or change the downstream workflow—automatically where verification allows.
- **Question**: Is loop engineering just putting agents in a loop to build an app?\
  **Answer**: No. Give a continuously running agent loop one operational goal; it can build apps, create artifacts, use budgets, and optimize the workflow as needed.
- **Question**: How should technical interviews change now that AI can do the coding?\
  **Answer**: Replace at least one coding exercise with a direct business-output exercise. Let candidates use AI and public data; judge whether they can produce something useful, not whether they typed the code.
- **Question**: What do we do when AI gives us a hundred words for a one-word question and becomes a firehose?\
  **Answer**: Treat it like a verbose person. Stop it, ask for two sentences, or ask, “What do you want me to do?”
