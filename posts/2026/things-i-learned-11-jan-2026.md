---
title: Things I Learned - 11 Jan 2026
date: 2026-01-11T00:00:00+00:00
categories:
- til
description: This week I learned that Software Heritage archives Git repositories, HTML accesskey adds keyboard shortcuts, effective learning needs testing and spacing, and discomfort can build freedom.
tags: [learning, learning-strategies, psychology, digital-archives]
---

This week, I learned:

- [Software Heritage](https://www.softwareheritage.org/) is a non-profit that archives software. You can [submit any Git repo](https://archive.softwareheritage.org/save/) for archival. Over 400 million projects have been archived so far.
- [CLIProxyAPI](https://help.router-for.me/) seems a good way to allow any CLI coding agent (Codex, Claude Code, etc.) to work with any provider (e.g. Gemini, OpenRouter, etc.) The documentation needs a few more examples, but it's usable.
  - `mise x github:router-for-me/CLIProxyAPI -- cli-proxy-api` starts a local server that proxies requests.
  - Create a [`config.yaml`](https://help.router-for.me/configuration/basic.html), update the keys, and configure your coding agent, e.g. [Codex](https://help.router-for.me/agent-client/codex.html) to use it.
  - It's also a good way to see what prompts are being sent by the various harnesses.
- [Everything Bad Is Good For You](https://www.goodreads.com/book/show/36085.Everything_Bad_is_Good_for_You) by Steven Johnson (2005) argues that pop culture isn't all bad. But it isn't all good either, unlike the book's claims. [Claude](https://claude.ai/share/15255c7e-c9ec-4251-8837-321612597c49)
  - Popular culture formats (e.g. video games, manga, soap operas, game shows) are steadily more cognitively demanding, complex.
  - They provide a dopamine kick from problem-solving.
  - These may have led to the Flynn Effect (rising IQs in 1990s-2000s). Or it may be due to nutrition, smaller families, education, etc.
  - Action games correlate with visual-spatial skills. Strategy games correlate with memory, planning. But is it causation? It doesn't always translate to real-world skills.
  - Also, side effects are real and bad: screen-time, addiction, misinformation, etc.
- The purpose of a featured image in a blog post is to help readers decide whether to read it. Share the article's output/focus (e.g. for data stories, products). Else a visual summary (e.g. sketchnote, comic capturing the essence). Else skip. Avoid stock photos. [#](https://gemini.google.com/u/2/app/a465e10b89d53dbc)
- [NFLSavant.com](https://nflsavant.com/about.php) has play-by-play data for NFL games.
- Ten of the least well known psychology / sociology research findings. [ChatGPT](https://chatgpt.com/share/695cd05c-df64-8003-87e1-ad47ed8ef2a1)
  - Learning styles are a myth. People might _prefer_ visual / audio / ... learning but it doesn't help learning. **Mix learning modes**. NotebookLM can help.
  - Casual acquaintances help find new information or jobs much more than close friends, since they're in different social circles. **Nurture weak ties**. Use a relationship architect.
  - Tell a lie often enough and people mistake familiarity for truth. **Fact-check habitually**.
  - The more you see / hear something the more you like it. (Exposure effect.) **Expose to good things**.
  - When others mess up, we blame them. When we mess up, we blame the situation. (Attribution error.) **Pause before judging**.
  - Sometimes, rewarding people makes them like doing it less. (Overjustification effect.)
  - People who know less over-estimate their knowledge. (Dunning-Kruger effect.) **Habitualize calibration** via feedback and tests.
  - People do worse when they're afraid their failure will reflect on their stereotype. (Stereotype threat.) **Practice emotional resets**.
  - Higher expectations lead to better performance. (Pygmalion effect.) **Engineer positive expectations**.
  - Benevolent sexism (e.g. protective paternalism) can be harmful too. **Scan for well-meaning bias**.
- Liberalism => economic growth, peace and expanding rights. Also colonial violence, exclusions (women, slavery, ...), and eroding community. It is vulnerable to authoritarianism (e.g. emergency powers, recessions). Since 2006, democracy has _consecutively_ declined, reversing half the progress since WW2. But alternatives are unclear. [Claude](https://claude.ai/public/artifacts/80d7c519-d431-41e5-8916-926ec433499f)
- Notes from [The Periodic Table](https://www.goodreads.com/book/show/427282.The_Periodic_Table) by Primo Levi.
  - Pure Zinc does not dissolve easily in sulphuric acid. An impurity like Copper Sulphate pulls electrons from Zinc and offers them to Hydrogen ions, speeding up the reaction. Impurities, foreign bodies, etc. have a purpose, too.
  - Discomfort = Information. Overcoming discomfort = Capability. Capability = Freedom. Therefore: **Seeking discomfort** (carefully, purposefully) = Building freedom.
  - Simple != Easy. Simple = Clear. Clear = Actionable.
  - Indifference often feels like malice.
  - ⭐ Analogies have limits. (The Map is not the Territory.) When using analogies, always explore where, when and why _they will break_. Pay close attention near _where_ they break.
  - ⭐ Knowledge vanishes with people unless written down. Write "Do X. Because of Y. Unless Z changes." The last two are critical.
  - I could NOT have read the book without a Randall Munroe re-styling. I cried anyway.
- "There's about 300-400 that were corporate assets. One watched them all the time. These are people who in 15 years could be CEO. There's something about them that caught your fancy when you were in a meeting... brilliant ideas that challenged your thinking... We called them "Corporate Assets" and tracked them, to make sure we game-planned them, give them the right assignments." [Indra Nooyi, The Knowledge Project](https://youtu.be/E50ix2Y62y4?t=1613)
- [`justhtml`](https://pypi.org/project/justhtml) is a fast enough pure Python fully HTML5 compliant library. For a faster, mostly compliant solution, [`html5-parser`](https://pypi.org/project/html5-parser/) with `lxml` works.
- The [accesskey](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/accesskey) attribute works a bit like magic. Adding an `accesskey="h"` on a home page link, or an `accesskey="t"` on a theme toggle button automatically enables keyboard shortcuts Alt+H or Alt+T to activate them. (Varies by browser and OS, but hovering shows the shortcut!)
- Familiarity and recency feel like learning but they're not. Instead: Take tests. Review (spaced repetition). Interleave learning. That's what helps. [Claude](https://claude.ai/public/artifacts/8e5076f4-84c9-497a-ad38-d5654ae3f3b4)
  - [Make It Stick (Peter C. Brown, 2014)](https://www.goodreads.com/book/show/18770267-make-it-stick)
  - [A Mind for Numbers (Barbara Oakley, 2014)](https://www.goodreads.com/book/show/18693655-a-mind-for-numbers)
  - [Ultralearning (Scott Young, 2019)](https://www.goodreads.com/book/show/44770129-ultralearning)
  - [How to Take Smart Notes (Sönke Ahrens, 2017)](https://www.goodreads.com/book/show/34507927-how-to-take-smart-notes)
