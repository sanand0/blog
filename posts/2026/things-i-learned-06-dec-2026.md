---
title: Things I Learned - 06 Dec 2026
date: 2026-12-06T00:00:00+00:00
categories:
  - til
description: I learned that the hard part keeps changing, from writing code to knowing what to build, and that good agent prompts depend on knowing what you want. I also corrected several mistakes about AI, surveys, and software.
tags: [ai-agents, experiments, fact-checking]
---

This week, I learned:

- What's hard is valuable. But that keeps changing over time. <!-- https://claude.ai/chat/d92a390a-af9b-41e5-9470-d0070e8978c8 -->
  - Food: Finding it -> growing it -> distributing it -> refusing it. My advice: don't waste food -> don't waste appetite.
  - Code: Writing it -> running it -> deploying it -> knowing what to code. My advice: plan carefully -> prototype rapidly.
  - Books: Copying it -> publishing it -> selling it -> reading a whole book. My advice: read widely -> read deeply.
  - Maps: Surveying -> charting -> navigating -> deciding where to go. My advice: hire a guide -> carry a map -> wander on purpose.
  - Music: Playing -> recording music -> shipping at scale -> a song someone plays twice. My advice: practice well -> prepare well -> pick well.
  - Pictures: Painting a face -> sitting still for a camera -> capturing the moment -> believing the photo. My advice: smile -> enjoy -> verify!
- Like over-eating, over-wealth can be unhealthy - [Study 1](https://doi.org/10.1002/mar.21387), [Study 2](https://pubmed.ncbi.nlm.nih.gov/25347131/). Or at least, [benefits plateau](https://doi.org/10.1073/pnas.2208661120).
  But I might be wrong: [millionaries](https://pubmed.ncbi.nlm.nih.gov/29320930/) and [lottery winners](https://www.nber.org/papers/w24667) _do_ get happier. <!-- https://chatgpt.com/c/6b151cde-8924-83ec-8792-546af460fa7e -->
- AI Shopping recommendations are less robust than I thought, #ForNow. [Ethan Mollick](https://x.com/emollick/status/2124970360445796544)
- How well someone knows what they want when prompting an agent seems a pretty important skill. It's the difference between a novice versus a software architect prompting. It's the difference between the end user versus a contractor prompting. Do you know what you want? Can you smell the bugs? Can you feel the outcome?
- "Start with the hardest version you can check." High-leverage advice from [Addy Osmani](https://x.com/addyosmani/status/2128026328871952420) on how to be ambitious with agents.
- My learnings on how to run an innovation team from [How to run your product team like a research lab | Dan Shipper (Every)](https://www.youtube.com/watch?v=DqF08Dz3nok)
  - Keep teams VERY small. One, maybe 2 people. Coordination is hard.
  - Pick one pirate who ventures out wildly. And an architect who shapes what they find.
  - Dog-food the output. Tighten feedback loop by BEING the users.
  - Run multiple parallel experiments. Overlap is OK, even good.
  - Communicate yours results AND plans.
  - Ensure value: publish blogs, run training / workshops, client programs, ...
- [Realtime video generation](https://hjrphoebus.github.io/Semantic-Forcing/) seems close to reality. [Hybrid Attention](https://arxiv.org/abs/2604.10103) manages almost 30fps.
- I've a feeling that influiencing the top university entrance exams might have the highest trickle down impact on changing the education system. I mean, change what JEE rewards, and schools, tuition centres, parent incentives, ... a fair number of things could change. And the effort might be less
- I stood at a [Yo-Chi](https://yochi.com.sg/) queue behind ~100 people. There was 1 male teen 9 people ahead, a 50-year-old man 22 people behind me, and a few pre-teen boys scattered. The rest were female, mostly teens, with a few under 30. I haven't felt this out-of-place in a while. But the toppings did taste good!
- I was keen on testing [Codex composer predictions](https://help.openai.com/en/articles/20001601-composer-predictions-in-codex) after [Charlie Marsh's glowing praise](https://x.com/charliermarsh/status/2127455845617414256) - but it's not yet available for Plus users #ForNow.
- [Interview with a Productivity Freak in 2026](https://www.youtube.com/watch?v=guvFKt_Zjqw). Funny, and feels like me. Time to [sharpen the saw](https://www.franklincovey.com/courses/the-7-habits/habit-7/) less and actually DO something. Like actually watching that full 6m video than feel happy about journaling it.

## Mistakes I made

[Week ending 06 Dec 2026](https://www.s-anand.net/blog/mistakes-i-made/#week-ending-2026-12-06)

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

  ![](https://files.s-anand.net/images/2026-12-06-til-ai-expense-avalanche.avif)

- I said **"found one site that so far had not been documented anywhere"** when recounting an AI-assisted discovery of a Maya archaeological site.\
  **Correction**: [Pietro Miotti's agents](https://pietromiotti.com/latest/maya-site/) found the site using LiDAR data, not satellite photos. But archaeologists had already published it in 2025. The agents were good at finding the site, not so good at finding the paper!\
  **MEDIUM · FALSE**

## Questions I was asked

[Week ending 06 Dec 2026](https://www.s-anand.net/blog/questions-i-am-asked/#week-ending-2026-12-06)

- **Question**: Don't collaborative applications need a central server or a long-running process on someone's machine? Asked while designing peer-to-peer file sharing.\
  **Answer**: Not necessarily our own server. My polling app communicates via MQTT and saves results locally using the browser's File API. My preference is website > bookmarklet > extension > local application > server. Move up in complexity only when required. Servers create an expectation of maintenance.
- **Question**: How do we benchmark a model that converts videos into structured data? Asked while exploring video JSON as a searchable representation.\
  **Answer**: Take actual innovation team meeting videos and a real task: find demos relevant to different people's interests. Can an agent find a demo where I never described what was happening, just from the visuals?
- **Question**: Can we detect cheating in remote interviews without installing anything on the candidate's machine? Asked while exploring eye movements as indicators of cheating.\
  **Answer**: Cheating is a depreciating problem. Having collected screens, webcams and agent logs from students, I'd rather use their agent logs to assess their capabilities. Flip the problem: measure capability, not cheating.
- **Question**: What should banking and fintech leaders have on their radar for 2027? Asked while preparing a feature on US tokenization and fintech strategy.\
  **Answer**: Agents spending money. When I imposed a $1 AI usage limit on students, some spent $7-12 because I was checking the limit AFTER the transaction. Imagine that happening with banking transactions. Programmable payments and agents together will be particularly interesting.
- **Question**: How can technology help financial institutions adapt to new regulations? Asked in the context of emerging stablecoin standards and compliance requirements.\
  **Answer**: Use AI to convert policies into computer programs. Have compliance experts review the rules, then run deterministic tests whenever relevant data changes, rather than waiting for a report post facto. We don't need AI to MAKE the compliance decision.
- **Question**: Why should fintech leaders care about programmable payments? Asked while exploring practical applications of payment tokenization and AI agents.\
  **Answer**: If I ask an agent to book a business class flight below $2,000, I don't want to give it my entire credit card. Give it authority for that specific transaction. There's also an opportunity for banks to help customers decide WHAT to pay, not just execute the payment.
- **Question**: What additional security considerations should banks have as AI agents start making payments? Asked at the end of a discussion on fintech strategy and agentic transactions.\
  **Answer**: Hire people to try psychological and phishing tactics on agents. Can you persuade an agent to pay a fake invoice or convince it that a payment is a refund? We've spent decades studying how humans get conned. We need to study how AI gets conned.
- **Question**: Will closed-source frontier models survive as open-weight models catch up? Asked while discussing the AI bubble and convergence between model providers.\
  **Answer**: Intelligence begets intelligence. If the smartest models help build even smarter models, frontier labs could keep pulling ahead. If intelligence gains plateau, open-weight models will catch up.
- **Question**: For those who don't use an agent development environment, do you switch between multiple harnesses? Asked while comparing agent development setups.\
  **Answer**: Half the time, one harness. The rest, VS Code / Haven + SSH + tmux + CLI agents. Herdr and Moshi felt like "Wow", but I felt more at home with the boring stack.
- **Question**: Is benchmarking another document extraction model a worthwhile research project? Asked while choosing innovation experiments around newly released models.\
  **Answer**: Not a very promising direction unless we have a unique dataset. Benchmarks become obsolete so rapidly that just-in-time benchmarks are more valuable. The datasets are increasingly the asset.
- **Question**: Should we experiment with Manim for AI-generated videos? Asked while choosing between several programmatic video generation tools.\
  **Answer**: If you can think of an innovative KIND of video you want to create, go ahead. Manim, Blender, Remotion, whatever — that's secondary. The concept is more important than exploring a specific tool.
- **Question**: If agents can learn and improve themselves, what is the student's role? Asked while analyzing student-agent co-learning in repeated TDS maze exams.\
  **Answer**: One student's agent stopped playing after scoring 150, as instructed. She learned to change the objective to "Get the maximum marks till the timer clocks — 300, 500, I don't care." The agent then built more specialized solvers. She understood the strategy without necessarily understanding the underlying mathematics.
- **Question**: Could AI-generated 3D city maps accelerate game development? Asked after demonstrating a Three.js model of Kathmandu generated from OpenStreetMap data.\
  **Answer**: Yes, but replacing existing workflows is slower than creating possibilities that didn't exist before. What if we walked through a factory or retail store with a camera and created a 3D model suitable for simulations?
- **Question**: Should always-on agents subscribe to real-time notifications from email, calendars and other applications? Asked while comparing operating system notifications with Gmail's Watch API.\
  **Answer**: Not unless seconds matter. "Get something done" requires no inbound notifications. "Tell me if there's something I need to act on this afternoon" requires hourly polling. Even two-minute polling is fine for many applications.
- **Question**: Should an agent's memory be portable across machines? Asked while arranging for different team members to run the meeting agent.\
  **Answer**: Yes. It's the TEAM's knowledge, not the machine's. Tomorrow, you should be able to run our innovation team meetings yourself with the same agent memory.
- **Question**: My agent stopped working midway through the exam and I had to take over manually. Am I missing something from the course? Asked after relying almost entirely on Claude during repeated maze practice sessions.\
  **Answer**: No. Ideally, YOU decide when to take over based on where the agent is struggling. Another student found that agents were poor at navigation, so he navigated while they solved problems. Learning to switch control between humans and agents is itself a powerful skill.
- **Question**: How do we give employees AI-based wellness monitoring without making it intrusive? Asked while discussing periodic webcam-based posture assessments.\
  **Answer**: Make it a web page that employees voluntarily open. Process their posture, keep the scores locally, and let them decide whether to share them. They can turn it off whenever they want. Build for what people CAN do, not what they MUST do.
- **Question**: What sources do you follow to keep up with AI developments? Asked while discussing how to identify emerging technology and business opportunities.\
  **Answer**: I follow about 20 people on Twitter, plus blogs. LinkedIn is less useful. Benchmarks tell me which models are good, but what I'm more interested in is how people are USING them.
