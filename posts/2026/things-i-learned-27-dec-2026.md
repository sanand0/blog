---
title: Things I Learned - 27 Dec 2026
date: 2026-12-27T00:00:00+00:00
categories:
  - til
description: I reflect on a week of learning about agent teammates, AI as an everyday interface, and model costs. I also correct mistakes in my earlier claims and share practical answers to questions about agent workflows.
tags: [ai-agents, agentic-workflows, experiments]
---

This week, I learned:

- [Ashoka Fellows](https://www.ashoka.org/en-us/ashoka-fellows) is a program that funds social impact. Unlike typical NGO grants - which are to organizations or projects - they fund _people_, and only _if needed_. Given the declining longevity of orgnizations and projects, funding people seems a more interesting idea. <!-- https://chatgpt.com/c/6b2fc438-a9d0-83ec-a716-bfc4c6364f05 -->
- An [interesting take on harness design](https://x.com/Vtrivedy10/status/2136258565576733096): models will absorb what harnesses currently do (e.g. via long system prompts, permission modes, etc.). But as models get smarter, harness design will shift to helping us understand and steer them better.
- Today, when we introduce agents as teammates, they don't know enough etiquette (one agent tagged a VP on 16 engineering bugs) and we don't know how to deal with it (intern, colleague, or expert? developer or tester?) - but over time, we'll both learn. Agentic teams and organizations are coming next year. [The Organizational AI Gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)
- At Anthropic, internal AI forum volume matches Reddit. The conversation is too cryptic to understand. There's just no question we need different skills to manage agent swarms. [Via METR](https://x.com/dummerspast39/status/2135508670901293479?s=20)
- Didn't realize there were local music models, but [ACE Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5/) - see [hosted version](https://acemusic.ai/) - is able to generate some fairly impressive music.
- After using Duet for two weeks (thanks to the $500/week from Anthropic) my main learning is that agents can be our only interface. Whether that's working (coding, research, emails, and especially, controlling other agents), using appliances (laptop, phone, TV), or social life (recommendations, admin / bookings, planning). Almost leads me to think: where am I NOT YET interacting with agents instead?
- Based on the current [Artificial Analysis Cost per Task curves](https://artificialanalysis.ai/?models=claude-sonnet-5-5-medium%2Cgemini-4-neon-low%2Cgpt-6-1-terra-non-reasoning%2Cgemini-4-carbon-medium%2Cgpt-6-luna-xhigh%2Cclaude-sonnet-5-5-high%2Cgpt-6-2-sol-xhigh%2Cgemini-4-neon-medium%2Cgemini-helium-high%2Cclaude-opus-5-5%2Cgpt-6-luna-medium%2Cclaude-opus-5-5-low%2Cgemini-helium-low%2Cgpt-6-luna-non-reasoning%2Cgpt-6-luna%2Cgemini-4-neon%2Cgpt-6-luna-high%2Cgpt-6-2-sol-medium%2Cgemini-4-hydrogen-low%2Cgemini-4-carbon%2Cgemini-helium-medium%2Cclaude-sonnet-5-5-xhigh%2Cgemini-4-neon-high%2Cgpt-6-2-sol%2Cgpt-6-2-sol-low%2Cgemini-helium-minimal%2Cgpt-6-1-terra%2Cclaude-sonnet-5-5%2Cgemini-4-carbon-low%2Cclaude-sonnet-5-5-low%2Cgpt-6-luna-low%2Cgpt-6-1-terra-medium%2Cgpt-6-1-terra-low%2Cgpt-6-2-sol-high%2Cgemini-4-hydrogen%2Cgemini-4-hydrogen-high%2Cclaude-opus-5-5-xhigh%2Cgpt-6-1-terra-xhigh%2Cgemini-helium%2Cgpt-6-1-terra-high%2Cclaude-opus-5-5-medium%2Cgemini-4-hydrogen-medium%2Cclaude-opus-5-5-high%2Cclaude-haiku-5-5%2Cclaude-haiku-5-5-xhigh%2Cclaude-haiku-5-5-high%2Cclaude-haiku-5-5-medium%2Cclaude-haiku-5-5-low&coding-agents=cost), OpenAI > Gemini > Anthropic. GPT 6.2 Sol (medium) seems a particularly sweet spot, and Neon beats Carbon.
  ![](https://files.s-anand.net/images/2026-12-20-aa-cost-per-task.avif)

## Mistakes I made

[Week ending 27 Dec 2026](https://www.s-anand.net/blog/mistakes-i-made/#week-ending-2026-12-27)

- I said **"practically every conference room TV can be controlled in a similar fashion"** after a demonstration of wireless Android TV control.\
  **Correction**: Android TVs are one opportunity. Samsung TVs run [Tizen](https://developer.samsung.com/smarttv/develop/faq/specifications-and-feature-support.html), and LG TVs run [webOS](https://webostv.developer.lge.com/faq/general-what-webos-tv). We need to establish what each platform allows before generalizing.\
  **MEDIUM · OVERSTATED**

  ![](https://files.s-anand.net/images/2026-12-27-til-tv-phone-remote.avif)

- I said **"MotherDuck or DuckDB, which ended up getting acquired by Amazon"** while discussing emerging analytics platforms.\
  **Correction**: Amazon acquired DuckLabs, the company employing DuckDB's core developers. MotherDuck is a separate company, and DuckDB's intellectual property remains with the nonprofit DuckDB Foundation. [DuckDB FAQ](https://duckdb.org/faq).\
  **MEDIUM · FALSE**
- I said DuckDB was **"faster than ClickHouse"** while comparing analytical databases.\
  **Correction**: DuckDB beats ClickHouse on some benchmarks, particularly in-memory analytics, but not universally. For example, ClickHouse's [SQL Mandelbrot benchmark](https://presentations.clickhouse.com/2026-release-26.7/) reports 518 ms versus DuckDB's 1,954 ms. Benchmark the workload before choosing.\
  **MEDIUM · OVERSTATED**
- I said **"Installation will require a wire"** while discussing deploying an APK to an Android phone.\
  **Correction**: Android 11 onwards supports installing and debugging apps wirelessly via ADB, without an initial USB connection. [Android documentation](https://developer.android.com/studio/run/device).\
  **MEDIUM · FALSE**
- I said **"That is something that Google Flow definitely does"** while advising participants to automate recording action items in spreadsheets.\
  **Correction**: The tool is [Google Workspace Studio](https://workspace.google.com/studio/), formerly Workspace Flows. Google Flow is a separate AI filmmaking tool.\
  **LOW · FALSE**
- I said **"starts up Windows within WebAssembly ... the entire ecosystem can be ported"** while demonstrating wasmr.\
  **Correction**: wasmr runs Windows applications using Boxedwine, an x86 emulator, and Wine, a Windows compatibility layer, rather than running Windows itself. Not every Windows application is compatible. [wasmr architecture](https://github.com/amanetize/wasmr).\
  **MEDIUM · OVERSTATED**
- I said **"you take a geometric mean of those, that gets far closer to correct"** while recommending token probabilities as confidence estimates.\
  **Correction**: Our experiment found first-token logprobs better at prioritizing reviews, not necessarily at estimating correctness probabilities: raw Brier scores were 0.148 for logprobs versus 0.119 for stated confidence (lower is better). We did not establish that geometrically averaging probabilities across multiple tokens improves calibration. [Our experiment](https://sanand0.github.io/llmevals/confidence-calibration/).\
  **HIGH · OVERSTATED**
- I said **"More than 2/3 of this group was not able to set up an agent"** while interpreting the GA6 Night Chart results.\
  **Correction**: Of 728 students, 493 scored zero, including 19 who saved a report link. This shows a large gap in successful unattended execution, but doesn't establish whether students couldn't schedule agents, chose not to attempt the question, or encountered other failures. Evidence: `~/code/tds-network-games/.private/ga6-grading/final/ga6-q2-night-chart.tsv`.\
  **HIGH · OVERSTATED**
- I said **"28% correlation"** between students' ad and animation preferences.\
  **Correction**: The correlation of 0.28 was between ads and posters. The ad-animation correlation was almost exactly zero (-0.003). Evidence: `~/code/tds-network-games/.private/ga6-grading/ga6-creation-analysis.json`.\
  **MEDIUM · FALSE**
- I said **"Cost, or number of tokens, makes no difference to preference"** while interpreting the GA6 animation results.\
  **Correction**: The observed rank correlation between generation cost and preference was just 0.053. Spending more wasn't a useful predictor of preference in this experiment, but that doesn't establish that additional spending has no causal effect. Evidence: `~/code/tds-network-games/.private/ga6-grading/ga6-creation-analysis.json`.\
  **MEDIUM · OVERSTATED**
- I said **"zero position bias"** based on the GA6 peer review votes.\
  **Correction**: Across 11,765 decisive votes, 49.7% favored the left entry. There is little evidence of aggregate directional bias, but individual biases, random clicking, and opposing preferences could still produce an even split. Evidence: `~/code/tds-network-games/.private/ga6-grading/d1/cards-export.json`.\
  **MEDIUM · OVERSTATED**
- I said **"96% of the 627 groups that submitted"** agreed on how to split their marks.\
  **Correction**: There were 627 students across 215 groups. Of these, 603 students in 201 groups agreed on a valid split: 96.2% of students and 93.5% of groups. Evidence: `~/code/tds-network-games/.private/ga6-grading/final/p2-split-the-marks.tsv`.\
  **MEDIUM · FALSE**
- I said **"Chat wasn't metered, but now is"** in The Excitement of Antigravity.\
  **Correction**: Higher-reasoning ChatGPT conversations now share my Codex usage allowance. Instant text chats, including web searches and Python execution, remain unlimited subject to abuse safeguards. [OpenAI documentation](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits).\
  **MEDIUM · OVERSTATED**
- I said **"DolphinGemma is an embedding model"** in Things I Learned.\
  **Correction**: DolphinGemma is a 400-million-parameter generative audio language model trained to predict subsequent dolphin sounds, not a dedicated embedding model. [Google's announcement](https://blog.google/innovation-and-ai/products/dolphingemma/).\
  **LOW · FALSE**
- I said **"reliably auto-allows every command"** in Things I Learned, describing Antigravity's permission settings.\
  **Correction**: The setting automatically approved many commands, but I found exceptions where dynamically generated commands still triggered permission prompts. Evidence: `~/Dropbox/notes/transcripts/2026-12-21 TDS Course Ideation.md:284`.\
  **LOW · OVERSTATED**

## Questions I was asked

[Week ending 27 Dec 2026](https://www.s-anand.net/blog/questions-i-am-asked/#week-ending-2026-12-27)

- **Question**: What should we ask an autonomous agent to explore if we give it hours of unsupervised execution time? Asked while designing experiments with long-running agents in sandbox environments.\
  **Answer**: If you're an expert in an area, let it discover something new that you can evaluate in seconds—Tamil film songs, for me. Otherwise, construct a benchmark first; let the agent decide how to improve against it.
- **Question**: How detailed should AI skills be as models get smarter? Asked after observing that additional instructions sometimes hurt the performance of stronger models.\
  **Answer**: Invest effort in a skill if it does something important that models cannot do today. If it needs ongoing maintenance, keep it small and let others improve it.
- **Question**: How do we distribute AI workflows across teams using different tools and operating systems? Asked while considering how marketing could reuse the innovation team's work without replicating its setup.\
  **Answer**: Let people work however they want, but publish the results in a shared folder in a decent format, ideally Markdown. Distribute a small skill pointing to the material—not copies of it—so access follows the end user's permissions.
- **Question**: How can developers get better at presenting what their agents have built? Asked after his explanation of an interactive demonstration was less clear than the demonstration itself.\
  **Answer**: You don't necessarily need to be the person who explains your creation; let it explain itself. If you must present, ask the agent what to show, say and click in 30 seconds, and practice that.
- **Question**: How do you run an innovation team that continually explores emerging AI capabilities? Asked after attending a meeting where team members demonstrated unrelated new AI experiments.\
  **Answer**: Their brief is "Amaze me." Every day, I either connect them to someone, ask them to apply it in another context, or ask them to park and document it; the last sentence is always, "Show me something new tomorrow."
- **Question**: Should we scale innovation or scale innovations? Asked while discussing resistance to getting everyone in a large organization to innovate.\
  **Answer**: Try the latter. A few people making small changes that catch on might be both easier and more effective than getting everybody to innovate.
- **Question**: Do people need to understand a methodology before adopting it? Asked while discussing resistance to adopting an unfamiliar innovation methodology.\
  **Answer**: Not anymore. Earlier, a human had to absorb the methodology; now the agent applies it and the human picks or approves the outcome.
- **Question**: How do we evaluate whether an AI workflow really works with a small model? Asked while designing an assessment where students could use frontier models to circumvent constraints.\
  **Answer**: Own the execution environment. Otherwise, they'll just run the dataset through Claude; use a time-limited VM and delegate setting it up to agents.
- **Question**: What do we do when domain experts haven't provided the promised test data? Asked while waiting for sample papers to benchmark a reference verification workflow.\
  **Answer**: Don't wait. Give the agent the meeting transcript, tell it the samples won't arrive for two weeks, ask it to find the best alternative sources and assemble a corpus, and proceed.
- **Question**: How will junior developers gain code-review expertise if agents write all the code? Asked after learning that I had largely stopped writing or closely reading code myself.\
  **Answer**: Arguably, we'll develop that experience faster. Where I used to review a pull request every two or three days, I can now review one every two or three minutes, judging the size and nature of the changes.
- **Question**: How should we think about hardware innovation when AI makes software so easy to build? Asked while discussing the limitations of controlling televisions and other consumer devices with agents.\
  **Answer**: Stop thinking of a TV as a TV; think of it as a server with a screen, processor and network connection whose software is malleable. We may be limited by hardware, but we're also limited by our imagination—and the latter is more in our control.
- **Question**: What makes a problem resistant to being solved entirely by an AI agent? Asked while designing assessments that frontier coding agents could not simply solve in one shot.\
  **Answer**: Three possibilities: something the agent does not know, something it cannot access, or something it is not smart enough to do. All three boundaries are moving, so don't expect the same question to remain agent-resistant indefinitely.
- **Question**: When should a salesperson involve the innovation team? Asked while understanding how innovation could support client conversations without being part of delivery.\
  **Answer**: Two situations: when a client asks for something that looks impossible, or when you want to show them something they didn't even know was possible.
- **Question**: How do we automate the decisions people make after reading an AI-generated report? Asked after marketing automated its trackers but managers still analyzed them and decided what to do.\
  **Answer**: Log every decision you make based on the tracker for five or six iterations. Give those examples to an agent and say, "Why should I have to sit and read and do this? You do it."
- **Question**: How do we ensure automatically recorded meeting action items actually get followed up? Asked after automating action-item capture but discovering that many items remained unaddressed.\
  **Answer**: Run a separate loop daily: read the tracker, emails and chats, and update each action's status and next steps. Refine the prompt over a few days rather than treating action-item capture as the end of the workflow.
- **Question**: How do we scale AI-based quality checklists across an organization? Asked while extending a brand-content reviewer to maintain consistency across multiple brands.\
  **Answer**: Automatically scan new material, score it against the checklist and email the relevant people about issues. Your job is to maintain the checklist and the flow, not run every review; it should work even when you're on leave.
- **Question**: How do we make AI-generated marketing graphics editable without regenerating the entire image? Asked while exploring how to change logos and colors in generated advertisements.\
  **Answer**: Tell the agent to create an HTML image rather than a static image.
- **Question**: What does voice-based AI interaction enable for people who already know how to use coding agents? Asked after observing that screen-aware voice agents seemed primarily useful to nontechnical users.\
  **Answer**: Some things are easier to point at and say than to type, especially while collaborating and reviewing an agent's work on a shared screen. The modality changes the workflow; a television could become a useful computing device.
- **Question**: How do you pick which technologies to adopt? Asked while comparing analytical databases and their respective strengths.\
  **Answer**: Minimize friction. A tool that runs on any OS, any cloud, or even in a browser with one click, and whose commands you can guess without reading the documentation, is incredibly powerful.
- **Question**: How should we present an AI solution's technology stack to a CIO? Asked while reviewing the architecture and technology slides of a sales presentation.\
  **Answer**: The CIO wants to know whether it works on THEIR stack, not yours. Show a matrix of technology ecosystems versus features, including what works and what's still work in progress.
- **Question**: How do we demonstrate that one agentic architecture is more deterministic and traceable than another? Asked while evaluating how to demonstrate repeatability of AI-generated analytical answers.\
  **Answer**: Ask each system the same question repeatedly and measure what percentage of answers match its most common answer. Make every experimental input, output and ideally the actual executed code inspectable.
