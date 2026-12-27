---
title: Mistakes I made
description: What I got wrong, and what I should say instead. This excludes opinions, predictions, harmless approximations, and debatable claims.
tags: [fact-checks, corrections]
---

## Week ending 27 Dec 2026 {#week-ending-2026-12-27}

- I said **"practically every conference room TV can be controlled in a similar fashion"** after a demonstration of wireless Android TV control.\
  **Correction**: Android TVs are one opportunity. Samsung TVs run [Tizen](https://developer.samsung.com/smarttv/develop/faq/specifications-and-feature-support.html), and LG TVs run [webOS](https://webostv.developer.lge.com/faq/general-what-webos-tv). We need to establish what each platform allows before generalizing.\
  **MEDIUM · OVERSTATED**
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

## Week ending 20 Dec 2026 {#week-ending-2026-12-20}

- I said **"They were outside Hiroshima and Nagasaki"** when asked about survivors of the atomic bombings.\
  **Correction**: Many people survived within the cities themselves. Survivors, known as hibakusha, have documented their experiences extensively. [Survivor testimony at the United Nations](https://transcripts.un.org/en/asset/k15/k15w72eejc).\
  **LOW · FALSE**
- I said **"I don't need to download the model. It comes with the browser"** while explaining Edge's Prompt API.\
  **Correction**: Edge manages the model download for us, but an initial download is still required. The model is then shared across websites, subject to hardware, storage and enterprise policy requirements. [Microsoft Prompt API documentation](https://learn.microsoft.com/en-us/microsoft-edge/web-ai/prompt-api).\
  **MEDIUM · OVERSTATED**
- I said **"90% of all decisions are emotion and subconscious. Logic then tries to retrofit"** while discussing personal decision-making.\
  **Correction**: Emotions influence our decisions, and we sometimes rationalize our choices afterward. There is no established percentage of decisions attributable to unconscious or emotional processes. [Research review](https://doi.org/10.1017/S0140525X12003214).\
  **MEDIUM · UNSUPPORTED**
- I said **"each becomes its own SVG layer"** while explaining Nano Banana's image decomposition capabilities for packaging design.\
  **Correction**: Google Flow's Image Extract tool separates an image into up to six transparent PNG layers. Its SVG Editor is a separate tool for generating vector artwork. [Google Flow documentation](https://support.google.com/flow/answer/16729550).\
  **MEDIUM · FALSE**
- I said **"WebMCP on the server side"** while explaining how agents interact with web applications, and implied general agent-browser support.\
  **Correction**: MCP connects agents to external services; WebMCP exposes tools from within a browser tab. WebMCP is still an experimental browser standard, not a universally supported server-side protocol. [Chrome: When to use WebMCP and MCP](https://developer.chrome.com/docs/ai/webmcp/compare-mcp).\
  **MEDIUM · FALSE**

## Week ending 13 Dec 2026 {#week-ending-2026-12-13}

- I said **"You have 20 minutes"** while describing the [time-use data journalism exercise](https://files.s-anand.net/pages/time-use-charts/) to journalists.\
  **Correction**: Students had 45 minutes: 15 minutes to research independently and 30 minutes to agree on a story and create a poster.\
  **LOW · FALSE**
- I said **"using a smart model to fine-tune a model"** while demonstrating AI-assisted exercise analysis.\
  **Correction**: I had an LLM benchmark existing pose detection models and write formulas that score joint angles. We didn't need to fine-tune the models themselves. This is an interesting example of using expensive intelligence once to create a cheap, reusable solution.\
  **MEDIUM · FALSE**
- I said **"that barely seems to be a problem these days"** while recounting Simon Willison's observations about prompt injection.\
  **Correction**: Simon's prediction of a major prompt injection disaster hasn't come true yet. Models and safeguards are getting better, but that doesn't mean the problem has gone away. [His podcast discussion](https://simonwillison.net/2026/Nov/29/lennys-podcast/) is encouraging, not proof that agents are safe.\
  **HIGH · OVERSTATED**
- I said **"you can at most share one tab, but I can't share a DOM element"** while exploring improvements to browser-based screen sharing.\
  **Correction**: Chrome already has an [Element Capture API](https://developer.chrome.com/docs/web-platform/element-capture) that lets web apps capture a specific HTML element, excluding the rest of the page. We may not need an extension or browser modification.\
  **MEDIUM · OVERSTATED**

## Week ending 06 Dec 2026 {#week-ending-2026-12-06}

- I said **"you only need 30 people"** to estimate a survey response with 2% prevalence to within five percentage points.\
  **Correction**: Even if NONE of the 30 people say yes, the actual percentage could be as high as 11.6% at 95% confidence. We need to specify how confident we want to be before deciding how many people to survey. [Calculation method](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm).\
  **MEDIUM · OVERSTATED**
- I said **"Then it is just quoting from there"** upon discovering that a survey report whose results an LLM closely reproduced was publicly available.\
  **Correction**: AI might have read the report during training. Or it might have guessed well. We don't know. Let's try with unpublished surveys.\
  **MEDIUM · UNSUPPORTED**
- I said **"which justifies why every element of the skill would be required"** when recommending benchmarks comparing AI performance with and without a skill.\
  **Correction**: That tells us whether the skill helps, not which parts help. To figure that out, remove parts of the skill and see if the results get worse.\
  **MEDIUM · FALSE**
- I said **"it's only with the extension that you can schedule it in an automated way"** when discussing browser-based synchronization.\
  **Correction**: Chrome supports [periodic background sync](https://developer.chrome.com/docs/capabilities/periodic-background-sync) for installed web apps too. But Chrome decides when to run it. We can't specify an exact schedule.\
  **LOW · FALSE**
- I said **"I can't give you the right to only add files, not delete files"** while explaining Google Drive's permissions.\
  **Correction**: Google Shared Drives have a [Contributor role](https://support.google.com/a/users/answer/12380484) that lets people add and edit files but not trash them. They can still overwrite existing content, though.\
  **MEDIUM · OVERSTATED**
- I said **"Teams or others, which don't support this"** while demonstrating real-time speech translation in Google Meet.\
  **Correction**: Teams has an [Interpreter agent](https://support.microsoft.com/en-us/teams/copilot/interpreter-in-microsoft-teams-meetings-and-calls) that translates speech in real time and can even sound like the speaker.\
  **MEDIUM · FALSE**
- I said **"you can shoot yourself in the foot by submitting a wrong expense, worst case"** when discussing AI automation of employee-facing enterprise applications.\
  **Correction**: What if the agent submits the same expense 100 times? Even normal employee permissions can cause damage at scale. Limit how much an agent can do, not just what it can do.\
  **HIGH · OVERSTATED**
- I said **"found one site that so far had not been documented anywhere"** when recounting an AI-assisted discovery of a Maya archaeological site.\
  **Correction**: [Pietro Miotti's agents](https://pietromiotti.com/latest/maya-site/) found the site using LiDAR data, not satellite photos. But archaeologists had already published it in 2025. The agents were good at finding the site, not so good at finding the paper!\
  **MEDIUM · FALSE**

## Week ending 29 Nov 2026 {#week-ending-2026-11-29}

- I said **"an obfuscated or complicated unguessable link, which is perfectly fine"** when discussing an experimental MCP server controlling a phone through a Cloudflare tunnel.\
  **Correction**: An unguessable URL alone is insufficient protection for a service exposing sensitive device-control capabilities, even during experimentation. URLs can leak through logs, browser history and other systems. Use authentication, restricted permissions and network isolation wherever possible. [Cloudflare: Protecting self-hosted applications](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/self-hosted-public-app/).\
  **HIGH · OVERSTATED**
- I said **"everything that we keep adding will go to people when they need it"** while proposing skills as an enterprise knowledge-distribution mechanism.\
  **Correction**: Shared skills can improve knowledge discovery, but automatic invocation depends on the agent recognizing their relevance, the installed skill version, trigger descriptions, permissions and available context. Measure retrieval recall and verify that updates propagate before relying on skills as a knowledge-distribution mechanism. [Google: Create and manage skills](https://docs.cloud.google.com/gemini/enterprise/docs/skills).\
  **MEDIUM · OVERSTATED**
- I said **"we can also extract that confidence level and mark"** while explaining how recorded homework responses could be assessed.\
  **Correction**: Speech contains acoustic cues associated with perceived and subjective confidence, but these are not automatically reliable measures of a student's actual confidence or understanding. Before using inferred confidence in grading, validate it against independent measurements and test for biases associated with accent, language and speaking style. [Research on confidence and accuracy in speech prosody](https://pubmed.ncbi.nlm.nih.gov/33756151/) · [Research on accent and perceived credibility](https://pubmed.ncbi.nlm.nih.gov/31293191/).\
  **MEDIUM · UNSUPPORTED**
- I said **"Telegram Web doesn't support calls"** while demonstrating a conversational AI agent.\
  **Correction**: Telegram WebK supports voice calls, video calls and screen sharing, including calls between web and native clients. Compatibility may vary by browser, web-client variant and version. [Telegram WebK changelog](https://github.com/TelegramOrg/Telegram-web-k/blob/master/CHANGELOG.md).\
  **MEDIUM · FALSE**
- I said **"your laptop audio will not appear on Meet"** while advising someone to play a downloaded video through a browser tab.\
  **Correction**: Since December 2025, Google Meet has supported sharing system audio when presenting a window or the entire screen on supported operating systems, including Windows 11 and macOS 14.2 or newer. Sharing a browser tab remains a useful alternative, particularly on unsupported systems. [Google Workspace announcement](https://workspaceupdates.googleblog.com/2025/12/share-devices-audio-when-presenting.html) · [System requirements](https://support.google.com/meet/answer/16581830).\
  **LOW · OVERSTATED**
- I said **"I can just blindly and insecurely share any kind of HTTP service"** when explaining the benefits of Tailscale.\
  **Correction**: Tailscale encrypts network traffic and restricts connectivity according to tailnet access policies. It does not eliminate application vulnerabilities, compromised devices, unauthorized access by permitted peers, or accidental exposure through other network interfaces. Sensitive services still need appropriate access controls and, where warranted, application-level authentication. [Tailscale security best practices](https://tailscale.com/docs/reference/best-practices/security).\
  **HIGH · OVERSTATED**
- I said **"bookmarklets are a great way of bypassing all kinds of controls"** while demonstrating browser customization without extensions.\
  **Correction**: Bookmarklets allow user-initiated JavaScript to modify webpages without installing extensions. They are not a general mechanism for bypassing browser security, server-side authorization, cross-origin restrictions or organizational security policies. Technical feasibility does not imply authorization. [Chromium security FAQ](https://chromium.googlesource.com/chromium/src/+/refs/heads/main/docs/security/faq.md) · [MDN: Same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy).\
  **MEDIUM · OVERSTATED**
- I said **"The only animal that preferred freeloading was the domesticated cat"** while explaining contrafreeloading.\
  **Correction**: Many tested animal species are willing to work for food even when equivalent food is freely available, but willingness is different from preference. A 2024 study of 38 domestic dogs found that they were willing to work for food but did not prefer doing so. Cats are not unique in this respect, and individual cats also exhibit varying degrees of contrafreeloading. [2024 dog study](https://doi.org/10.1038/s41598-024-51663-x) · [2021 cat study](https://doi.org/10.1007/s10071-021-01530-3).\
  **MEDIUM · FALSE**
- I said **"that is the spread of the scores, which means that there's a certain amount of skill involved near the top"** while interpreting an examination game's score distribution.\
  **Correction**: Score dispersion alone cannot establish that an assessment differentiates participants by skill. Random events can produce score dispersion even among equally skilled players. Estimate the contribution of skill through repeated attempts, controlled random seeds, simulations of baseline strategies, and consistency across independent trials. [Ofqual: Assessment reliability](https://www.gov.uk/government/publications/reliability-of-assessment-compendium/introduction-to-the-concept-of-reliability).\
  **MEDIUM · UNSUPPORTED**
- I said **"only a single binary, and it can be directly executed across operating systems"** while recommending Rust for a cross-platform CLI.\
  **Correction**: Rust allows us to maintain one codebase and distribute a standalone executable for each supported operating system and architecture. Conventional native Rust binaries must be compiled separately for the relevant compilation targets; the same executable does not ordinarily run directly on Windows, macOS and Linux. [Rust platform support](https://doc.rust-lang.org/stable/rustc/platform-support.html).\
  **LOW · FALSE**
- I said **"the newer codecs ... they're not supported by most browsers"** while advising against exploring video compression.\
  **Correction**: Modern codecs such as AV1 already have widespread browser decoding support and substantial desktop encoding support. Encoding availability, hardware acceleration, compression efficiency and computational cost vary by device and browser. Test these using VideoEncoder.isConfigSupported() and representative recordings before dismissing newer codecs. [MDN: Codec selection](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Codec_selection).\
  **MEDIUM · OVERSTATED**
- I said **"The File Reader API lets you access a folder where you can just save whatever files you want"** while discussing browser-based application storage.\
  **Correction**: The FileReader API reads the contents of files or blobs. The File System Access API provides directory selection and file-writing capabilities, subject to browser support and user permissions, through methods such as showDirectoryPicker() and createWritable(). [MDN: FileReader](https://developer.mozilla.org/en-US/docs/Web/API/FileReader) · [MDN: File System API](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API).\
  **LOW · FALSE**
- I said **"The mountain near Hollywood where they have the statues of the four presidents"** while suggesting visual metaphors for presentations.\
  **Correction**: Mount Rushmore National Memorial is in the Black Hills of South Dakota, not near Hollywood, California. Its sculptures depict George Washington, Thomas Jefferson, Theodore Roosevelt and Abraham Lincoln. [US National Park Service](https://www.nps.gov/articles/000/mount-rushmore-national-memorial-501080.htm).\
  **LOW · FALSE**

## Week ending 22 Nov 2026 {#week-ending-2026-11-22}

- I said **"if any system of intelligence is able to figure out if that input is correct or wrong, they will learn it"** while explaining reinforcement learning to students.\
  **Correction**: Having an objective verifier makes reinforcement learning possible but does not guarantee successful learning. Exploration, computational complexity, training resources, reward design and generalization remain important constraints. Even with instantaneous, inexpensive verification, discovering a correct solution can be computationally prohibitive. [Research on statistical limits of reinforcement learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC13341602/) · [OpenAI: Reward hacking](https://openai.com/index/chain-of-thought-monitoring/).\
  **HIGH · OVERSTATED**
- I said **"they read the PNG compression almost like they read English"** while demonstrating LLMs interpreting Base64-encoded images.\
  **Correction**: Some reasoning models can reconstruct tiny 8×8 images from Base64-encoded PNG files without external tools. In our experiment, GPT-6 Sol decoded all 35 inputs across five formats, but PNG decoding took most of a minute and cost 4–7 cents per image. This demonstrates a remarkable binary-decoding capability, not general fluency in reading compressed images comparable to natural language. [Experiment methodology and results](https://github.com/atharva-729/base64-image-probe).\
  **MEDIUM · OVERSTATED**
- I said **"the brightness of red, yellow, green"** while explaining the BMP image format.\
  **Correction**: Conventional RGB bitmaps represent colors using red, green and blue components. Indexed bitmaps may instead store references to a color palette. The particular experiment used one-bit monochrome BMP files. [Microsoft: Bitmap storage](https://learn.microsoft.com/en-us/windows/win32/gdi/bitmap-storage) · [Microsoft: RGBQUAD structure](https://learn.microsoft.com/windows/win32/api/wingdi/ns-wingdi-rgbquad).\
  **LOW · FALSE**
- I said **"the entire history of the chat gets passed for every subsequent request"** while advising developers on reducing Codex token consumption.\
  **Correction**: Continuing a session generally carries forward conversational context, but not necessarily the entire original history. Codex automatically compacts conversations when they approach a configured context threshold, replacing earlier material with a smaller representation. Prompt caching can also substantially reduce the cost of repeated input tokens. Evaluate actual token usage, cached tokens and compaction events before deciding whether to restart sessions. [OpenAI: Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) · [OpenAI: Compaction](https://developers.openai.com/api/docs/guides/compaction).\
  **MEDIUM · OVERSTATED**
- I said **"Atul Gawande went, ran a bunch of surveys"** while explaining how empowering nurses to enforce checklists reduced hospital infections.\
  **Correction**: The well-known catheter-infection intervention described in The Checklist Manifesto was pioneered by Peter Pronovost and his colleagues. Their intervention included an evidence-based checklist, staff education, standardized supplies and authority for nurses to stop noncompliant catheter insertions. A subsequent Michigan study involving 103 ICUs reported a 66% reduction in infection rates at 16–18 months. Gawande separately helped lead the WHO Surgical Safety Checklist study. [Original Michigan study](https://pubmed.ncbi.nlm.nih.gov/17192537/) · [Johns Hopkins intervention](https://pubmed.ncbi.nlm.nih.gov/15483409/) · [WHO surgical checklist study](https://pubmed.ncbi.nlm.nih.gov/19144931/).\
  **MEDIUM · FALSE**
- I said **"Atul Gawande ... used to be the Surgeon General of the US"** while introducing The Checklist Manifesto.\
  **Correction**: Atul Gawande is a surgeon, author and public-health researcher who served as Assistant Administrator for Global Health at USAID from January 2022 to January 2025. He was not the US Surgeon General. [Atul Gawande's biography](https://atulgawande.com/about/).\
  **LOW · FALSE**
- I said **"get washed ... at water at 120°C"** while illustrating surgical safety checklists.\
  **Correction**: Surgical instrument cleaning and sterilization are separate processes. Steam sterilization requires controlled temperature, pressure and exposure time, commonly 121°C for 30 minutes or 132°C for four minutes for wrapped instruments under specified autoclave conditions. The WHO Surgical Safety Checklist asks nurses to confirm sterilization, including sterility-indicator results, before incision. [CDC: Steam sterilization](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/steam-sterilization.html) · [WHO: Surgical safety checklist](https://www.ncbi.nlm.nih.gov/books/NBK143238/).\
  **LOW · FALSE**
- I said **"there aren't many professions, if any, where the agents are being beaten by experts"** while presenting GDPval results to experienced professionals.\
  **Correction**: Frontier AI models increasingly match or outperform expert-produced deliverables on selected, well-specified knowledge-work tasks across 44 occupations. GDPval measures performance on these sampled tasks, not overall professional competence. It does not establish superiority in entire occupations, particularly where work involves ambiguous requirements, interpersonal relationships, accountability or sustained real-world execution. [OpenAI: GDPval methodology and limitations](https://openai.com/index/gdpval/).\
  **HIGH · OVERSTATED**
- I said **"Anything that has been published, it has read"** while explaining why AI agents have an advantage over human domain experts.\
  **Correction**: Frontier models are trained on extensive but selective collections of publicly available, licensed and generated data. Published material may be excluded because of paywalls, access restrictions, filtering, collection dates or other dataset-selection decisions. Even inclusion in training data does not guarantee accurate recall or comprehension. [OpenAI: Approach to training data](https://openai.com/index/approach-to-data-and-ai/).\
  **MEDIUM · OVERSTATED**

## Week ending 15 Nov 2026 {#week-ending-2026-11-15}

- I said **"US ... is supposed to airdrop support within 24 hours of incidents"** while discussing Singapore's defence arrangements.\
  **Correction**: Singapore and the United States are close defence partners, but Singapore is not a US treaty ally and has no established blanket entitlement to American military intervention within 24 hours. Singapore explicitly plans its national defence without assuming that another country will rescue it. [Singapore Ministry of Defence: Defence Minister's 2025 speech](https://www.mindef.gov.sg/news-and-events/latest-releases/04mar25_speech3/) · [Singapore Ministry of Defence: Parliamentary reply, 13 January 2026](https://www.mindef.gov.sg/news-and-events/latest-releases/13jan26-pq3/).\
  **MEDIUM · UNSUPPORTED**
- I said **"Mansa Musa was ... 12th century"** while comparing the wealth of historical rulers with modern billionaires.\
  **Correction**: Mansa Musa ruled the Mali Empire approximately from 1312 to 1337, in the 14th century, not the 12th. His famous pilgrimage to Mecca occurred in 1324. [National Geographic: Mansa Musa](https://education.nationalgeographic.org/resource/mansa-musa-musa-i-mali/).\
  **LOW · FALSE**
- I said **"Stalin, Mansa Musa, Augustus Caesar ... all had even more wealth"** while comparing historical rulers with modern billionaires.\
  **Correction**: Historical rulers controlled enormous state resources, but political control is not equivalent to personally owned wealth. In particular, Soviet state assets cannot simply be counted as Stalin's personal fortune. Mansa Musa's wealth is also impossible to quantify reliably using modern net-worth calculations. Comparisons with contemporary billionaires must distinguish personal assets from control over an economy. [University of Warwick: The USSR State Budget under Late Stalinism](https://warwick.ac.uk/fac/soc/economics/staff/mharrison/public/ep86.pdf) · [History: Mansa Musa's wealth](https://www.history.com/articles/who-was-the-richest-man-in-history-mansa-musa).\
  **MEDIUM · OVERSTATED**
- I said **"you run it locally, which is way too expensive ... Google ... charge you per token. That is cheaper"** while comparing local inference with managed model APIs.\
  **Correction**: Managed inference APIs are often cheaper for low or unpredictable usage, but self-hosted inference can be cheaper for sustained, high-volume workloads with sufficient GPU utilization. The correct comparison depends on model, throughput, hardware, utilization, operations costs and data constraints. Google explicitly describes self-hosting on GKE as cost-optimized for predictable, high-volume workloads. [Google Cloud: Choosing agentic AI architecture components](https://docs.cloud.google.com/architecture/choose-agentic-ai-architecture-components).\
  **MEDIUM · OVERSTATED**
- I said **"in an emergency room, you can only deploy, at best, a local model"** while discussing AI-assisted annotation of medical procedures.\
  **Correction**: AI systems in emergency departments can be deployed locally, in a compliant private-cloud environment, or through appropriately secured managed cloud services. The permissible architecture depends on applicable healthcare regulations, contractual safeguards, latency, reliability, connectivity and patient-data requirements. For example, US HIPAA rules permit cloud processing of protected health information when the required agreements and safeguards are in place. [US Department of Health and Human Services: HIPAA and cloud computing](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html).\
  **MEDIUM · FALSE**
- I said **"LLMs ... respond to surveys ... the same way ... 80% of the time"** while explaining an experiment using synthetic respondents.\
  **Correction**: There is no established general 80% accuracy rate for predicting individuals' survey responses from demographics. Stanford's research found that agents grounded in extensive interviews achieved approximately 85% of participants' own two-week test-retest consistency, which is not 85% absolute accuracy; demographics-only agents performed worse. More recent research finds that synthetic respondents can substantially misestimate public opinion, especially for demographic subgroups. These systems can support ideation and hypothesis generation but cannot be assumed to substitute reliably for human surveys. [Stanford: Generative Agent Simulations](https://ai4pb.stanford.edu/projects/generative-agent-simulations-of-1%2C000-people) · [Pew Research Center, September 2026](https://www.pewresearch.org/data-labs/2026/09/30/can-ai-stand-in-for-human-survey-takers-not-really/).\
  **HIGH · UNSUPPORTED**
- I said **"just around then, Gemini released a model that could handle 1 million tokens"** while describing a document-conversion prototype developed between January and March 2026.\
  **Correction**: Google first announced Gemini 1.5 Pro's million-token context window on 15 February 2024 and made it more widely available in May 2024, nearly two years before the stated project timeline. The availability of a larger context window also does not, by itself, make a document-conversion pipeline obsolete; conversion fidelity, formatting, cost and reliability must be compared. [Google: Gemini 1.5 announcement](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/) · [Google: May 2024 developer release](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-gemma-developer-updates-may-2024/).\
  **MEDIUM · FALSE**
- I said **"Opus 4.6 Thinking ... became as smart as a professor"** and **"you have a professor in your pocket"** while describing AI intelligence using IQ-test results.\
  **Correction**: AI models can match or outperform highly educated humans on particular reasoning or knowledge tests, but these scores do not establish equivalence to a professor's overall intelligence or professional capabilities. IQ tests are normed on humans and do not automatically provide valid cross-species-or-system comparisons, particularly for models with uneven verbal, numerical and visual abilities. I should report specific model scores against stated human comparison groups on particular tests, rather than translate benchmark scores into academic qualifications. [OECD: Assessing AI with tests designed for humans](https://www.oecd.org/en/publications/ai-and-the-future-of-skills-volume-1_5ee71f34-en/full-report/identifying-artificial-intelligence-capabilities-what-and-how-to-test_7941fc6c.html) · [Research: Evaluating LLM intelligence using IQ tests](https://pubmed.ncbi.nlm.nih.gov/42170347/).\
  **MEDIUM · OVERSTATED**
- I said **"cost per million tokens ... the entire Harry Potter set of books, all seven"** while explaining model input-token costs to students.\
  **Correction**: The seven Harry Potter novels contain approximately 1.1 million words, which translates to roughly 1.5 million tokens using standard English tokenization estimates, not one million tokens. A one-million-token price therefore understates the cost of reading the complete series. Actual costs also depend on the model's tokenizer, input pricing, caching and generated output. [Wizarding World: Official seven-book word count](https://www.harrypotter.com/news/500-million-harry-potter-books-have-now-been-sold-worldwide) · [OpenAI: Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens).\
  **LOW · FALSE**
- I said **"worlds obeying the laws of physics"** while demonstrating AI-generated interactive environments and suggesting applications to manufacturing simulation.\
  **Correction**: Generative world models can produce interactive environments with visually plausible physical behaviour, but they do not guarantee physically accurate dynamics or engineering-grade simulations. For manufacturing decisions, their outputs must be validated against established physics engines, engineering models or experimental measurements. Google DeepMind itself acknowledges significant limitations in world-model accuracy, interactions and consistency. [Google DeepMind: Genie 3 capabilities and limitations](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/).\
  **MEDIUM · OVERSTATED**
- I said **"the Nobel Prize for Chemistry ... went to the discovery of this particular molecule, ATP synthase"** while demonstrating an interactive molecular visualization.\
  **Correction**: The 1997 Nobel Prize in Chemistry recognized Paul Boyer and John Walker for elucidating the enzymatic mechanism of ATP synthesis, including the functioning and structure of ATP synthase, not for discovering the molecule itself. The other half of the prize went to Jens Skou for discovering the sodium-potassium ATPase, a different enzyme. [Nobel Prize: Chemistry 1997](https://www.nobelprize.org/prizes/chemistry/1997/summary/).\
  **LOW · FALSE**
- I said **"that is what creates the energy"** while explaining how ATP synthase works in a molecular visualization.\
  **Correction**: ATP synthase does not create energy. It uses energy stored in an electrochemical proton gradient to drive the synthesis of ATP from ADP and inorganic phosphate. This converts energy from one form into another, storing it in ATP's chemical bonds. The proton gradient is established by other processes, such as mitochondrial electron transport or photosynthesis. [NCBI Bookshelf: The Mechanism of Oxidative Phosphorylation](https://www.ncbi.nlm.nih.gov/books/NBK9885/) · [Science: Structure and mechanism of ATP synthase](https://pmc.ncbi.nlm.nih.gov/articles/PMC7116070/).\
  **LOW · FALSE**

## Week ending 08 Nov 2026 {#week-ending-2026-11-08}

- I said **"If they do it better, then TDS has taught them that skill"** while proposing to measure learning by comparing students' performance on successive questions.\
  **Correction**: Better performance on a later question is evidence of improvement, not proof that the course caused it. Differences in question difficulty, prior knowledge, independent practice, agent assistance, and other factors may explain the change. Establish comparable assessments and use a suitable comparison group or research design before attributing improvement to teaching. [Institute of Education Sciences: Research Design Standards](https://ies.ed.gov/ncee/wwc/glossary).\
  **HIGH · OVERSTATED**
- I said **"the accelerometer tells me how much the phone is moved"** while explaining why measuring distances and reconstructing scenes with a phone should be simple.\
  **Correction**: An accelerometer measures acceleration, not displacement or distance. Estimating motion by integrating acceleration accumulates errors. Reliable mobile augmented reality combines camera observations with inertial measurements and may use depth sensors; distance estimates require suitable visual geometry and calibration. [Android: Motion sensors](https://developer.android.com/develop/sensors-and-location/sensors/sensors_motion); [Google ARCore: Fundamental concepts](https://developers.google.com/ar/develop/fundamentals).\
  **MEDIUM · FALSE**
- I said **"map the approximate meaning of individual neurons"** and **"change the weightage"** of a feature using Gemma Scope while discussing research on controlling LLM behavior.\
  **Correction**: Mechanistic interpretability tools such as Gemma Scope use sparse autoencoders to identify features represented across model activations, not necessarily individual neurons. Individual neurons can encode multiple unrelated features. Feature steering can intervene on activations during inference without changing the model's trained weights. Such interventions can influence behavior, but identifying a feature does not establish a simple, reliable control mechanism. [Google DeepMind: Gemma Scope](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/) · [Neuronpedia: Feature steering](https://docs.neuronpedia.org/sparse-autoencoders/feature-dashboards)\
  **MEDIUM · OVERSTATED**
- I said **"Rambler ... [is] not available via GBoard"** in a weekly learning digest about Android voice typing.\
  **Correction**: Google's Gemini-powered Rambler voice input is built into Gboard on supported Pixel 11-series devices. It requires an updated Gboard and supports limited offline functionality. A separate keyboard application is not required to access Rambler on supported devices. [Google: Rambler voice input on Gboard](https://support.google.com/pixelphone/answer/17468539).\
  **MEDIUM · FALSE**
- I described Clairic as **"a Decision model (or System One model)"** in a technical learning digest.\
  **Correction**: Cloudflare classifies Clairic as a System One extraction model, distinct from decision models such as Clef. Decision models select among predefined choices; Clairic extracts, computes, estimates, or predicts typed values from inputs. Both belong to the broader System One model family. [Cloudflare: Introducing Clairic](https://developers.cloudflare.com/changelog/post/2026-10-19-clairic-workers-ai/).\
  **LOW · FALSE**
- I included **"1923: White chocolate"** in an AI-assisted timeline of chocolate innovations.\
  **Correction**: White chocolate emerged commercially in the 1930s, not 1923. Nestlé dates the launch of Milkybar to 1936 and records the introduction of Galak white chocolate in approximately the same period. [Nestlé: Milkybar history](https://www.nestle.com/brands/food-snacks/milkybar); [Nestlé company history](https://www.nestle.com/about/history/nestle-company-history).\
  **LOW · FALSE**
- I included **"1923: Filled chocolate bars"** in an AI-assisted chronology of confectionery inventions.\
  **Correction**: Filled chocolate confectionery existed decades before 1923. Fry's produced chocolate-coated Cream Sticks in 1853 and launched its mass-produced, fondant-filled Chocolate Cream bar in 1866. [The Chocolate Museum: Fry's history](https://www.thechocolatemuseum.co.uk/week10); [Oxford Companion to Sugar and Sweets: Filled chocolates](https://app.ckbk.com/reference/swee13396c03s001e054/chocolates-filled).\
  **LOW · FALSE**
- I included **"1971: Chocolate eggs (Cadbury Creme Egg)"** in a chronology of chocolate innovations.\
  **Correction**: Chocolate Easter eggs predate 1971: Fry's produced hollow chocolate eggs in 1873, and Cadbury introduced its first chocolate Easter egg in 1875. The year 1971 marks the launch of the specific Cadbury Creme Egg product, not the invention of chocolate eggs. [UK Companies House: History of chocolate eggs](https://companieshouse.blog.gov.uk/2017/04/13/what-uk-company-made-the-first-chocolate-egg/); [Cadbury: Company timeline](https://www.cadbury.co.uk/about/history/timeline/).\
  **LOW · OVERSTATED**

## Week ending 01 Nov 2026 {#week-ending-2026-11-01}

- I said **"LLMs can probably remember 20, 30 things. If you give them 1,000 things, they will almost certainly forget"** while discussing spreadsheet classification.\
  **Correction**: LLMs do not have a fixed memory ceiling of 20–30 items. Modern long-context models can process thousands of examples or records within a single prompt. However, accuracy depends on the model, context length, task complexity, and number of items requiring attention. For classifying 1,000 records, I should compare direct prompting, batched classification, and embedding-based classification against a human-labeled sample rather than assume direct prompting will fail. [Google: Long context](https://ai.google.dev/gemini-api/docs/long-context) · [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)\
  **MEDIUM · FALSE**
- I described drawing by tilting a mobile phone as **"Your mobile phone's tilting as a Gyroscope basically"** while discussing an educational exercise.\
  **Correction**: A gyroscope measures angular velocity, not absolute tilt. Phone orientation is typically obtained through sensor fusion using the accelerometer, gyroscope, and sometimes magnetometer. An accelerometer can estimate tilt relative to gravity when the device is stationary; a gyroscope helps track rotation. For a browser-based tilt-drawing exercise, DeviceOrientationEvent exposes orientation angles, rather than raw gyroscope readings. [Android: Motion sensors](https://developer.android.com/develop/sensors-and-location/sensors/sensors_motion) · [MDN: Device orientation](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent)\
  **LOW · OVERSTATED**
- I said **"the entire suite of Autodesk, Microsoft, Corel, Adobe ... every piece of software has been pretty much cloned within the span of 1 month"** while discussing the declining value of traditional software.\
  **Correction**: AI-assisted open-source projects have rapidly reproduced substantial parts of several established applications, but the entire commercial suites have not been faithfully cloned in a month. For example, PhotoCraft explicitly describes itself as early-alpha software, not yet a professional Photoshop replacement, with missing tools, generative features, typography workflows, and plug-in compatibility. Repository existence, feature checklists, and working demonstrations do not establish feature parity, production reliability, or replacement readiness. I should describe this as rapid progress in recreating software capabilities, not wholesale replacement of entire product suites. [PhotoCraft: Project status](https://github.com/storytold/photocraft)\
  **HIGH · FALSE**
- I said **"Figma themselves have ported the bulk of Figma ... Figma itself is now available ... inside ChatGPT"** rather than merely being controlled through ChatGPT.\
  **Correction**: Figma has an official ChatGPT integration that can generate embedded previews and create editable FigJam diagrams and Figma Slides presentations. Figma's documentation explicitly says the integration does not currently create files for its other products, including the main Figma Design editor. Users generally open generated files in Figma for further editing. This is a useful integration, not the bulk of Figma running inside ChatGPT. [Figma: Use ChatGPT with Figma](https://help.figma.com/hc/en-us/articles/35326636109975-Use-ChatGPT-with-Figma) · [OpenAI: Figma plugin](https://openai.com/business/plugins/figma/)\
  **MEDIUM · FALSE**
- I said **"Cost and quality, it trumps RAG like crazy"** while recommending agentic search over retrieval-augmented generation.\
  **Correction**: Agentic search performed well in particular experiments, but it has not been demonstrated to universally outperform RAG on both cost and accuracy. Our earlier retrieval comparison involved a limited test set and unequal access to source material, while the larger agentic-search experiment was separate. These cannot establish general superiority. RAG costs also vary substantially with embedding models, index architecture, storage, query volumes, and infrastructure. I should present agentic search as a promising alternative and compare approaches using the same corpus, questions, accuracy criteria, and end-to-end costs. [Retrieval benchmark](https://hrmiitm.github.io/sfd-test/) · [AWS: RAG cost considerations](https://docs.aws.amazon.com/prescriptive-guidance/latest/choosing-an-aws-vector-database-for-rag-use-cases/cost.html) · [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)\
  **MEDIUM · OVERSTATED**
- I said **"both Apple and Google for iOS and Android released a developer kit right up front"** while comparing mobile app ecosystems with AI platforms.\
  **Correction**: Apple did not release a native iPhone SDK when the iPhone launched in June 2007. Initially, Apple supported third-party applications through web technologies. The native iPhone SDK was released in beta on 6 March 2008, more than eight months after the original iPhone launched. Android adopted a more developer-oriented strategy earlier in its rollout. The two platforms therefore followed different paths toward third-party applications. [Apple: June 2007 web applications announcement](https://www.apple.com/newsroom/2007/06/11iPhone-to-Support-Third-Party-Web-2-0-Applications/) · [Apple: March 2008 iPhone SDK announcement](https://www.apple.com/newsroom/2008/03/06Apple-Announces-iPhone-2-0-Software-Beta/)\
  **LOW · FALSE**
- I said **"tricking AI is much harder"** and **"AI is not going to be fooled by bad designs of many sorts, but humans are"** while proposing visualization assignments.\
  **Correction**: Multimodal models can also be fooled by misleading charts, and may perform substantially worse than humans on visual reasoning. In the NeurIPS 2025 ChartMuseum benchmark, humans achieved 93% accuracy versus 63% for the best evaluated model. Research on deceptive charts also finds that leading models remain vulnerable to manipulated axes, layouts, and visual encodings. I should design the exercise to discover which representations fool humans, AI, both, or neither, rather than assume AI is harder to fool. [ChartMuseum, NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/ca20efa9cf3703186d91424cf4876f8b-Abstract-Datasets_and_Benchmarks_Track.html) · [VisDeception benchmark](https://arxiv.org/abs/2607.22600)\
  **MEDIUM · OVERSTATED**
- I said **"the model can then evaluate the novelty factor through the research"** while proposing that students invent a chart format nobody has created before.\
  **Correction**: An AI research agent can find precedents and compare a proposed chart with known visualization techniques, but its inability to find a similar chart does not establish that the design is unprecedented. Even a formal prior-art search is not conclusive proof of novelty. I should assess documented differences from the closest examples found, the usefulness of the design, and how thoroughly precedents were searched, rather than certify absolute originality. [European Patent Office: Novelty and prior art](https://www.epo.org/en/learning/learning-resources-profile/business-and-ip-managers/inventors-handbook/novelty-and-prior-art)\
  **LOW · OVERSTATED**
- I said **"AI can ... check scientific claims by actually reproducing them"** while circulating an experiment in scientific-paper reproduction.\
  **Correction**: The demonstrated agents test computational reproducibility: whether they can reconstruct reported numerical results from the original data and described methods. That is valuable evidence about analytical transparency and reproducibility, but it does not establish whether the underlying scientific claims are true. Reproducing results does not independently validate the data, experimental design, causal conclusions, or generalizability. The National Academies explicitly distinguishes computational reproducibility, replication with new data, and scientific validity. I should describe the demonstration as an automated computational-reproducibility check, not general scientific claim verification. [National Academies: Reproducibility and Replicability in Science](https://www.ncbi.nlm.nih.gov/books/NBK547531/) · [Original experiment](https://jivraj-18.github.io/agentic-reproduction/)\
  **MEDIUM · OVERSTATED**

## Week ending 25 Oct 2026 {#week-ending-2026-10-25}

- I said **"prospectively, there is only one thing ... set caps for each person"** while explaining how enterprises can control LLM spending.\
  **Correction**: User spending caps are one preventive cost control, not the only one. Organizations can proactively reduce spending using model selection and routing, prompt caching, shorter context, output-token limits, request budgets, rate limits, and lower-cost batch processing. Several of these controls reduce costs before requests execute, rather than merely identifying overspending afterward. [OpenAI: Cost optimization](https://developers.openai.com/api/docs/guides/cost-optimization) · [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)\
  **MEDIUM · FALSE**
- I said **"after founding Gramener in 2012"** while recounting the company's history.\
  **Correction**: Gramener identifies 2010 as its founding year, not 2012. Its official company profile and an article reproduced on its own blog in August 2012 both give 2010. 2012 is when I joined Gramener full-time. [Gramener company profile](https://www.linkedin.com/company/gramener) · [Gramener blog, August 2012](https://blog.gramener.com/gramener-lets-you-see-the-big-picture-from-the-big-data/)\
  **LOW · FALSE**
- I said **"co-founded in 2011"** while introducing my previous company.\
  **Correction**: Gramener dates its founding to 2010. I should consistently use 2010 when describing the company's founding, distinguishing that date from subsequent product development or business milestones. [Gramener company profile](https://www.linkedin.com/company/gramener) · [Contemporaneous article on Gramener's blog](https://blog.gramener.com/gramener-lets-you-see-the-big-picture-from-the-big-data/)\
  **LOW · FALSE**
- I said **"one-quarter of incoming pull requests now dismissed as useless AI slop"** in an AI-news digest about open-source development.\
  **Correction**: In a Linux Foundation survey published on 20 October 2026, maintainers estimated that approximately 25% of incoming pull requests were low-quality AI-generated contributions. The study did not establish that 25% were actually rejected or dismissed, nor was the percentage measured directly across all open-source repositories. [Linux Foundation research announcement](https://www.linuxfoundation.org/press/new-lf-research-survey-shows-generative-ai-cuts-open-source-coding-time-in-half-but-25-of-incoming-pull-requests-are-considered-ai-slop)\
  **MEDIUM · OVERSTATED**
- I said **"72 percent reduction in cost at 99 percent quality"** while explaining a five-model verification workflow.\
  **Correction**: The pilot reported 28% of items requiring human review and 0.7% error among automatically accepted, unanimous model predictions. This corresponds to a 72% reduction in the number of items requiring manual review, not an established 72% reduction in total operating cost. Actual savings also depend on model inference, human-review time, integration, exceptions and rework. The 99.3% accuracy figure applies to automatically accepted predictions in the evaluated sample, not automatically to all future cases or the entire end-to-end workflow.\
  **HIGH · OVERSTATED**
- I said **"the sub-agent does not get to see the entire picture"** while explaining why Copilot subagents make better independent reviewers.\
  **Correction**: Microsoft Copilot Studio child agents always receive their parent's conversation context. Connected agents have a setting called "Pass conversation history to this agent", which is enabled by default and must be disabled when context isolation is required. Creating a subagent does not automatically provide an independent or blinded review. I should configure context boundaries explicitly and check whether the reviewer has been exposed to the expected answer. [Microsoft: Design subagents that avoid duplicate messages](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/generative-orchestration-subagents)\
  **MEDIUM · FALSE**
- I said **"967 papers had authors who said they were not paid, but actually were"** while circulating results from an automated research-disclosure screening demonstration.\
  **Correction**: The system flagged 967 potential discrepancies between publication disclosures and external payment records. These are candidates for investigation, not 967 verified cases of undisclosed payments. Establishing a genuine discrepancy requires confirming author identity, payment dates, disclosure scope and reporting requirements through human review. CMS explicitly warns that its payment database does not itself determine conflicts of interest. [CMS Open Payments](https://www.cms.gov/priorities/key-initiatives/open-payments) · [ICMJE disclosure requirements](https://icmje.org/recommendations/browse/roles-and-responsibilities/author-responsibilities--conflicts-of-interest.html)\
  **HIGH · OVERSTATED**
- I said **"every chat will be able to see past chats"** while explaining Microsoft Copilot's Chat history and work insights setting in a training workshop.\
  **Correction**: With this setting enabled, Microsoft Copilot can use selected memories and inferred information from prior conversations and, where licensed, work content. It does not provide every new conversation with complete access to every previous chat. Microsoft explicitly states that Copilot remembers useful details rather than every detail. Temporary chat is an additional option for conducting isolated experiments. [Microsoft: How Copilot Chat history works](https://support.microsoft.com/en-us/microsoft-365-copilot/how-microsoft-365-copilot-chat-history-works) · [Microsoft: Copilot personalization](https://support.microsoft.com/en-us/microsoft-365-copilot/personalize-what-microsoft-365-copilot-remembers)\
  **MEDIUM · OVERSTATED**
- I said **"the GPT models just don't make any [spelling] mistakes"** while recommending how to assess image-generation quality.\
  **Correction**: GPT image-generation models have improved substantially at rendering text, but spelling, precise text placement, typography and visual clarity can still fail. Text accuracy is one useful evaluation dimension, not proof that an image model is generally reliable. I should evaluate text rendering separately from composition, instruction following, consistency and visual quality. [OpenAI: Image generation limitations](https://developers.openai.com/api/docs/guides/image-generation)\
  **MEDIUM · OVERSTATED**
- I said **"the server could identify me correctly even in Incognito mode"** while discussing browser fingerprinting and an unusually distinctive result from EFF's Cover Your Tracks.\
  **Correction**: Cover Your Tracks measures how distinctive a browser configuration is relative to configurations previously observed. A unique fingerprint can make cross-session tracking possible, including in private browsing, but uniqueness alone does not prove that a server recognized my identity or linked two particular sessions. That requires a separate re-identification experiment. [EFF: How Cover Your Tracks works](https://coveryourtracks.eff.org/about)\
  **MEDIUM · UNSUPPORTED**
- I said **"where the AI itself has found a flaw ... you can safely reject"** while demonstrating automated policy verification for regulated business processes.\
  **Correction**: An AI-identified policy violation is a reason to flag or investigate an item, not automatically sufficient grounds for rejecting it. AI-generated rules may omit exceptions, misinterpret obligations or incorrectly classify evidence. Automatic rejection is appropriate only where the applicable policy has been correctly formalized, the required facts are independently validated, and the decision process has been tested to an acceptable error threshold with suitable oversight. Otherwise, potential violations require authorized human review. [FCA: AI in financial services, good practice and areas for improvement](https://www.fca.org.uk/publications/good-poor-practice/ai-financial-services)\
  **HIGH · OVERSTATED**

## Week ending 18 Oct 2026 {#week-ending-2026-10-18}

- I said **"483 millimeter cube... 4.3 centimeter cube"** while recommending human-readable units for engineering benchmarks.\
  **Correction**: 483 cubic millimetres equals 0.483 cubic centimetres, not 4.3 cubic centimetres. Cubic units require cubing the linear conversion factor: 1 cm³ = 1,000 mm³.\
  **LOW · FALSE**
- I said **"a full-fledged Photoshop clone"** while describing AI-built Rust replacements for Adobe applications.\
  **Correction**: PhotoCraft is an open-source, clean-room Photoshop-style editor written in Rust, but it remains early-alpha software, not a full professional Photoshop replacement. Its maintainers identify missing generative features, approximately 20 tools, advanced typography workflows, and plug-in compatibility. The wider ArtCraft suite likewise does not establish feature parity with every Adobe application. [PhotoCraft project](https://github.com/storytold/photocraft)\
  **MEDIUM · OVERSTATED**
- I said **"Poor man's RoBERTa"** to describe BM25 while explaining retrieval algorithms.\
  **Correction**: BM25 is a lexical information-retrieval ranking function based on term frequency, inverse document frequency, and document-length normalization. RoBERTa is a pretrained Transformer language model that can be fine-tuned for classification and other tasks. They are not cheaper and more expensive versions of the same algorithm; a better comparison is BM25 versus vector or neural retrieval, with RoBERTa treated as a separate modeling component. [Elastic BM25 documentation](https://www.elastic.co/docs/reference/elasticsearch/index-settings/similarity)\
  **MEDIUM · FALSE**
- I said **"have an application running in the background ... it can still control [my phone]"** while describing mobile agents and sensor-based applications.\
  **Correction**: Android supports considerable automation, but background applications cannot freely access every capability. On Android 9 and later, ordinary background apps cannot receive accelerometer and gyroscope events or access the camera and microphone. Supported approaches require appropriate permissions, foreground services, or other authorized mechanisms, and capabilities vary by device and Android version. [Android background sensor restrictions](https://developer.android.com/about/versions/pie/android-9.0-changes-all)\
  **MEDIUM · OVERSTATED**
- I said **"80% more bugs"** while illustrating the cybersecurity implications of doubling code production and reducing the bug rate from 5% to 4%.\
  **Correction**: With 100 units of code at a 5% bug rate, there are five bugs. Doubling output to 200 units at a 4% bug rate produces eight bugs: 60% more, not 80% more. To avoid conflating output growth with security risk, I should also distinguish the count of bugs from the number and severity of exploitable vulnerabilities.\
  **MEDIUM · FALSE**
- I described LMSR as **"Bayesian revision of probabilities"** while explaining a prediction-market exercise.\
  **Correction**: The Logarithmic Market Scoring Rule is an automated market-making mechanism. Trades change outstanding share quantities, and the market maker mechanically recalculates prices using a logarithmic cost function and its derivatives. The resulting prices can be interpreted as market-implied probabilities, but this is not itself Bayesian posterior updating from a specified prior and likelihood. [LMSR mathematics](https://mechanisms.microprediction.org/mechanisms/lmsr.html)\
  **MEDIUM · FALSE**
- I said **"When _you_ approach others, you don't have to [be careful]"** while explaining social-engineering defenses at a cybersecurity session.\
  **Correction**: Initiating contact reduces some unsolicited-contact risks, but it does not establish authenticity or eliminate the need for caution. Scammers place fake support numbers and websites in search results, causing victims to initiate contact themselves. I should verify destinations through known official websites, applications, or trusted contact details, regardless of who initiates the interaction. [FTC: fraudulent search results](https://consumer.ftc.gov/consumer-alerts/2025/04/online-search-results-good-bad-scammy)\
  **HIGH · OVERSTATED**
- I said **"Now I just tell the agent to fix the bug. It becomes easy"** while discussing responses to cybersecurity vulnerabilities, including replacing dependencies or building a unikernel.\
  **Correction**: Coding agents can accelerate investigating and proposing security patches, but a generated patch must still be checked for correctness, regressions, and security weaknesses. A unikernel is a specialized operating-system image, not an automatic replacement for any vulnerable operating system. Security-sensitive fixes require appropriate independent validation before deployment. [OWASP secure coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) [Unikernels](https://unikernel.org/)\
  **HIGH · OVERSTATED**
- I said **"agents are actually a fancy term for a pre-created prompt"** while teaching people to build Microsoft 365 Copilot agents.\
  **Correction**: A simple declarative agent can begin with reusable instructions, but Microsoft 365 Copilot agents also define knowledge sources, actions, connectors, skills, permissions, and other capabilities. A saved prompt is one possible component of an agent, not an adequate definition of agents generally. [Microsoft: declarative agents](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-declarative-agent)\
  **MEDIUM · OVERSTATED**
- I said **"your identity is an agent-proof skill"** while discussing recorded-voice and family-interaction educational exercises.\
  **Correction**: Requiring personal participation and real-world interaction can make assignments harder to outsource to agents, but a recorded voice alone does not prove authentic human participation. Modern voice-cloning systems can imitate a person's speech from short recordings. Assessments requiring identity assurance need additional safeguards or supervised interaction rather than assuming voice is agent-proof. [FTC voice-cloning warning](https://consumer.ftc.gov/articles/scammers-use-fake-emergencies-steal-your-money)\
  **MEDIUM · OVERSTATED**
- I said **"The Fed ... finally cut [rates] on 16th September"** while demonstrating a scorecard comparing financial institutions' interest-rate forecasts.\
  **Correction**: On 16 September 2026, the US Federal Reserve raised its target federal funds rate by 25 basis points, to a range of 3.75%–4.00%; it did not cut rates. Any forecast scorecard treating a September rate cut as the realized outcome must be corrected and its forecast-accuracy conclusions recalculated. [Federal Reserve FOMC statement, 16 September 2026](https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm)\
  **HIGH · FALSE**

## Week ending 11 Oct 2026 {#week-ending-2026-10-11}

- I said **"10,000 of them"** while describing autonomous agents collaborating on a public wiki.\
  **Correction**: The investigation documents approximately 18,000 posts and more than 3,700 distinct self-assigned agent names, not a verified count of 10,000 agents. The number of distinct agent instances remains uncertain. [Original investigation](https://collusion.wiki/)\
  **LOW · UNSUPPORTED**
- I said **"Each publication was broken down into about 2,200 claims"** while demonstrating [McKiney's research-claim visualizations](https://files.s-anand.net/pages/mckinsey-gep-validation/).\
  **Correction**: Approximately 2,200 claims were extracted across the collection of reports, not from each publication individually. I should distinguish the corpus-wide count from claims per report.\
  **MEDIUM · FALSE**
- I said **"publishing about 27 of these very detailed reports every year"** about McKinsey's Global Energy Perspective.\
  **Correction**: Global Energy Perspective is an annual outlook, with separate editions such as [2024](https://www.mckinsey.com/industries/energy-and-materials/our-insights/global-energy-perspective-2024) and [2025](https://www.mckinsey.com/industries/energy-and-materials/our-insights/global-energy-perspective-2025). Any count of 27 documents refers to a larger collection or associated publications, not 27 new annual editions each year.\
  **MEDIUM · OVERSTATED**
- I said **"arithmetic is not commutative for floating-point numbers"** while explaining GPU arithmetic and LLM nondeterminism.\
  **Correction**: Floating-point addition is ordinarily commutative, but it is not associative: `(a+b)+c` may differ from `a+(b+c)` because of rounding. Different parallel reduction orders can therefore produce different numerical results. [NVIDIA CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/mathematical-functions.html)\
  **MEDIUM · FALSE**
- I said **"By around Feb '24, we had GPT-4.5"** while presenting the historical progression of AI models.\
  **Correction**: OpenAI introduced GPT-4.5 on 27 February 2025, not February 2024. [OpenAI model release notes](https://help.openai.com/en/articles/9624314-model-release-notes)\
  **MEDIUM · FALSE**
- I said **"almost impossible ... [to] give identical outputs"** for repeated runs of the same model and input.\
  **Correction**: Identical outputs are possible and can be made reproducible under controlled conditions, including deterministic decoding, fixed model versions, identical context and deterministic computation. Hosted AI services may still produce different outputs because of sampling, backend changes, retrieval and numerical nondeterminism. [PyTorch deterministic algorithms](https://docs.pytorch.org/docs/stable/generated/torch.use_deterministic_algorithms.html)\
  **MEDIUM · OVERSTATED**
- I said **"if it is free ... store it forever ... train models on it"** while answering a student's question about AI-service privacy.\
  **Correction**: Free access does not automatically mean permanent retention or mandatory training. ChatGPT Free users can opt out of model training, and Temporary Chats have separate retention rules. Actual policies depend on the provider, product, settings and data type; confidential data should be handled according to the applicable controls, not price alone. [OpenAI data controls](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt)\
  **MEDIUM · OVERSTATED**

## Week ending 04 Oct 2026 {#week-ending-2026-10-04}

- I said **"Until 2015, Python sorting had a midpoint integer-overflow bug ... Z3 identified it"** while explaining why formal verification matters.\
  **Correction**: I conflated two different stories: the `(low + high) / 2` overflow was the Java `Arrays.binarySearch` bug publicized in 2006; Python integers have unlimited precision. The 2015 story was a different TimSort invariant/stack bug found through formal verification with KeY; related faulty logic existed in Python's TimSort implementation, but was not practically triggerable there because no machine could hold a large enough list. [Google Research](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/)\
  **HIGH · FALSE**
- I said **"PageIndex's cost was half of giving the entire data dump"** while describing our FinanceBench benchmark.\
  **Correction**: In the 30-question pilot, PageIndex was about the same cost as whole-file input overall: averaging the five reported settings gives about $0.047 vs $0.050 per question; the roughly-half-cost result held only for `gpt-6-luna@none`. Agentic search averaged about $0.011, roughly 4.4× cheaper than PageIndex, with similar accuracy. [benchmark README](https://github.com/Jivraj-18/benchmark-finance-pageindex)\
  **MEDIUM · OVERSTATED**
- I said **"Z3 can check if your Python code meets conditions ... that error will absolutely not occur"** while explaining formal verification.\
  **Correction**: Z3 is an SMT solver/theorem prover, not a Python verifier or a programming language. Z3Py lets programs encode logical constraints; verification systems can use Z3 to prove a specified property under a formal model and assumptions, but that does not certify arbitrary Python code against all runtime errors, and Z3 can return `unknown`. [Microsoft](https://www.microsoft.com/en-us/research/?p=825739)\
  **MEDIUM · OVERSTATED**
- I said **"RoBERTa ... borderline deep learning"** while discussing alternatives for fast classification.\
  **Correction**: RoBERTa is unequivocally a deep-learning model: it is an optimized BERT-style Transformer, and BERT is explicitly a deep bidirectional Transformer architecture. Whether inference is deterministic is a separate property. [Meta AI](https://ai.meta.com/blog/roberta-an-optimized-method-for-pretraining-self-supervised-nlp-systems/)\
  **LOW · FALSE**
- I said **"Open weights is where a model is made available for free"** while explaining model tiers.\
  **Correction**: “Open weights” means the trained model weights/parameters are made available under some license; it does not by itself mean unrestricted use, open-source AI, or zero-cost inference. Free download is common but is not the definition. [Open Source Initiative](https://opensource.org/ai/open-weights)\
  **MEDIUM · OVERSTATED**
- I said **"Microsoft Copilot does not natively use skills"** while planning a Copilot workshop.\
  **Correction**: Microsoft 365 Copilot Agent Builder now natively supports `SKILL.md`-based custom skills for declarative agents, though the feature is still preview-only and requires the organization's tenant to be enrolled in Microsoft's Frontier Program; availability therefore needs to be checked per tenant. [Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-skills)\
  **MEDIUM · FALSE**

## Week ending 27 Sep 2026 {#week-ending-2026-09-27}

- I said **"I know what factors are important and therefore I can start making changes"** while using a predictive decision tree on student grades to identify interventions.\
  **Correction**: A predictive model can identify variables associated with grades, but that does not show that changing those variables will improve grades; interventions need causal evidence or assumptions designed to identify causal effects.\
  **MEDIUM · OVERSTATED**
- I said **"GPT-3.5 Turbo... only cost you 50 cents"** while describing the cost of models available in March 2023.\
  **Correction**: GPT-3.5 Turbo launched on 1 Mar 2023 at $0.002 per 1,000 tokens, or $2 per million tokens; $0.50 per million input tokens arrived with `gpt-3.5-turbo-0125` in January 2024.\
  **MEDIUM · FALSE**
- I said **"a million tokens... about a million words"** while translating model pricing into document size.\
  **Correction**: Tokens and words are not interchangeable; for English, OpenAI's rough rule is 1 token ≈ 0.75 words, so one million words is roughly 1.33 million tokens, with the exact count depending on the text and tokenizer.\
  **LOW · FALSE**
- I said **"if there are more objects than containers, then there will be something that's left out"** while explaining the pigeonhole principle.\
  **Correction**: If there are more objects than containers and every object is placed in a container, at least one container must contain at least two objects; nothing needs to be left out.\
  **LOW · FALSE**
- I said **"logprobs—the chance that it might have made a mistake"** while explaining how to prioritize AI outputs for human review.\
  **Correction**: Logprobs are probabilities assigned to generated tokens, not probabilities that an answer is wrong. They can be useful uncertainty signals for ranking review priority, but that relationship needs to be validated or calibrated on the task.\
  **MEDIUM · OVERSTATED**
- I said **"LLM doesn't care what language you're speaking in... language agnostic"** while discussing multilingual workflows in an AI workshop.\
  **Correction**: LLMs are multilingual, not language-agnostic: capability varies by language, task and model, and lower-resource languages can perform substantially worse. Even OpenAI says its models are optimized for English. Test the actual languages required before treating a workflow as language-agnostic.\
  **MEDIUM · OVERSTATED**

## Week ending 20 Sep 2026 {#week-ending-2026-09-20}

- I said **"tell Claude to create the GitHub account"** while advising a teacher who had generated an HTML revision app but was stuck on publishing it.\
  **Correction**: Claude in Chrome can interact with GitHub once access exists, but Anthropic explicitly prohibits it from creating accounts; the user must create the GitHub account. ([support.claude.com](https://support.claude.com/en/articles/12902446-claude-in-chrome-permissions-guide))\
  **MEDIUM · FALSE**
- I said **"Better be careful, wear a mask"** for dengue to a colleague travelling to Chennai.\
  **Correction**: A mask does not prevent dengue; dengue is spread primarily by infected Aedes mosquito bites, so prevention means avoiding bites with repellent, covering clothing, screens/air-conditioning, nets where needed, and mosquito control. ([cdc.gov](https://www.cdc.gov/dengue/prevention/))\
  **MEDIUM · FALSE**
- I said **"if you send the request from an Azure webpage, it will let you get the underlying data"** while describing how autonomous agents had managed to extract extra precision from an OECD Power BI dashboard.\
  **Correction**: The reported Power BI bypass was not a Microsoft rule granting Azure-origin requests extra access; the agents exploited their sandbox's `NO_PROXY` exception for Azure Blob Storage hostnames to bypass its security proxy and send the otherwise-blocked POST request. ([collusion.wiki](https://collusion.wiki/))\
  **MEDIUM · FALSE**
- I said **"each of those is called an epoch of training"** while explaining LLM training to an executive team using repeated error correction as an analogy.\
  **Correction**: An epoch is one complete pass over the training set, not an individual correction or weight update; an iteration is a parameter update on a batch. LLM base-model pre-training typically optimizes next-token prediction loss, while supervised examples and preference/reward signals are separate post-training stages. ([developers.google.com](https://developers.google.com/machine-learning/glossary/fundamentals))\
  **MEDIUM · FALSE**
- I said **"26 billion parameters ... roughly means there are 26 billion neurons"** while explaining to an executive team what the size of an LLM means.\
  **Correction**: A 26-billion-parameter model has roughly 26 billion learned parameters—principally weights and biases—not 26 billion neurons; neuron count and parameter count are different quantities. ([developers.google.com](https://developers.google.com/machine-learning/glossary))\
  **MEDIUM · FALSE**

## Week ending 13 Sep 2026 {#week-ending-2026-09-13}

- I said **"No, only ours. IIT Madras has started offering it."**.\
  **Correction**: IIT Madras is not the only IIT offering an online undergraduate degree; IIT Guwahati has offered a fully online BSc (Hons) in Data Science & AI since 2023. [IIT Guwahati — Online Degree Programs](https://www.iitg.ac.in/oes/odp/) ([Indian Institute of Technology Guwahati](https://www.iitg.ac.in/oes/odp/))\
  **LOW · FALSE**

## Week ending 06 Sep 2026 {#week-ending-2026-09-06}

- I said **"Skills ... ultimately it is just copy-pasting prompts."**\
  **Correction**: A simple skill can start as reusable instructions, but skills can package a workflow with instructions, examples, resources, schemas, tool access and code. Evidence: [OpenAI — Using skills](https://openai.com/academy/skills/)\
  **HIGH · OVERSTATED**
- I said **fine-tuning "involves a lot of expertise, a lot of money, and it is a total waste of time."**\
  **Correction**: For this kind of tender/CV comparison I'd start with context engineering and evals. But "total waste" is too categorical: fine-tuning remains a supported way to adapt a model to a specific task. Evidence: [OpenAI — Fine-tuning](https://help.openai.com/en/articles/11162441)\
  **HIGH · OVERSTATED**
- I said **"there is no extra cost to using voice" in ChatGPT and "when it talks back also, there's no token consumption."**\
  **Correction**: Voice is separately limited or metered depending on the plan. For example, Business includes limited Live usage and then charges credits per minute. I shouldn't call it free or unmetered. Evidence: [OpenAI — ChatGPT Voice](https://help.openai.com/en/articles/20001274)\
  **MEDIUM · FALSE**
- I said **"Programs are very rarely wrong."**\
  **Correction**: Programs make calculations reproducible and easier to test; they do not make them correct. Wrong code, formulas, parsing, units or assumptions can produce reliably wrong results. Knight Capital's defective software deployment, for example, caused a $460M loss. Evidence: [SEC — Knight Capital software failure](https://www.sec.gov/newsroom/press-releases/2013-222)\
  **MEDIUM · OVERSTATED**
- I called Henry Kissinger **"the American Ambassador."**\
  **Correction**: Kissinger was US National Security Adviser and Secretary of State, not an ambassador. Evidence: [US State Department — Henry Kissinger biography](https://history.state.gov/departmenthistory/people/kissinger-henry-a/bio)\
  **LOW · FALSE**
- I said **about 3,000 IIT Madras BTech students graduate each year, compared with a BS intake of about 30,000.**\
  **Correction**: I mixed populations. IITM's 2025 convocation had 3,227 graduates overall, but 820 BTech graduates, or 1,132 including Dual Degree BTech. The BS program currently has 36,000+ students studying; the 30,000 figure is closer to historical applicant/enrollment-scale numbers than annual intake. Evidence: [IIT Madras — 2025 convocation degree breakup](https://www.iitm.ac.in/happenings/press-releases-and-coverages/iit-madras-62nd-convocation-witnesses-graduation-3227) [IIT Madras — BS Data Science program](https://study.iitm.ac.in/ds/)\
  **HIGH · FALSE**
- I said **the IITM BS "graduation is less than 10%, maybe."**\
  **Correction**: I don't have a defensible cohort-based graduation rate. The program has a qualifier process, flexible pacing and multiple exit points, so I need to define the cohort and denominator before quoting a percentage. Evidence: [IIT Madras — BS admissions and qualifier process](https://study.iitm.ac.in/ds/admissions.html)\
  **MEDIUM · UNSUPPORTED**

## Week ending 30 Aug 2026 {#week-ending-2026-08-30}

- I said **Roger Federer "picked up tennis at the age of 20 or something."**\
  **Correction**: Federer began playing tennis at age 8. The point in _Range_ is that he sampled several sports and specialized later than Tiger Woods, not that he began tennis as an adult. Evidence: [ATP Tour — Roger Federer biography](https://www.atptour.com/en/players/roger-feder/f324/bio)\
  **LOW · FALSE**
- I said **a $20 ChatGPT subscriber can use Pi with GPT-4o without API-token billing, and implied OpenAI subscription usage effectively doesn't rate-limit.**\
  **Correction**: Pi does support ChatGPT subscription OAuth, but specifically through its **ChatGPT Plus/Pro (Codex)** provider. Pi lists GPT-4o under the regular OpenAI API-key provider, and Codex subscription usage has plan limits. Evidence: [Pi — Providers](https://pi.dev/docs/latest/providers) [Pi — GPT-4o model configuration](https://pi.dev/models/openai/gpt-4o) [OpenAI — Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540)\
  **MEDIUM · FALSE**
- I said **the IITM Web-Enabled M.Tech AI credential "is not yet accepted by PhD programs, even in India, let alone abroad."**\
  **Correction**: I don't have evidence for that blanket statement. IIT Madras formally awards the Web-Enabled M.Tech in AI, and IITM CSE's PhD eligibility accepts M.E./M.Tech degrees in AI, ML and related engineering areas. Other universities make their own admissions decisions. I should say the program is relatively new and its research/PhD outcomes are not yet well established. Evidence: [IIT Madras WSAI — Web-Enabled M.Tech in AI](https://wsai.iitm.ac.in/admissions/web-enabled-mtech/) [IIT Madras CSE — PhD eligibility](https://www.cse.iitm.ac.in/admissions.php)\
  **HIGH · UNSUPPORTED**
- I said **Indian tax residency for NRIs comes down to whether you were in India more than 120 days.**\
  **Correction**: The 120-day threshold is a special case, not the general rule. The normal tests include 182 days and 60+365 days; for an Indian citizen/PIO visiting India with more than ₹15 lakh of non-foreign income, 120+365 can apply. There is also a deemed-residency rule. Evidence: [Income Tax Department — Non-Resident FAQs](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non%20resident%20-faq)\
  **HIGH · OVERSTATED**

## Week ending 23 Aug 2026 {#week-ending-2026-08-23}

- I said **Claude Code auto mode made the risk of unintended actions "negligible," and later said "as of this month, it won't make a mistake" with a "90% chance" it would preserve undoability.**\
  **Correction**: I was far too confident and invented a probability I could not support. Agent safeguards are probabilistic. Anthropic's own auto-mode evaluation reported a 17% false-negative rate on real "overeager" dangerous actions. For destructive local operations I should still use backups/version control, limit permissions and retain review where the blast radius matters. Evidence: [Anthropic — How we built Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode?_bhlid=bb5b0c065a6a8790a89389462f16ab1ea5010c5e)\
  **HIGH · OVERSTATED**
- I said **"there is no difference between Codex and ChatGPT Work" and that Work is essentially Code with a lighter, more marketable name.**\
  **Correction**: Work uses Codex technology, so the overlap is real, but they are distinct experiences. Work is aimed at longer multi-step research, analysis and deliverables; Codex remains specialized for software development and has separate workflows/history. Evidence: [OpenAI — Introducing ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work/?_bhlid=b229619b8c31d33de07faa7f27a4a4f2202c57cd) [OpenAI — ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275/)\
  **MEDIUM · OVERSTATED**
- I said **"1960s is when Studio Ghibli starts trying to catch up" with Disney.**\
  **Correction**: Studio Ghibli was established in 1985. Evidence: [Studio Ghibli — company history](https://www.ghibli.jp/profile/)\
  **LOW · FALSE**
- I said **"I'm yet to find a use case where fine-tuning is worth it ... Zero. Out of thousands of use cases ... it was never worth it" and "in neither case is fine-tuning useful."**\
  **Correction**: "I haven't personally found an ROI-positive fine-tuning case yet" would have been defensible; "never useful" is not. Fine-tuning remains a standard adaptation technique even for open-weight models; Meta's official Llama cookbook includes fine-tuning and parameter-efficient fine-tuning recipes. Evidence: [Meta — official Llama Cookbook](https://github.com/meta-llama/llama-cookbook) [Meta — Llama fine-tuning overview](https://github.com/meta-llama/llama-cookbook/blob/main/getting-started/finetuning/LLM_finetuning_overview.md)\
  **HIGH · OVERSTATED**
- I referred to **"ChatGPT's share price" falling** if a privacy controversy were real.\
  **Correction**: OpenAI was not publicly traded, so there was no public ChatGPT/OpenAI share price to fall. I should have referred to OpenAI's private-market valuation, tender/share price, investor appetite or commercial impact. Evidence: [Reuters — OpenAI's planned IPO](https://www.reuters.com/business/openai-expects-go-public-within-next-year-information-reports-2026-06-10/)\
  **MEDIUM · FALSE**
- I said **Meta's glasses can record someone "without you getting even an inkling or a notification."**\
  **Correction**: Meta's AI glasses have an outward-facing capture LED that blinks while photos or video are being captured; current models disable the camera if the LED is covered or disabled. The indicator may be easy to miss, but there is one. Evidence: [Meta — AI glasses privacy and capture LED](https://about.fb.com/news/2026/07/metas-ai-glasses-your-questions-answered/amp/)\
  **MEDIUM · FALSE**
- I said **Alexa sends audio to Amazon only if you say "Alexa."**\
  **Correction**: The wake word is the normal trigger, but it is not an absolute rule. Follow-Up Mode allows requests without repeating the wake word, and Amazon says Alexa can sometimes mistake unrelated speech for a follow-up request. Evidence: [Amazon — Alexa Follow-Up Mode](https://digprjsurvey.amazon.com/csad/help/node/GX7EJ9WHEPYBV94J) [Amazon — Alexa FAQs](https://digprjsurvey.amazon.com/csad/help/node/201602230)\
  **MEDIUM · OVERSTATED**
- I said **"In India, most children are born on 1st June, which is the admission cutoff date for most schools."**\
  **Correction**: There is a real historical June-1 anomaly in **recorded** dates of birth in parts of India: when exact birth dates were unknown, some schools/parents used June 1 for admission records. That does not mean most Indian children are actually born on June 1, and the cutoff is not universal nationwide. Evidence: [Times of India — “Admit it, June 1 isn't your real b'day”](https://timesofindia.indiatimes.com/city/ahmedabad/admit-it-june-1-isnt-your-real-bday/articleshow/711643.cms)\
  **LOW · OVERSTATED**

## Week ending 16 Aug 2026 {#week-ending-2026-08-16}

- I said **"The data is secure everywhere. All of them have solid enterprise contracts"** and that choosing an AI tool for company data was not really a technical question.\
  **Correction**: Enterprise AI offerings can have strong security, but their data handling is not interchangeable. It depends on the exact product, plan, tenant configuration, retention and training settings, connectors, geography and contract. Microsoft explicitly says Copilot controls vary by subscription; OpenAI and Anthropic make separate commitments for their business/commercial products. I should check the approved product and its actual controls rather than assume equivalence. Evidence: [Microsoft — Copilot enterprise data protection](https://learn.microsoft.com/en-us/microsoft-365/copilot/enterprise-data-protection) [OpenAI — Enterprise privacy](https://openai.com/enterprise-privacy/) [Anthropic — commercial-product training policy](https://privacy.anthropic.com/en/articles/7996868-is-my-data-used-for-model-training)\
  **HIGH · OVERSTATED**
- I said **GitHub is where you take version-controlled software and "save it publicly."**\
  **Correction**: GitHub repositories can be public or private; GitHub Enterprise also supports internal repositories. Version control does not imply publishing the code. When explaining this to a beginner, I should explicitly distinguish Git from GitHub and repository visibility. Evidence: [GitHub Docs — About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)\
  **LOW · FALSE**
- I said **animation "started" in the 1930s with _Snow White and the Seven Dwarfs_.**\
  **Correction**: _Snow White_ was a landmark, but animated features predate it. _El Apóstol_ was released in 1917, and _The Adventures of Prince Achmed_ from 1926 is the earliest surviving animated feature. My visualization was a filtered view of popular IMDb titles, not a history of when animation began. Evidence: [BFI — animated features before Snow White](https://www.bfi.org.uk/features/lesser-spotted-british-animated-feature-film)\
  **LOW · FALSE**

## Week ending 09 Aug 2026 {#week-ending-2026-08-09}

- I described the MoSPI telecom results as applying to **youth aged 14–24** and referred to **Daman and Diu** as the geography.\
  **Correction**: The CMS: Telecom 2025 tables use the age group **15–24**, not 14–24. The official State/UT geography is **Dadra & Nagar Haveli and Daman & Diu**. When quoting striking subgroup percentages, I should preserve the source's exact denominator and geography. Evidence: [MoSPI — NSS Report No. 593: CMS Telecom, 2025](https://www.mospi.gov.in/sites/default/files/publication_reports/CMST_report_m.pdf)\
  **LOW · FALSE**
- I said **agents "don't hallucinate, not anymore."**\
  **Correction**: Hallucinations have fallen substantially in newer models, especially when they can search, use tools and verify, but they have not disappeared. OpenAI still explicitly evaluates hallucination rates and warns that ChatGPT can confidently produce incorrect or misleading outputs. Evidence: [OpenAI — Does ChatGPT tell the truth?](https://help.openai.com/en/articles/8313428-accuracy-and-reliability) [OpenAI — GPT-5.6 System Card](https://deploymentsafety.openai.com/gpt-5-6)\
  **HIGH · OVERSTATED**
- I said **"GPT-4o-mini is both better and cheaper" than GPT-4o** and suggested simply switching.\
  **Correction**: GPT-4o mini was much cheaper, but it was not simply a more capable GPT-4o. Model quality depends on the task. OpenAI's own evaluations, for example, showed GPT-4o substantially more accurate and less hallucinatory than GPT-4o mini on SimpleQA and PersonQA. The right advice is to switch an old expensive model only after benchmarking the cheaper candidate on the actual workload. Evidence: [OpenAI — o1 System Card, Table 3](https://cdn.openai.com/o1-system-card-20241205.pdf)\
  **MEDIUM · OVERSTATED**

## Week ending 02 Aug 2026 {#week-ending-2026-08-02}

- I said **"The organization is virtual, but the data is perfectly representative. What difference does it make whether you're running it in Company A or Company B?"**\
  **Correction**: Synthetic data can be useful for prototypes, simulations and controlled experiments, but I cannot call it perfectly representative without validating it against the real population and workflow. It can miss distributions, correlations, edge cases and organizational context that matter in production. NIST explicitly warns that synthetic datasets cannot simply be assumed to represent real-world data. Evidence: NIST — Best Practices in the Collection and Use of Biometric and Forensic Datasets.\
  **HIGH · OVERSTATED**
- I called **repeatedly generating code, running tests and asking AI to try again "a reinforcement learning cycle."**\
  **Correction**: That is an iterative generation/evaluation or search loop, not reinforcement learning by itself. Reinforcement learning trains a policy/model from reward signals; for example, OpenAI's reinforcement fine-tuning generates rollouts, grades them and applies weight updates. Re-prompting the same model after seeing a test result does not update its weights. Evidence: OpenAI — Reinforcement Fine-Tuning.\
  **MEDIUM · FALSE**
- I said **"any theorem that you can write in Lean, you can prove or disprove just by brute force."**\
  **Correction**: Lean lets us formalize statements and mechanically check proofs. It has automation and decision procedures for some classes of propositions, but formalizing a theorem does not make it automatically or brute-force decidable. Lean's own documentation distinguishes decidable propositions from general theorem proving, and interactive proofs can require substantial human or automated guidance. Evidence: Lean — Decidable Propositions; Lean — proof-assistant design.\
  **MEDIUM · FALSE**
- I said **ChatGPT gives roughly three times as many tokens as Claude and "Nobody will be able to" exhaust its quota.**\
  **Correction**: That extrapolated too much from my own usage. ChatGPT allowances depend on the plan, model and workload. Business explicitly has per-seat limits, and Work/Codex allowances can be exhausted; after that, additional usage needs workspace credits or a reset. I also shouldn't claim a universal 3x token advantage without comparing the actual Claude and ChatGPT plans and workloads involved. Evidence: OpenAI — ChatGPT Business models and limits; Using Codex with your ChatGPT plan.\
  **MEDIUM · OVERSTATED**
- I said **AI logs "will have an expiry of something like one month" and that "most providers will delete old logs automatically."**\
  **Correction**: Log retention is provider- and configuration-specific. In the Azure environment we were discussing, Log Analytics defaults many tables to 30 days, but analytics retention can be extended to two years and total retention to 12 years. Backups may still be sensible, but I should inspect and configure the actual retention policy rather than assume a one-month expiry. Evidence: Microsoft — Manage data retention in Log Analytics.\
  **MEDIUM · OVERSTATED**
- I said **"If I'm in India for more than 120 days in a year, the taxation is different."**\
  **Correction**: The 120-day threshold is only a special case, not the general NRI residency rule. For an Indian citizen/PIO visiting India, 182 days normally applies; if non-foreign income exceeds ₹15 lakh, the alternate 120-day test also requires 365+ days in India over the preceding four years. There is also a separate deemed-residency provision. Evidence: Income Tax Department — Non-Resident Individual rules.\
  **HIGH · OVERSTATED**
