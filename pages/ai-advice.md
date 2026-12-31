---
title: AI Advice
date: 2026-02-08T23:04:11+08:00
lastmod: 2026-04-25T13:08:50-04:00
description: I detail how I use AI 50 times daily to build an intuitive reflex. Key strategies include 'vibe coding,' having agents interview me for clarity, and maintaining an AGENTS.md file for structured collaboration and skill growth.
tags: [vibe-coding, agents-md, context-engineering, model-context-protocol, digital-exhaust]
---

Here's AI advice I generally give people.

<!-- 25 Apr 2026: https://claude.ai/chat/f4e096d6-eb76-4ef0-981f-29217514c209 -->

## What skills should I learn?

[AI _will_ erode skills](https://link.springer.com/article/10.1007/s00146-025-02422-7) — but that's OK for some skills.

- Learn what AI _won't_ do well for a while. AI is slow at learning hard to practice and vague to verify tasks. It's learns fast as soon as someone builds a practice environment with clear feedback.
- If it's easy, anyone can do it. _Struggle_ differentiates, creating value. AI SHIFTS where that struggle is.
- Delegate _blindly_ what AI does well (if it doesn't hurt others). Use saved time to learn required skills.

<!-- 29 Dec 2026: Downgraded accountability, since Prachi convinced me that agents could learn this. Added influence -->
<!-- 19 Nov 2026: Added self-awareness based on https://sidu.in/essays/after-ai-there-is-no-average.html -->
<!-- 29 Sep 2026: Added ambition; updated ownership/agency to include exploring and pushing boundaries with curiosity -->
<!-- 15 Oct 2026: Karpathy's AI-gap HN thread - added gyms, who pays when skills erode, reputation, physical-world skills - https://claude.ai/chat/ec4d1185-b285-41f6-b1c3-8eb44448c52a +  -->
<!-- 28 Jul 2026: AI-era skills based on software judgement - https://claude.ai/chat/64cfb97d-1058-4379-9617-9b6de1835a0b - added blast radius, reversibility, detecting false confidence, communication > mis-interpret, sequencing -->

Critical skills AI might never learn or be allowed to.

- **Relationship skills.** Empathy, bonding, trust, etc. Humans are wired to value humans.
- **Influence.** Persuasion, authority, charisma, connections, ... the ability to change communities and systems to your vision.
- **Governance.** Values. Ethics. What _should_ we do? How do we decide? How do we make it happen? Who/what represents or decides for us?
- **Scepticism.** Detecting false confidence, especially for new ways in which AI can fail.
- **Noticing.** Spotting important, interesting, risky, ... stuff before anyone asks for it.
- **Self-awareness.** Knowing your biases, preferences, blind spots, limits, and constantly compensating for them. Avoids AI amplifying your flaws.
- **Intuition.** Learn shortcuts to find mistakes and give feedback - even in unfamiliar areas. (Consultants learn this well.)
- **Reputation.** Everyone has / uses AI. People open (and trust) stuff from a reputed few. Character, kindness, charisma help.

<!-- #TODO Evaluate mental wellness, resilience, stability; discipline, decision stamina; -->

Growing skills that AI might not learn easily.

- **Management.** Shift from doing the work yourself to managing "teams" of AI agents and interns to handle execution. Learn problem breakdown, team organization, etc.
  - Sequencing: Evals first? Clean data first? Infra first? Reversibility first?
- **Accountability.** Giving a commitment, standing behind it, managing the risk that involves. Regulation & social norms reduce AI encroachment.
  - **Caution.** Sensing the blast radius of a decision _at scale_. What's the acceptable risk we can take?
  - **Reversibility**: What parts can't we undo and what's the impact?
- **Ambition.** Defining audacious, inspiring goals. Things hard for agents to execute, need humans following a leader / vision.
- **Initiative.** Agency. Proactively seeking problems, making decisions no one asked for, exploring and pushing boundaries with curiosity, getting things done, and continuously improving. AI may not be allowed to practice this freely.
- **Problem selection.** Learn to quickly discover what's useful for yourself and others. AI can select and test fast, but can't tell _who_ cares.
- **Communication.** Interpretation. Understanding. Making a live audience understand, based on what they know and how they might mis-interpret. AI might take time to learn how to connect with an audience.
- **Physical skills.** Easy to check (it worked or it didn't) but slow and costly to practice. AI will learn these as simulators improve.

Growing skills that AI is learning.

- **Verification assets.** Design golden sets, test cases, and audit workflows that reliably catch AI errors at scale. (Deciding _what's_ correct in messy domains is the slow part.)
- **Asking questions.** Learn to ask _lots_ of _good_ questions that nudge AI and humans to better results, new horizons. Curiosity helps.
- **Learning fast.** Learn how to learn faster. You'll need to learn many subjects quickly (especially to judge AI output). But AI can learn faster.
- **Taste.** The ability to recognize and guide AI toward high-quality, distinctive output (art, style, design, creativity).
- **Storytelling.** Guide AI to deliver compelling narratives that move people.
- **Orchestration.** Harness engineering: know which agent, model, tool, or skill is best for which task, and how to chain them together.
- **Tooling.** Connect things — especially to agentic systems — to give them more execution power.
- **Context engineering.** Know what data to feed AI and what to skip.
- **Prototyping.** Build and iterate on the smallest working solution (using AI agents) ultra-rapidly.

Declining skills that AI knows well.

- **Coding.** AI can write, test and self-correct.
- **Knowledge.** AI can look it up or derive it.
- **Routine domain depth.** Unless you are (or can become) a top expert, AI fills in gaps. That said: domain depth still matters for problem framing, validation, edge cases, and incentive design. Focus on judgment-heavy applications, not rote recall.
- **Diligence.** AI can implement a process or rules better.
- **Junior-level execution.** Routine grunt work, basic summaries, and entry-level analysis are increasingly automated by LLMs.
- **Drafting.** The ability to write a first draft (code or text) is less valuable than the ability to edit and refine an AI-generated baseline.
- **Business intelligence.** AI can build dashboards, data stories, and more — and is replacing static dashboards with agents that answer questions directly.
- **Data organization.** AI can structure data to make it more analyzable.
- **Data wrangling.** AI can handle data engineering, modeling, analysis, and visualization.
- **Tool expertise.** AI can use tools for you.
- **Intermediation.** AI can translate between groups (e.g. business analysts).
- **Ideation.** AI can brainstorm ideas. Focus on evaluating and selecting based on unique context.

Here's how some industries have dealt with skill erosion:

- **Autopilots** eroded monitoring skills — which is dangerous.
  - So we **enforce** flight simulators. Same for surgical knots (robotic surgery), celestial navigation (navy), manual dosing (nurses).
  - So we **instrument** machines to alert: ground proximity warnings, smoke alarms, linters.
- **Spreadsheets** eroded calculation skills. We **leveled up** from sums to strategy. Same for CAD, electronic trading, spell-check.
- **Photography** eroded painting skills. We **switched** value to impressionism, cubism, etc. Same for vinyl records, luxury watches, craft coffee.
- **GPS** eroded navigation skills. We **accepted** this and don't care much. Same for phone numbers, spelling, mental math.

Maybe we _enforce_ skills when losing them hurts others (passengers, patients), and _accept_ the loss when it hurts only us.

## How do I use AI better personally?

<!-- 8 Feb 2026: https://gemini.google.com/app/0af513e27b022fa7 -->

- **Buy paid subscriptions to [ChatGPT](https://chatgpt.com/pricing), [Claude](https://claude.com/pricing), and [Gemini](https://gemini.google/subscriptions/)** — all three. Each has different strengths, and ~$60/month covers almost every need. Enterprise and API plans protect data by default; consumer plans require configuration.
- **Use AI 50 times a day** across tiny personal, work, learning, and creative tasks. High volume forces you to find use-cases you'd otherwise ignore, and builds the reflex of reaching for AI _first_.
- **Ask it first, not Google.** When you have a question — or almost _any_ feeling of discomfort, curiosity, or being stuck — ask an agent before searching. Delegate the research. "Just tell me what to do."
- **If you don't know what to ask, have it interview you.** Ask the AI to _interview_ you to find out what you want, and then do it for you.
- **Think of it as an intern, fresher, or senior, depending on the task.**
  - For creative and domain work: treat AI like a **brilliant but opinionated intern** — great at fetching and preparing materials, less reliable for nuanced judgment.
  - For open-ended problems: treat it like a **smart new hire** who needs the same context, rules, and examples you'd give a human.
  - For coding and syntax: treat it like a **senior developer** who likely knows better than you — defer.
- **Ask AI what it needs.** Before you start, ask _"What information, tools, or access do you need for X?"_ and provide it.
- **Use it for validation — but make it show its work.** LLMs make mistakes, but using AI to fact-check is effective when you ask for evidence (citations, source links, or code).
- **Have AI cross-check AI.** Feed one model's output into a different model and ask it to find errors. Review where they disagree.
- **Critique and steelman your work.** Ask for counterarguments. Have it roleplay a skeptical customer, boss, or critic — or quiz you with hard questions to stress-test your work.
- **Use emotions as prompts.** Unresolved emotions are a great starting point for AI. _"I feel anxious about..."_, _"I'm annoyed by..."_, _"I wish I had..."_ — **ask AI to interview you**, name the tension, and suggest experiments.
- **Ask for easier output.** Validating or implementing AI output takes time. Ask it for easy-to-review output. If confident, ask it to update the asset or get the work done _directly_.
- **Ask for multiple, diverse outputs.** You don't know what you want, or what it can do. Ask for 5–10 variations. Ask _multiple_ models. Ask in _parallel_. Drop the weak ones quickly.
- **Use AI-native formats over static ones.** AI generates interactive HTML, SVG, and JSON better than it generates PowerPoint or PDF. Ask for these by default — they're more useful, easier to iterate, and more engaging.
- **Use voice mode on mobile** to talk to AI while walking or thinking. "Ramble" at it — it can structure your thoughts. This capitalizes on dead time (e.g. commuting) and dumps context faster than typing.
- **Improve your tools** by asking AI to optimize your laptop, software, and configurations, and checking if the results are better.
- **Vibe code your own software.** As a non-technical person, build apps to solve your own problems. Don't learn to code. Just tell AI tools what you want and have them build it.
- **Make AI write and _run_ code for any numbers.** "LLMs hallucinate, but code doesn't." For math, analysis, or logic: tell it to write and run deterministic code rather than reason in prose. Code either works or fails — it's verifiable.
- **Have it rewrite your prompts (meta-prompting).** If you aren't getting the results you want, have it tell you what's missing and rewrite your prompt for you.

Here are specific ideas you can try:

- **Mine your digital exhaust.** Don't delete your "junk" data. Export WhatsApp chats, journal entries, email logs, fitness data, bank statements, and feed them to an LLM. Ask it to find patterns in your behavior, identify blind spots, or summarize your year.
- **Audit your own behavior.** Feed your meeting transcripts, email chains, and call recordings into an LLM to find personal blind spots and recurring errors. Ask it to be _brutally honest_. This is digital exhaust turned into coaching.
- **Repurpose content into multiple formats.** A single source can auto-generate a podcast (via [NotebookLM](https://notebooklm.google.com/)), a sketch note, an executive summary, an interactive explainer, a quiz, a slide deck, or a narrative song. Ask for all of them and pick what works.
- **Read papers, books, and attachments.** Have it rewrite dry content in the style of your favorite author (e.g. Malcolm Gladwell) to make it engaging. Add "ELI15" (Explain Like I'm 15) for simplicity.
- **Hire an expert.** "Hire" it as a personal financial advisor, career coach, relationship counselor, or fitness trainer. For example:
  - **Doctor.** Summarize your health history, identify gaps, and prepare questions to ask your actual doctor.
  - **Detective.** Find out what a long-lost contact has been up to, or what a client's public track record looks like.
  - **Financial advisor.** Have it interview you about your finances, goals, and risk tolerance, then research a personalized plan.
  - **Teacher.** "I want to learn [topic]. Explain the basics, then ask me 3 questions to test if I understood."

## How do YOU use agents?

Here are some of my behaviors in the agent era:

- **Prototype the prototype.** Sometimes, I'm not even sure what to prototype. I have the agent build something based on very quick, crude early thoughts, then iterate on it. Reviews are easier when I have a draft rather than an idea. [#](https://www.s-anand.net/blog/prototyping-the-prototypes/)
- **Galleries for ideas.** I collect [prompts](https://www.s-anand.net/blog/prompts/) and preview output as [galleries](https://sanand0.github.io/llmartstyle/). I extend based on usage, but big leaps come when I ask agents to create and extend galleries.
- **Audio to analysis.** I record calls, transcribe them, and pass to a coding agent to give the other person what they need — without interpreting it myself. I'm mostly getting out of the way of the agent's speed and capability.
- **Itch to experiment.** When I have a thought, I have an agent prototype it and run the experiment. With more tools and environments, the space of what it can experiment on grows.
- **Directional feedback.** In areas where I'm not the expert, I tell agents how I feel, how I _should_ feel, how I'll know if it's right — and trust the agent's judgment. [#](https://www.s-anand.net/blog/directional-feedback-for-ai/)
- **Organize context.** I record and organize far more data than before (call transcripts, bank statements, phone bills) to pass to agents. Managed [digital exhaust](/blog/digital-exhaust/) is an asset.
- **Ask the agent for anything.** When I have almost _any_ feeling — discomfort, curiosity, confusion, being stuck — I'm now trained to ask an agent first. Many email replies are just: copy to Gemini, copy back.
- **Run weekly performance reviews with agents.** I ask them: _"What can I do to manage and prompt you more effectively?"_ The answers go into `[AGENTS.md](http://AGENTS.md)` so I don't repeat the same mistakes.
- **Keep a running impossibility list.** I keep a list of tasks agents can't do well yet. I revisit it monthly — model improvements regularly turn previous failures into easy wins.

## How do I use AI for coding?

<!-- 9 Feb 2026: https://gemini.google.com/app/c4c7af5f52fb9c3b -->

- **Vibe code first.** Ask for what you want. Let AI build it. If it works, AND is what you want, AND needs to be maintainable, THEN look at code.
- **Non-coders can code.** Domain experts (e.g. HR, Finance) can build their own tools using AI, bypassing traditional IT bottlenecks. You don't need syntax — you need enough logic to specify, test, and judge.
- **Use meta-prompting.** If you need help, ask AI to write and refine your prompt before you use it for the actual coding task.
- **Vibe code end-to-end.** Send AI the recording of your client call and ask it to spec, design, build, test, deploy, and monitor. Stay out of the way; review at the end.
- **Paste the errors.** When code fails, paste the exact error log or a screenshot into the chat. The model is often its own best debugger.
- **Code is disposable; 🔴 ~~prompts and skills~~ verified workflows are the assets.** Code is an AI compilation artifact — don't get attached to it. The prompts, skills, and context files that produced it are your real IP. Scrap and restart freely.
- **Two failures: restart with a summary, not a blank slate.** If it fails to fix a bug after two attempts, ask it to produce a failure summary and minimal reproduction case first, _then_ start a fresh thread. Pure restarts lose diagnostic context. In autonomous agents with containers, let them iterate much longer.
- **"LLMs hallucinate, but code doesn't."** For analysis, logic, and anything where correctness matters: tell AI to write and _execute_ code rather than reason in prose. Code is binary — it works or it fails. This is the primary mechanism for eliminating hallucinations in production.
- **Use deliberate synthetic data** for prototyping. Don't wait for real data. Generate hypothesis-driven fake data with realistic patterns, edge cases, and expected failure modes — not just random numbers.
- **Pick the right model for the task, and keep benchmarking.** Model rankings shift quarterly. As of July 2026: Claude for design and strategy; ChatGPT for rigor; Gemini for audio. Test on YOUR task - this keeps changing.
- 🔴 **Plan unclear tasks.** If your idea is vague or complex, use **Plan → Correct → Execute**: ask AI to write an easy-to-review plan, scan and correct it, _then_ implement.
  **UPDATE**: **Let the downside determine how much you plan.** When failure and rework are cheap, private and reversible, build several versions and review them. When failure is costly, public, irreversible, regulated or coordination-heavy, plan and approve before execution.
- **Maintain reference files.** Keep an up-to-date `[AGENTS.md](http://AGENTS.md)` (or `[README.md](http://README.md)`) that explains your intent, code, and architecture to the AI. Saves repeated explanations across sessions.
- **Apply a 1–3 month ROI window to workarounds.** Models keep improving. In `[AGENTS.md](http://AGENTS.md)`, skip prompts that work around current model limitations unless they'll pay back within months. Focus on what will still be true for future models.
- **Generate tests first.** For maintainable software, have it define tests _first_. That makes working code easier to verify. Tests can be 2x the code size — that's fine.
- **Use Playwright to verify.** Have Playwright take screenshots and inspect DOM elements to verify frontend work. Saves manual review time.
- **Run post-mortems.** When it fails, or after any session, ask it to analyze what went well, what didn't, and how to improve next time. Save these in a `[SKILL.md](http://SKILL.md)`.
- **Specify developer styles.** Ask it to write in the style of a famous developer (e.g. Luke Edwards) or repo (e.g. SciPy) or team (e.g. Astral) that's apt for the task.

## How do I build an AI workspace?

<!-- Apr 2026: Sandra AGENTS, Codex MarketCast, Ankor Apr 2, Ganes Kesari, LearningMate -->

The shift from "chatting with AI" to "working with AI" requires a structured workspace, not a chat window.

- **Use workflows when the path is known; agents when it isn’t.** Fixed-step, low-ambiguity work is cheaper and safer as ordinary code or a deterministic LLM workflow. Use agents when the work requires dynamic search, tool selection, recovery, or judgment. Start with the simplest direct baseline and add RAG, routers, or multi-agent orchestration only when an eval proves they help.
- 🔴 **Treat prompts as source code.** Your prompt library is your primary IP — more valuable than the code it generates. Keep a `[prompts.md](http://prompts.md)` file under version control. Review it. Improve it. The code is disposable; the prompts compound in value.
  **UPDATE**: **The durable asset is the verified workflow, not any single artifact.** Preserve the domain context, tools, skills, code, golden datasets, traces, telemetry and operating data that make the outcome repeatable. Prompts matter, but are only one component—and often not the hardest one to reproduce.
- **Use a project folder, not just a chat window.** Every serious AI project needs: `[AGENTS.md](http://AGENTS.md)` (folder-specific instructions the agent reads on startup), `[prompts.md](http://prompts.md)` (versioned prompts), a `skills/` folder (encapsulated workflows), test fixtures, and a Git repository tracking every change.
- **Encapsulate successful workflows into reusable skills.** When an agent succeeds at a task reliably, capture it: the prompt, tools used, constraints, edge cases, and validation tests. Store in a `[SKILL.md](http://SKILL.md)`. Skills are the new software libraries — they make complex workflows deterministically repeatable without re-explaining everything.
- **Run coding agents inside Docker containers.** This prevents accidental deletion of local files, isolates experiments, and lets you use "YOLO mode" (skip permission prompts) safely. Use containers for anything beyond a throwaway prototype.
- **Use Git as your undo button.** Always work inside a Git repository. Instruct the agent to commit at every checkpoint. A bad output is one `git checkout` away from gone.
- **Let AI maintain its own instruction files.** Don't edit `[AGENTS.md](http://AGENTS.md)` manually. After each session, ask: _"What should we add to AGENTS.md based on what we just learned?"_ The agent updates its own instructions.

## How can we trust AI when it hallucinates?

<!-- https://gemini.google.com/app/01c3e07f085b44ba -->

How do you trust people who can make mistakes? Engineer verification into the workflow — don't add it as an afterthought.

- **Ask for evidence.** Reasons, citations, source links, tests, logs, verifiable checklists — ask for a trail, not a conclusion.
- **[Quintuple-check](https://sanand0.github.io/llmevals/double-checking/).** Ask multiple AIs. Consensus lowers review priority. Disagreement is the signal to review manually — route it to a human rather than picking a winner.
- **Use exception triage, not blanket review.** Let AI classify outputs as green (auto-approve), yellow (flag for spot-check), or red (human required). Build a golden set to measure your actual accuracy on the specific task — don't assume a universal percentage.
- **Ask for code** to generate the answer rather than the answer itself. Code is binary — it either works or fails. For math, logic, and analysis, executable code is dramatically more reliable than prose reasoning.
- **Make reviews easy.** Ask for citations, short summaries, structured output, runnable code — anything that reduces the mental effort of validation. Your review time is the bottleneck; optimize for that.
- **Separate generation from socialization.** Generate analyses, options, prototypes, and drafts cheaply and in parallel. Verify before publishing them, messaging stakeholders, updating a system of record, or taking an irreversible or high-stakes action.
- **Prompt for accuracy.** "Never make up an answer." "If you don't know, say so." "Ask me when needed." "Double-check your work." "Cite sources." These matter.
- **Use hallucinations deliberately for ideation.** For operations, facts, finance, and regulated outputs: eliminate hallucinations with grounding, code execution, and verification. For brainstorming and research: _use_ hallucinations as stochastic ideation — they surface non-obvious ideas. Use weaker models without extended thinking for creative divergence; save reasoning modes for correctness.

## How can I safely share data with AI?

<!-- https://gemini.google.com/app/01c3e07f085b44ba -->

- **Match your data handling to the plan type.** Consumer plans (ChatGPT, Claude.ai) have data controls you must configure. Enterprise and API plans protect business data by default. For sensitive work, use enterprise/API or run models locally. Don't assume "paid = private."
- **Use least-privilege access.** Set Google Drive access to read-only and email access to draft-only. Grant AI access to a dedicated "AI-only" folder rather than your entire Drive. Use separate browser profiles for work and personal AI use.
- **Send schema, run code locally.** For tabular data: send the column names, have AI write analysis code, and run it on your machine. This keeps the data local while getting AI's reasoning.
- **Use MCP for structured data access.** [Model Context Protocol](https://modelcontextprotocol.io) lets agents query specific datasets with scoped, read-only access — without manually copying data into the chat window.
- **Anonymize before sending to cloud AI.** Strip or hash PII before uploading to any model you don't fully control.
- **Pick who you trust.** If you already trust a provider (e.g. Google, Microsoft), use their enterprise tier. If not, run AI locally or use the techniques above.

## How to drive AI adoption?

<!-- 9 Feb 2026: https://gemini.google.com/app/a1775b6149f6410f -->

- **Make using AI easy.** Reduce friction. No permissions or extra steps required, aligned to current ways of working.
- **Show leaders _using_ AI.** When teams see leaders using (not just talking about) AI, it gives them permission _and_ confidence.
- **Make adoption hands-on.** Have people use AI on a real task, watch it fail, correct it, verify the result, and leave with a working artifact or reusable workflow. Training completion is not adoption.
- **Security and privacy start with the right controls.** Use enterprise models within your cloud tenant (Azure, AWS, or Google). Set least-privilege access — read-only for data, draft-only for email, containers for code. Audit logs for anything consequential.
- **Shift from human-in-the-loop to human-on-the-loop.** Run a confidence-building period where humans watch and verify AI output. Then automate routine cases and route only disagreements, low-confidence outputs, and high-stakes decisions to humans.
- **Keep updating models.** Monitor the ever-shifting cost-quality frontier and keep switching to cheaper, better models as they appear. Loyalty to a specific model is a liability.
- **Compare accuracy with _multiple_ experts.** AI may not match an SME 100%, but one SME may not match another SME either. Check with multiple human experts and see if AI is within the human range of disagreement.
- **Validate the requirement and the ground truth—not just the model.** When several strong models and independent experts systematically disagree with a label or requirement, audit the requirement before spending effort matching it.
- **Use consensus to improve accuracy, but measure it.** Quintuple-check outputs. Consensus lowers review priority. Build a golden set to measure your actual error rate on the specific task — don't assume a published number applies to yours.
- **Generate code for reliability.** Instruct LLMs to write and execute deterministic code rather than reasoning in plain text.
- **Find AI enthusiasts.** Top-down mandates build frustration. Find and empower the few "builders" or "power users." Measure actual adoption — unique days of use, token consumption, task diversity — not training completion rates.
- **Use games and challenges to teach AI.** Replace passive slide decks with Capture the Flag (CTF) challenges, prompt-injection games, forbidden-word jailbreaks, and coding-agent races. Design challenges where using a coding agent is the _only_ practical way to finish in time — this gives binary signal on real proficiency.
- **Standardize evaluation.** You'll move much faster with evaluation frameworks (like "LLM-as-a-judge") to score model performance and catch regressions.
- 🔴 **Lay a good data foundation.** Convert unstructured documents into structured formats. AI output quality depends on input data quality.
  **UPDATE**: Agents can organize data. Just give it access to the data and have them transform as required.
- **Let anyone build tools.** Empower "citizen developers" to build their own tools in English. This de-bottlenecks IT and dramatically increases productivity.
- **Prefer AI-native people.** The most effective AI operators aren't necessarily the most experienced — they're the most willing to delegate, verify, and learn fast. Interns, domain experts, and non-coders often outperform technical veterans who resist changing their workflow.
- **Let the owner drive it.** Alice building Bob an AI solution rarely works. Bob building it himself (with Alice's help) works better.
- **Build, don't plan.** When execution is fast and cheap, don't agonize over the right solution. Build them all. Throw away what doesn't work.
- **Buy foundations, build thin orchestration.** Don't train models — they're soon obsolete. Don't build heavy platforms — they're quickly superseded. Do build: skills libraries, prompt repositories, verification layers, data pipelines, and MCP connectors.
- **Adding is easier than changing.** Using AI to improve existing work has high inertia and risk. Creating a new workflow or output has less competition.
- **Apply a 1–3 month ROI window to model workarounds.** Models improve so fast that things not possible today become possible in months. If a workaround won't pay back within that window, wait. If building now creates learning or strategic leverage, prototype anyway.
- **Watch for urgency windows.** Real adoption happens when urgency or FOMO temporarily relaxes process. Anticipate that and arrive with demos, clear risk framing, and low-change integration.
- **Prototype rapidly.** Ask for prototypes in days, not weeks. This builds a culture of rapid experimentation.
- **Make reviewability the product.** Ask AI agents to cite sources, provide reasoning, flag confidence levels, and generate audit logs. Every output should expose what it's based on, what it assumed, and what's unverifiable.

## How do I demo and prototype AI?

<!-- Apr 2026: Ankor, WBD, Prudential, ASU-GSV, Game Theory, LearningMate -->

- **Prototype in hours, not weeks.** Build 2-to-8-hour POCs to test feasibility and learn where the system breaks — not to pretend production is solved. Speed of learning matters more than quality of output at this stage.
- **Use deliberate synthetic data to start immediately.** Generate hypothesis-driven fake data with realistic patterns, edge cases, and expected failure modes. Don't wait for real data — access delays and compliance concerns will slow you down.
- **Show the output first; defend the architecture only if asked.** The most persuasive demo shows a high-fidelity output that exceeds the client's imagination. Architecture slides come later, if at all.
- **Only demo live if the task finishes in under 10 minutes.** For slow, credential-heavy, or expensive workflows, use precomputed outputs, simulated backends, or recorded walkthroughs. The goal is to accelerate imagination, not stress-test infrastructure.
- **Push one prototype through the real production pipeline early.** This reveals hidden friction — format incompatibilities, latency, approval gates — faster than any strategy document.
- **Treat demos as imagination accelerators.** A good demo doesn't just prove capability — it expands what stakeholders believe is possible. Show what's now feasible before arguing about how to build it.
- **Sell outcomes, accountability, and verification — not software.** Software is a depreciating asset anyone can regenerate. Durable value: judgment, domain expertise, trust, and taking responsibility for results. Shift toward outcome-based models wherever possible.

## How to develop taste?

See [How to develop taste](/blog/how-to-develop-taste/). (But AI can develop taste too — build galleries, curate your rejects, and ask AI to cluster and critique your preferences.)

## What happens to people when AI takes their jobs?

Here are some paths post-automation. It depends on the industry _and_ individual:

1. **Exit**: Don't adapt. There's no nearby "new task." You're unemployed. E.g. bowling pinsetters → automatic pinsetters; elevator operators; telephone switchboard operators.
2. **Downgrade**: Serve the machine. Worse job/pay. E.g. textile workers → power-loom tenders; print compositors → machine operators; shoemakers → factory line operatives.
3. **Pivot**: Focus where automation fails (exceptions, trust, coordination). E.g. bank tellers → relationship managers; travel agents → corporate travel desks.
4. **Niche**: Treat inefficiency as a feature (soul, authenticity). Small market, high margins. E.g. weaving → artisan textiles; coffee → baristas.
5. **Up-Skill**: Master the machine. Become AI-native. Much better job/pay. E.g. human computers → programmers; draftsmen → CAD designers; accountants → advisors.

The Jevons Paradox applies here too: making cognitive work cheaper increases total demand for cognitive work rather than reducing it. Short-term displacement is real. Medium-term, technology creates more jobs than it destroys. The shift is from execution to verification, judgment, and accountability — which is why those skills are now scarce and valuable.

<!--

UPDATES:

- 13 Jul 2026: https://chatgpt.com/c/6a54a20f-117c-83ee-8cf3-19a8e9379646
- 25 Apr 2026: https://claude.ai/chat/f4e096d6-eb76-4ef0-981f-29217514c209 + https://chatgpt.com/c/69ece318-6e30-83ea-b75e-872e52b8d2d7 + https://gemini.google.com/app/cf069ec2bffe4ce1
- 15 Mar 2026: https://claude.ai/chat/01653f4d-39fe-4913-8b19-e94d3684163c + https://chatgpt.com/c/69b6121b-5548-839a-8a4f-73066cae406b

PROMPT:

Suggest updates to AI advice I provide.

Use @LocalMCP bash to read `~/code/blog/pages/ai-advice.md` - this is the file I will be updating.

Rigorously and diligently scan required summaries, transcripts, emails, chats since the last update, from:

~/Dropbox/notes/questions-i-am-asked.md - FAQ-like summary based on the sources below
~/Dropbox/notes/transcripts/*.md
~/Documents/data/s.anand@straive.com/{mail,chat}.jsonl
~/Documents/data/whatsapp/*.jsonl
~/code/talks/*/transcript*.md

Prioritize these based on the frequency, importance and generality of the advice across the documents.
Flag any contradictions you find.
Fact-check your suggestions online based on AI experts' recommendations and flag what diverges and aligns - include links to sources.

Share what I should:

- INSERT: What new advice am I giving that's not in AI advice?
- UPDATE: What advice am I giving that's different from what's in AI advice?
- DELETE: What AI advice am I no longer giving?

-->
