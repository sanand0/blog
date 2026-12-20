---
title: Things I Learned - 20 Dec 2026
date: 2026-12-20T00:00:00+00:00
categories:
  - til
description: "I learned that Microsoft's FreeHand is a tiny AI harness, DolphinGemma embeds dolphin communication, and Dropbox has a Linux CLI. I also found a safer way to run dprint on Markdown in VS Code. "
tags: [personal-update, ai-agents, developer-tools]
---

This week, I learned:

- Since my enterprise Gemini blocks the `agy` config for tool permissions to "always-proceed" (denied by admin), my `permissions.allow` list includes `sudo`, `rm`, `npx`, `uv`, `docker`, `curl`, ... You know that nervous laugh that builds up before the roller-coaster is about to turn you upside down? That's building up right now!
  - A few hours later, I replaced it with `command(regex:(?s).*)` which reliably auto-allows every command. Death to timidity!
- Microsoft's [FreeHand](https://github.com/microsoft/FreeHand) is a minimal harness - even more minimal than Pi. It works with your ChatGPT / GitHub Copilot subscription, or API keys. Re-inforces that models continue to internalize harness learnings. Try it with `uvx --from freehand-ai freehand`.
- [DolphinGemma](https://deepmind.google/models/gemma/dolphingemma/) is an embedding model for Dolphin communication! It's 20 months old but I heard about it for the first time today. The embedding space is pretty diverse: [Bird songs](https://birdnet.cornell.edu/), [Animal sounds](https://github.com/earthspecies/aves), [Species bioacoustics](https://www.earthspecies.org/), [Smells](https://www.osmo.ai/), [AlphaGenome](https://deepmind.google/science/), [Coughs](https://developers.google.com/health-ai-developer-foundations/hear), [Brainwaves](https://github.com/facebookresearch/universal-brain), [SleepFM](https://github.com/zou-group/sleepfm-clinical), [Microbiomes](https://github.com/LironZa/MBEmbed), [Earthquakes](https://github.com/omarmohamed15/U-Trans), [Cosmic light spectra](https://github.com/PolymathicAI/AstroCLIP), [Radio waves](https://github.com/AI4Wireless/LAM4PHY_6G/), [Human life trajectories](https://life2vec.dk/), [Robotic touch](https://github.com/facebookresearch/sparsh), [Flavors](https://github.com/lamypark/FlavorGraph), [Cells](https://github.com/bowang-lab/scGPT), [Crystals & materials](https://github.com/materialsintelligence/mat2vec), [Particle jets](https://github.com/uhh-pd-ml/omnijet_alpha), [Atmosphere](https://www.microsoft.com/en-us/research/project/aurora/), ... <!-- https://gemini.google.com/u/1/app/0359a6b33294e797 -->
- My main problem with the [dprint VS Code extension](https://marketplace.visualstudio.com/items?itemName=dprint.dprint) is that I can't pass a config file path. I use it mainly to format Markdown files and keep my [dprint.jsonc](https://github.com/sanand0/scripts/blob/343c8c330c7b05b40f4f9e1cc1956245bd9cf5f3/dprint.jsonc) config independent. My alternative is [Custom Local Formatters](https://marketplace.visualstudio.com/items?itemName=jkillian.custom-local-formatters) that gives me more flexibility and lets me use:
  ```jsonc
  {
    "customLocalFormatters.formatters": [
      {
        "command": "dprint fmt --stdin md --config ~/code/scripts/dprint.jsonc",
        "languages": ["markdown"]
      }
    ],
    "[markdown]": {
      "editor.defaultFormatter": "jkillian.custom-local-formatters"
    }
  }
  ```
- Dropbox has a [Linux CLI](https://help.dropbox.com/installs/linux-commands).
  - `dropbox stop` is useful to pause sync before a flight.
  - `dropbox filestatus $FILES` shows the status of specific files. Useful to know if it got sync-ed before a flight.
  - `dropbox status` shows what it's doing right now.
- [Skydive](https://x.com/OpenAI/status/2132557293476823050) completely changes how I think of working with computers. This feels like screen-sharing with someone as fast on the keyboard as [Jaidev](https://jaidevd.com/)!
- A few tips from [How I’m using AI without losing my mind](https://newsletter.pathlesspath.com/p/how-im-using-ai-without-losing-my):
  - Try more new things. AI makes that easier.
  - "Hire" services. An auditor, a lawyer, a sommelier, ...
  - Have it monitor more things.
  - Dictate more. Type less.
  - Change interfaces. Every website / app can now have the interface YOU need.
  - Give AI feedback. Helps it learn, helps you know yourself.
  - Have fun, consciously!
- The [Element Capture API](https://developer.chrome.com/docs/web-platform/element-capture) lets you capture a DOM element or a region of a tab. [screen-portal](https://github.com/conroyp/screen-portal) is a simple tool that applies this idea to capture a region and re-share it as a tab.

## Mistakes I made

[Week ending 20 Dec 2026](https://www.s-anand.net/blog/mistakes-i-made/#week-ending-2026-12-20)

- I said **"They were outside Hiroshima and Nagasaki"** when asked about survivors of the atomic bombings.\
  **Correction**: Many people survived within the cities themselves. Survivors, known as hibakusha, have documented their experiences extensively. [Survivor testimony at the United Nations](https://transcripts.un.org/en/asset/k15/k15w72eejc).\
  **LOW · FALSE**
- I said **"I don't need to download the model. It comes with the browser"** while explaining Edge's Prompt API.\
  **Correction**: Edge manages the model download for us, but an initial download is still required. The model is then shared across websites, subject to hardware, storage and enterprise policy requirements. [Microsoft Prompt API documentation](https://learn.microsoft.com/en-us/microsoft-edge/web-ai/prompt-api).\
  **MEDIUM · OVERSTATED**
- I said **"90% of all decisions are emotion and subconscious. Logic then tries to retrofit"** while discussing personal decision-making.\
  **Correction**: Emotions influence our decisions, and we sometimes rationalize our choices afterward. There is no established percentage of decisions attributable to unconscious or emotional processes. [Research review](https://doi.org/10.1017/S0140525X12003214).\
  **MEDIUM · UNSUPPORTED**

  ![](https://files.s-anand.net/images/2026-12-20-til-prompt-emotion-vs-reason.avif)

- I said **"each becomes its own SVG layer"** while explaining Nano Banana's image decomposition capabilities for packaging design.\
  **Correction**: Google Flow's Image Extract tool separates an image into up to six transparent PNG layers. Its SVG Editor is a separate tool for generating vector artwork. [Google Flow documentation](https://support.google.com/flow/answer/16729550).\
  **MEDIUM · FALSE**
- I said **"WebMCP on the server side"** while explaining how agents interact with web applications, and implied general agent-browser support.\
  **Correction**: MCP connects agents to external services; WebMCP exposes tools from within a browser tab. WebMCP is still an experimental browser standard, not a universally supported server-side protocol. [Chrome: When to use WebMCP and MCP](https://developer.chrome.com/docs/ai/webmcp/compare-mcp).\
  **MEDIUM · FALSE**

## Questions I was asked

[Week ending 20 Dec 2026](https://www.s-anand.net/blog/questions-i-am-asked/#week-ending-2026-12-20)

- **Question**: When is it worth using the smartest, most expensive AI model? Asked while discussing how I manage my AI usage limits.\
  **Answer**: Use higher intelligence to improve lower intelligence. I had my smartest model analyze successful conversations with my weakest model and design a workflow where a deterministic program keeps prompting it to execute the next step until done.
- **Question**: Does everyone need the same training to become an AI builder? Asked after a non-technical HR employee independently built and distributed an application.\
  **Answer**: No. Some people you don't have to tell anything, some you tell what to get done without telling them how, and some you need to tell how as well.
- **Question**: What should we measure when benchmarking autonomous agents on real work? Asked while proposing a benchmark giving agents unrestricted task execution without human guidance.\
  **Answer**: Look for two things: something I thought was not possible is now possible, AND it is useful. Just knowing that an agent completed some arbitrary task doesn't tell us much.
- **Question**: What changes when agents become capable enough to orchestrate humans? Asked while discussing models that generate ideas and delegate to other models.\
  **Answer**: Explore both whether the agent can learn to replicate what you do and whether it can give YOU work. Instead of you managing an agent, it comes to you with the ten decisions where your context, intelligence or authority is needed.
- **Question**: Should an AI-generated presentation be delivered as one narrated video? Asked while discussing avatar-based explanations of weekly innovation updates.\
  **Answer**: No. Make the content an interactive HTML page with a small video explaining it, so I can jump to whichever portion interests me rather than sit through the whole video.
- **Question**: How much of an AI demonstration should be aspirational versus immediately usable? Asked while choosing between reliable voice cloning and more ambitious video-generation examples.\
  **Answer**: Spend 20% of the time showing impressive stuff, and 80% showing what people can do on their own machines today. As the ambitious stuff becomes easier, give that to them too.
- **Question**: How can multiple personal AI agents collaborate even when my computer is switched off? Asked while demonstrating a shared task system connecting agents from different providers.\
  **Answer**: Use a hosted shared task queue and the AI providers' own scheduling capabilities. Each agent wakes up periodically, checks if there's work for it, takes it up, does it and submits the result.
- **Question**: How do I find more ambitious AI problems when most things I can think of are becoming easy? Asked while discussing how rapidly the boundaries of AI capability are moving.\
  **Answer**: Find people who are harder to satisfy than you. Why am I taking the trouble of inventing hard problems when domain experts already have them?
- **Question**: What does AI-enabled process re-engineering mean, as opposed to building an AI product? Asked after an AI-generated CAD demonstration failed to meet practical engineering requirements.\
  **Answer**: I don't want to sell the steam engine; I want to be the person who tells the factory how to reorganize around it. Discover what's becoming easier and therefore which existing practices need to change; if something is still too hard, revisit it in three months.
- **Question**: Is an agent's plan-check-repair loop the same as a continuous learning loop? Asked while reviewing a methodology for improving accuracy on enterprise data questions.\
  **Answer**: No. Plan-check-repair happens within each question; outside that is another loop where we look at which questions weren't answered well, why, and what to improve.
- **Question**: What should we improve next after automating a business report? Asked while reviewing an automatically generated marketing lead report.\
  **Answer**: Do the reader's work. The report exists to trigger actions; draft the emails or execute the next step rather than just making the report look better.
- **Question**: Should I develop my own mental model before asking AI to solve a complex problem? Asked while struggling to conceptualize a general-purpose information processing platform.\
  **Answer**: Having a mental model helps. But why not ask AI to help you build that mental model itself, rather than waiting until you have one?
- **Question**: How do we distinguish an AI accuracy problem from a missing-data problem? Asked after an enterprise-data benchmark appeared to plateau well below perfect accuracy.\
  **Answer**: Make it explicit upfront which questions can at all be answered from the dataset.
- **Question**: How can we make AI meeting copilots useful when their general advice isn't good enough? Asked after a live meeting copilot generated poor suggestions from conversation captions.\
  **Answer**: Expand the sources and narrow the interventions. Look at meeting objectives, who hasn't spoken and audience attention; give one useful tip rather than competing to provide comprehensive advice.
- **Question**: How can we gradually move from a manual coordination workflow to an autonomous agent? Asked after demonstrating an HR dashboard supporting background verification coordination.\
  **Answer**: Start with a daily dry run: these are the emails I'll send, these are the chats and spreadsheet updates I'll make; tell me what to change, and I'll execute if you approve. Automate even the prompting once that works.
- **Question**: Should we apply our intelligence on top of the wisdom of crowds or feed it into the crowd? Asked after the average student forecast was almost exactly the correct answer.\
  **Answer**: Feed it into the crowd. In our experiment, applying individual intelligence on top of collective intelligence didn't improve things; consult the crowd before trusting your own intelligence.
