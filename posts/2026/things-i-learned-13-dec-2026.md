---
title: Things I Learned - 13 Dec 2026
date: 2026-12-13T00:00:00+00:00
categories:
  - til
description: I tested Codex Fast mode and Claude Code mode, and noted how leaders might evaluate work done with AI agents. This week's lessons also include practical advice on checking AI answers and introducing innovations.
tags: [ai-agents, ai-coding-agents, llm-evaluation, future-of-work]
---

This week, I learned:

- Comment from a Singapore-Indian ex-consultant banker: "Banks make implementing blockchain hard. Large incumbents have an advantage in international payments and won't cooperate. So, replacing something like SWIFT is much harder than, say, a domestic payments system like UPI or PayNow, which are enforceable." [However, SWIFT blockchain ledger does seem to be moving](https://www.swift.com/about-us/media-centre/press-releases/swifts-blockchain-ledger-ready-use-17-banks-set-pioneer-tokenised-cross-border-payments-trusted-global-infrastructure)
- Comment from a B2B services startup founder: "I just scanned for good matches on LinkedIn and sent cold emails. Over 18 months, we have 4 clients." There seems to be value in setting up a personal agent to scan for CXOs at SMEs and reach out.
- [Michael Caine on "Using the Difficulty" (2002)](https://www.youtube.com/watch?v=VXSVqg1KCbw)
- Notes from Sam Altman at [Stanford CS153 Frontier Systems - Scale, AGI, and the Future of Everything](https://www.youtube.com/watch?v=F_7M4Hc-usM):
  - Don't assign problems. If it's obvious to you, it's obvious to many others. Have people ideate themselves. Engineer an environment that bubbles up good ideas. I try this in my innovation team and [TDS](https://tds.s-anand.net/) needs that environment too.
  - Factor in the emergent properties at scale into the possibility scan skill. Scaling invariably leads to new emergent properties.
  - Factor in what depreciates. For example, there may be no point In building something that works when there is no Wi-Fi, when Wi-Fi is becoming more and more ubiquitous.
  - Energy utilities find it difficult to sell electricity as a concept - and instead, sold "lights at night". Instead of selling intelligence, what should we sell? Junior employees?
- [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2) seems promising. But [Hex](https://anoma.ly/hex/), which I use for local transcription, reports #ForNow:
- I tried Codex's [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode) via `/fast`. No, not worth it. Maybe it's faster, but it costs twice as much, you can't turn it off mid-way with `/fast off` (needs a `config.toml` change and a restart), and I'd rather have parallel sub-agents for speed than faster sessions #ForNow.
- Satya Nadella [articulates](https://x.com/satyanadella/status/2129601701812592963) a sensible approach to using AI in a workflow.
  - Have a smart model observe it and write real-life evals.
  - Have it benchmark and optimize the cost-quality tradeoff. A smarter intelligence trains a cheaper one.
  - Repeat with more data.
- [sculta](https://github.com/wrong-nebula/sculta) is a 3D modeling engine for agents. 1.7MB binary #ForNow, Rust-based. Feels like a headless blender.
- `spd-say --wait --output-module espeak-ng "Hi, what's 2 plus 2?"`
- I tested whether [Code Mode in Claude](https://code.claude.com/docs/en/code-mode) is worth it, e.g. for researching in parallel. A few learnings from just one data point: <!-- https://chatgpt.com/c/6b18f86d-b07c-83ec-b221-6f8d76d9c9e2 -->
  - 30% faster on research, slightly lower tokens, similar quality.
  - Code mode works like a REPL and retains outputs as variables - like Jupyter notebooks - and re-uses them #ForNow. That's interesting and powerful.
  - Non-code mode uses `bash` anyway, so it may not be a huge advantage. Since most APIs are available directly, not just via MCPs, this is a diminishing advantage.
- Deploying cyber-security fixes might be as large scale (and boring) a problem as Y2K. [Simon Willison - Coding is Solved](https://www.lennysnewsletter.com/p/coding-is-solvednow-what-do-we-do)

## Mistakes I made

[Week ending 13 Dec 2026](https://www.s-anand.net/blog/mistakes-i-made/#week-ending-2026-12-13)

- I said **"You have 20 minutes"** while describing the [time-use data journalism exercise](https://files.s-anand.net/pages/time-use-charts/) to journalists.\
  **Correction**: Students had 45 minutes: 15 minutes to research independently and 30 minutes to agree on a story and create a poster.\
  **LOW · FALSE**
- I said **"using a smart model to fine-tune a model"** while demonstrating AI-assisted exercise analysis.\
  **Correction**: I had an LLM benchmark existing pose detection models and write formulas that score joint angles. We didn't need to fine-tune the models themselves. This is an interesting example of using expensive intelligence once to create a cheap, reusable solution.\
  **MEDIUM · FALSE**
- I said **"that barely seems to be a problem these days"** while recounting Simon Willison's observations about prompt injection.\
  **Correction**: Simon's prediction of a major prompt injection disaster hasn't come true yet. Models and safeguards are getting better, but that doesn't mean the problem has gone away. [His podcast discussion](https://simonwillison.net/2026/Nov/29/lennys-podcast/) is encouraging, not proof that agents are safe.\
  **HIGH · OVERSTATED**

  ![](https://files.s-anand.net/images/2026-12-13-til-prompt-injection-seems-fine.avif)

- I said **"you can at most share one tab, but I can't share a DOM element"** while exploring improvements to browser-based screen sharing.\
  **Correction**: Chrome already has an [Element Capture API](https://developer.chrome.com/docs/web-platform/element-capture) that lets web apps capture a specific HTML element, excluding the rest of the page. We may not need an extension or browser modification.\
  **MEDIUM · OVERSTATED**

## Questions I was asked

[Week ending 13 Dec 2026](https://www.s-anand.net/blog/questions-i-am-asked/#week-ending-2026-12-13)

- **Question**: How can leaders spot AI writing, and is it worth doing? Asked for an article on the organizational consequences of AI-generated communication.\
  **Answer**: Look for LLM smells: unnecessary groups of three, contrastive sentences, overdone punchlines, fashionable verbs. But spotting AI writing is a depreciating skill. I can fool a good detector just by reading an AI-written article aloud and changing a few words.
- **Question**: How should organizations evaluate employees who increasingly rely on AI? Asked while discussing why recognizing AI-generated work matters.\
  **Answer**: Some developers don't even know which programming language their agent used. Should their manager ask them to study the code or just ask their agent? Maybe the unit of work and evaluation should be the human PLUS their agents, and we should be able to question both.
- **Question**: How do we prevent AI from playing telephone with our data? Asked about studies showing distortion when AI repeatedly rewrites information.\
  **Answer**: LLMs tend to lose unusual information. Ask for verbatim quotes with source links, ask the same question in different ways (even different languages), and use AI to verify AI. Give the verifier something you KNOW is wrong and see if it catches it.
- **Question**: How useful is a knowledge assistant if it cannot reliably give the single best answer? Asked while converting a generic persona bot into task-specific consulting skills.\
  **Answer**: People will initially have more context than the bot. Give them four potentially relevant answers. Even if only one is useful, you've saved them the trouble of hunting for it. Deprioritize style; prioritize finding needles in the haystack.
- **Question**: When should we start packaging an innovation into a solution or product? Asked after demonstrating multilingual outbound AI calling.\
  **Answer**: Repeated demand justifies packaging. Before that, there must be initial demand. Before that, there must be a pitch. Before that, convince someone internally that it's worth pitching. Don't jump three stages. I'd rather have 20 innovations that people want to pitch than one prematurely productionized solution.
- **Question**: How should someone without a programming background start experimenting with coding agents? Asked on joining the innovation team from Finance without having used GitHub.\
  **Answer**: Why do you care about GitHub? Tell the agent to do something. Whether it uses GitHub or something else is its problem. Ask me, "I want X done, but it's not happening," rather than "What do I need to learn?"
- **Question**: Is discovering that agents work more efficiently with CLIs than MCPs a valuable insight? Asked after observing agents repeatedly prefer CLI commands over mobile-control MCP tools.\
  **Answer**: Useful to know, potentially low impact. Most developers are already building APIs and CLIs anyway. Identify exactly WHO should change WHAT based on your finding, and show evidence that their current approach is hurting them. Filter discoveries by impact, frequency and feasibility.
- **Question**: What kinds of AI connectors offer the most interesting unexplored opportunities? Asked while looking for unusual applications beyond existing Claude connectors.\
  **Answer**: Don't think connectors. Think environments agents haven't entered. Computers, browsers and phones already unlock enormous capabilities. What would it take to connect agents to car dashboards, smart TVs, physical devices, robotic simulations, or even other humans?
- **Question**: How do you control agents when they produce things you don't fully understand? Asked after finding that agents were producing complex designs faster than he could comprehend them.\
  **Answer**: Use the output and report the symptoms. Ask for simpler explanations. When you find a problem, ask the agent to treat it as an indication of a class of problems and find and fix the others.
- **Question**: How do I guide an agent's architectural choices when I don't have enough technical expertise myself? Asked while discussing agents selecting unfamiliar technology stacks.\
  **Answer**: Rather than spend a lot of effort acquiring that expertise, use an expert lens prompt: "There are experts who have already done this sort of stuff. Look at what they would do in this situation and give me their answer."
- **Question**: How would you build an AI assistant that helps people respond during live client meetings? Asked because presenters sometimes lack the information needed to answer client questions immediately.\
  **Answer**: Capture live captions and give a smart agent access to them. Let it answer questions, proactively suggest what to say, and use earlier meeting-preparation conversations to steer you towards your objectives. Build it for yourself first so you can iterate faster.
