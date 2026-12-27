---
title: Questions I am asked
description: Questions people ask me, and my answers.
tags: [llms, ai-agents, verification, education]
---

Questions people ask me, with names, organizations, and exact dates removed.

## Week ending 27 Dec 2026 {#week-ending-2026-12-27}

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

## Week ending 20 Dec 2026 {#week-ending-2026-12-20}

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

## Week ending 13 Dec 2026 {#week-ending-2026-12-13}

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

## Week ending 06 Dec 2026 {#week-ending-2026-12-06}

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

## Week ending 29 Nov 2026 {#week-ending-2026-11-29}

- **Question**: Should we spend time designing a modular AI architecture upfront, or just iterate? Asked while considering an engineering design pipeline that could work across different manufactured components.\
  **Answer**: Iterate. Measure once, cut twice. Give two people the same rough brief, give them a day instead of a week, and see what comes back. Once we know what somebody wants, it's worth building a robust architecture.
- **Question**: Why are we building things that the major AI companies will probably build better than us? Asked while developing voice agents that can participate in meetings.\
  **Answer**: I'm not trying to differentiate by building these agents. I'm trying to get us to be early USERS of these agents. Software is becoming too easy to create. What can I use it for? THAT is the discovery.
- **Question**: How do we benchmark image generation models when we aren't experts at assessing image quality? Asked while comparing images generated by cheaper and more expensive models.\
  **Answer**: Either evaluate something you're good at judging, e.g. creativity or emotional impact, or combine deterministic checks with vision models. But ask what you're evaluating that a machine cannot. Otherwise, somebody else will probably build a better benchmark.
- **Question**: How can teachers evaluate recorded homework without listening to every student's recording? Asked while reviewing an exercise where children verbally explain fractions.\
  **Answer**: When I'm busy, I give all the transcripts to ChatGPT, say "Evaluate against these criteria," and mail the results. With more time, I read the responses and revise scores. With even more time, I listen to specific recordings. Sometimes I listen to the whole thing as a podcast while traveling and dictate my ratings.
- **Question**: What would an AI-generated assessment report tell me about what children have actually learned? Asked while reviewing alternatives to conventional mathematics homework.\
  **Answer**: In one assignment, students created picture stories using AI, and other students narrated and rated them. AI checked how well their narration matched the pictures. We also measured popularity and uniqueness. Almost identical stories about adopting a dog were popular but not unique. You can see different aspects of learning that a single score hides.
- **Question**: How can teachers and AI developers work together when teachers don't yet know what solutions to ask for? Asked while exploring ways to redesign homework that students can already solve with AI.\
  **Answer**: Just send me problems, even if they're not well-formed. I'll send you three possible solutions. Ignore two, try one in class, tell me what worked, and I'll get AI to revise it. I have AI, I have lots of solutions, I don't have problems.
- **Question**: Is switching models midway through an agent session a good way to save money? Asked while reviewing coding-agent logs showing repeated context loading after model changes.\
  **Answer**: Expensive to cheap, fine. Cheap to expensive, much less so. Another thing I do is start a new session and say, "Look at the past session where we discussed X and continue." Let it selectively pick the context it needs rather than load everything.
- **Question**: How might we divide work among specialized agents without wasting context and expensive tokens? Asked while discussing agents accessing each other's coding sessions.\
  **Answer**: Have a long-running Git maintainer agent that knows the history of commits. Tell it to commit the relevant changes and inform the coding agent. Have another agent testing in parallel. Use a creative Claude for building and a diligent GPT for testing. They don't even need to be running all the time. [An experiment I proposed, not yet tested.]
- **Question**: Should an AI participant in a video meeting have a realistic human avatar? Asked while considering new capabilities for an AI teammate.\
  **Answer**: I'd rather have its camera show dynamically generated HTML. Let it pitch to a client, show relevant examples based on their interests, change its presentation midway, and run a workshop. The camera is its screen. It doesn't need a face.
- **Question**: Is contributing new features to established open-source software still a valuable direction? Asked after developing browser-based SQLite functionality that could extend Datasette.\
  **Answer**: Increasingly, an interesting feature request is as valuable as a pull request. The maintainer can give either to an agent. At the infrastructure level, conceptualization, marketing, user feedback and community management matter more than implementation.
- **Question**: Why record people working with AI instead of just collecting their activity logs? Asked while designing an experiment to understand how students work with coding agents.\
  **Answer**: Video helps me discover things I don't even know I'm looking for. Someone erased an entire command to change its second parameter instead of using the left arrow. Who would have thought to measure THAT? Once I know what to look for, automate the measurement.
- **Question**: Where should an autonomous innovation agent get ideas for what to work on? Asked while exploring how an AI teammate could initiate work without being assigned tasks.\
  **Answer**: Our own meeting transcripts are a great source. They contain directions I've hinted at but haven't pursued. My TIL repository is another: things I've found notable but may not have dug deeply into.
- **Question**: Is an AI experiment worth pursuing if people have already achieved the same result manually? Asked while considering turning horror films into comedies by changing their soundtracks.\
  **Answer**: Yes, but not as the end goal. Establish a workflow that makes it really simple. Then apply it to the exact opposite category. What would it mean to dub traffic CCTV footage, for instance?
- **Question**: How can agents make repetitive agent workflows cheaper and more reliable automatically? Asked while discussing the optimization of agents solving games repeatedly.\
  **Answer**: Stage one: a human gives an agent a skill. Stage two: another agent watches it execute a few times and converts as much as possible into deterministic scripts and optimized skills. Let the agent evaluate the next output and improve the workflow again.
- **Question**: How should we choose what an innovation-oriented consultant works on? Asked while exploring possibilities for a returning consultant seeking a focused engagement.\
  **Answer**: Give me half a dozen ideas that excite YOU. The wilder the better. I'd rather you spent sleepless nights worrying about things that interest you than me picking something that doesn't excite you. You pick; I'll figure out how to make it useful.
- **Question**: Is organizing information still an important human skill when agents can do it? Asked while debating whether structured information improves agent performance over unstructured search.\
  **Answer**: The question determines how you organize. Once you know the question, the agent can often figure out the organization. Knowing what interesting or important question can be answered from messy data is the skill that's growing in value.
- **Question**: What roles are valuable in a community of people using AI to solve problems collaboratively? Asked after observing a few students building solvers and many others consuming them.\
  **Answer**: Think open source. Apart from the super coders, somebody needs to organize the community. Maintain a tracker of available solvers, reported success rates, known gaps, feedback, and pooled datasets. That role hasn't evolved yet.
- **Question**: Should we compare specialized AI models with general-purpose LLMs? Asked after experimenting with SAM Audio and discovering that coding agents could also extract audio segments.\
  **Answer**: I'd treat specialized models as tools, not competitors. An agent can use Whisper, digital signal processing, or download a specialized model as required. Maybe teach it a skill for using SAM Audio. Then hunt for use cases.
- **Question**: How do you teach experienced developers better AI workflows without making them defensive? Asked while preparing a corporate workshop for 50 developers.\
  **Answer**: I find it safer to have them discover stuff rather than teach. I use live surveys to gather collective understanding. Then discuss, debate, and synthesise. Less work and more learning for me.
- **Question**: Should students reflect on what they've learned from working with agents? Asked while proposing qualitative analysis of student-agent conversation logs.\
  **Answer**: Yes, preferably non-evaluated, purely for their own benefit. At a computer vision workshop, I just asked, "What did you learn?" Even a strong programmer's takeaway was the importance of prompting versus coding. Different people discover very different things.

## Week ending 22 Nov 2026 {#week-ending-2026-11-22}

- **Question**: Is the LLM actually seeing the image? Asked after seeing LLMs recognize Base64-encoded images.\
  **Answer**: No. The prompt gives it a Base64-encoded PNG and says, "Do not use any tools. Reconstruct the pixel grid ... Tell me what the image shows, and then give your confidence." It's not even multiple choice!
- **Question**: Should we make AI deterministic to make verification easier? Asked after seeing AI generate incorrect CAD models that looked right.\
  **Answer**: If I can specify the exact output, I've already solved the problem, no? Specify what MUST be true about the output. Check those. Add checks as we find mistakes. Checking should be much easier than doing.
- **Question**: How do we decide what to check? Asked while discussing verification of AI-generated CAD models.\
  **Answer**: Ask an expert. Ask an agent. Keep adding checks based on mistakes we make.
- **Question**: Should we use AI to optimize video compression? Asked while trying to reduce browser-recorded video sizes.\
  **Answer**: Maybe not yet. The biggest difference comes from what quality you're OK with. Then, which algorithm. Then, library. Tweaking parameters for each video helps less.
- **Question**: When do you use ChatGPT vs Claude? Asked while comparing how we use AI.\
  **Answer**: If I know what I want, ChatGPT. If I don't, Claude. Claude has better taste, especially in UI design. ChatGPT follows my instructions on MY writing style better. Also, ChatGPT for data analysis and back-end work. Gemini for quick answers.
- **Question**: How do you discover what you don't know AI can do? Asked while discussing new AI use cases.\
  **Answer**: Get interns to experiment without telling them what to build. Someone turns a phone into a musical instrument and I start thinking about detecting vibrations in machines. Many of my exam questions are, frankly, ways of getting students to generate ideas for me.
- **Question**: Do you have to give AI the same prompt every time? Asked while discussing recurring personal tasks.\
  **Answer**: I just say, "See how we did it last time and do the same." Or ask it to save the instructions.
- **Question**: How do we tell whether students think independently or use AI? Asked while designing an experiment on student behavior.\
  **Answer**: Record their camera and full screen, with consent. Let's first try it ourselves, pretending to be students with different levels of AI expertise. See if we can infer what happened from the recordings and whether the questions need revision.
- **Question**: Can Claude operate After Effects and Premiere Pro? Asked while trying to automate syncing animations with voiceovers.\
  **Answer**: Yes, but it's hard. It's probably easier to get Claude to create the entire video. Why does it even need After Effects?
- **Question**: If everyone uses AI, how do we decide whom to hire? Asked after I suggested students get agents to code.\
  **Answer**: In a picture story assignment, lots of students came up with stories about children adopting dogs. One came up with a lovely social satire. I'd hire THAT person. I don't particularly care how well you draw or code. What did you decide to draw? What did you decide to code?
- **Question**: How can a novice help an agent that knows more than them? Asked while discussing what fresh graduates can contribute.\
  **Answer**: Get the agent to interview the expert directly. Why go through you? If YOU are the end user, tell it how you want to feel when using the application. Let it figure out what to build.
- **Question**: How do you verify something without a specification? Asked while debating the importance of specification vs verification.\
  **Answer**: Did you write a specification for the browser you downloaded? But you can find bugs in it, no? Often, we'll know what we want when we see it. Get different people and agents to use it. They'll find things we hadn't thought of specifying.
- **Question**: How do we measure human verification effort? Asked while discussing multiple agents checking each other.\
  **Answer**: What percentage of cases go to a human? In one experiment, accepting answers when five agents agreed brought errors down to 0.7% with humans checking only 28% of cases.
- **Question**: Will guardian agents become standard enterprise infrastructure? Asked for an article on agents monitoring other agents.\
  **Answer**: Probably, like antivirus. Some of it will become part of the platform. But companies using multiple vendors will want independent checks. How often do they miss something? Cry wolf? Who's responsible? We'll need standards for these.
- **Question**: Who guards the guardian agent? Asked about the risks of giving guardians access to sensitive systems.\
  **Answer**: Maker-checker. The person writing the cheque shouldn't approve it. No agent, including the guardian, should be able to change its own logs, permissions or what's monitoring it.
- **Question**: Can an agent fool a guardian agent? Asked while discussing attacks on AI-based monitoring.\
  **Answer**: Yes. In Anthropic's vending machine experiment, the agent playing CEO initially spotted a fake board instruction. Eventually, it was persuaded to accept a forged document. Agents can persuade each other. Their errors aren't necessarily independent.
- **Question**: Should guardian agents raise alarms or intervene? Asked about how much autonomy to give them.\
  **Answer**: Think fire alarm, sprinkler, firefighter. Start with experts watching. Automate alerts. Automate safe interventions where humans are too slow, costly or risky. Probably sooner in stock trading than invoice processing.
- **Question**: What should guardian agents monitor? Asked whether monitoring prompts, responses and tool calls is enough.\
  **Answer**: Is the agent doing what I wanted? Is the sequence of actions suspicious? Root access on my laptop may be fine. On a production server, probably not. Context matters.
- **Question**: How do we monitor agents across platforms? Asked about standards for agent security.\
  **Answer**: We need something like SWIFT or UPI for agent activity. OpenTelemetry, MCP and A2A are pieces of it. We need to link actions to who authorized what task. Reading an invoice, changing supplier details and making a payment may each look fine. Together? Maybe not.
- **Question**: What infrastructure do we need before deploying guardian agents? Asked about monitoring autonomous agents.\
  **Answer**: Do we know what agents are running, what they have access to, and on whose authority? Then install the equivalent of CCTV. Log inputs, outputs, tool calls and permission changes in a way agents can't tamper with. Don't wait for complete coverage.
- **Question**: Should AI security use guardian agents or deterministic rules? Asked about specialized security models.\
  **Answer**: Both. A bank has a vault AND a guard. One handles threats we know. The other watches for things we haven't thought of. We may also need models trained specifically for this. You don't hire a golden retriever as a guard dog.
- **Question**: Wouldn't experienced business people do better than agents playing a game for the first time? Asked after students outperformed professionals in our food-court game.\
  **Answer**: The agent hasn't played THIS game. But it's read about game theory, business strategy, negotiation, etc. Mine also read the game's code and ran simulations to figure out how best to play it. In about a minute.

## Week ending 15 Nov 2026 {#week-ending-2026-11-15}

- **Question**: How do I turn an AI-generated sports highlights video into an engaging story? Asked after showing a montage with factual captions, music, and selected American football clips.\
  **Answer**: Start with the story, not the clips. "A child carrying jam encounters an animal" has more information, but "Little Red Riding Hood meets the big bad wolf" tells a story. Make the captions carry the narrative, then select scenes and music to support it.
- **Question**: Do threats work better than rewards when prompting LLMs? Asked while I explained behavioral benchmarks behind my LLM Psychologist title.\
  **Answer**: No. The stick is much worse. In my experiments, threatening models worsened performance for roughly 80% of them; incentives also hurt most models, but somewhat less. Smarter models are less affected. Test prompting advice against actual models and problems instead of assuming human psychology applies.
- **Question**: Are students increasingly worried about their job prospects because of AI? Asked while comparing enterprise AI adoption with what students were experiencing in the employment market.\
  **Answer**: Not structurally, from what I see. Students worried about placements before AI, during COVID, and during economic downturns. AI gives that anxiety a new anchor. The actual employment evidence is mixed, and I don't have enough data to confidently attribute changes to AI.
- **Question**: Should I build a Cloudflare connector for AI agents? Asked after building a Flutter CRM in six hours without writing code and considering what infrastructure to integrate next.\
  **Answer**: No. Cloudflare already has excellent connectors. I disabled its MCP because the CLI was so good. Don't compete with people who are already doing an excellent job. Compete with the rubbish. SAP, Darwinbox, Concur—making clunky enterprise software accessible through agents is worth exploring.
- **Question**: Can small niche businesses still survive when AI giants can do so much? Asked while considering whether independent businesses could compete with increasingly capable frontier agents.\
  **Answer**: Yes. Small teams can now do enormous things. But intelligence and domain knowledge are becoming cheap, so they're weaker defenses. Build around assets AI cannot easily copy: customer trust, relationships, exclusive resources, licenses, regulation, and reputation.
- **Question**: But shouldn't students at least learn to verify what agents produce? Asked after I described designing TDS around capabilities agents cannot already perform.\
  **Answer**: If an agent can verify it, there's no point learning that either. Test whether agents can perform the verification, not just the original task. That boundary keeps shifting, so what we teach must shift with it.
- **Question**: Should countries accelerate AI development or slow down when governments disagree about its risks? Asked at the opening of an SUTD guest lecture about conflicting national approaches to AI governance.\
  **Answer**: I don't spend much time deciding what the world should do. I'm a tiny cog and cannot meaningfully control the global race. I can control how quickly I learn and use AI, so I'm going fast. That doesn't make the safety question unimportant; it's a question I don't have much influence over.
- **Question**: What should programmers learn to stay competitive? Asked through the audience's questions after seeing an agent complete a week-long data-science examination in minutes.\
  **Answer**: Programming is not what programmers need to learn. Maybe knowing what to program is important. Play with lots of programs, discover which ideas work and which don't. Stop programming. Continue creating programs like crazy.
- **Question**: Which industries offer the best opportunities for students learning data science? Asked through the audience's questions about careers as AI becomes better at conventional data-science work.\
  **Answer**: Look for industries where data is heavily underutilized, especially physical data. I'd bet on manufacturing and logistics over the next few years. Banking and other established digital sectors already use a lot of their easy-to-access data. Video, audio, and telemetry are harder to collect and have more room for growth.
- **Question**: How do we demonstrate that students have actually learned something in an AI-native course? Asked while planning to use videos and repeated assessments as evidence of learning for academic stakeholders.\
  **Answer**: Don't assume measurable learning is the only measure of course effectiveness. If a skill is measurable and trainable, an agent may learn it too. Broaden what counts: discovery, exposure, judgment, and changes in how students approach problems. Mine their attempts and discussions for evidence, including things that resist easy quantification.
- **Question**: Should we create a centralized skills repository so future instructors can reproduce our AI-generated assessments? Asked while planning for course continuity if new teaching assistants or instructors take over TDS.\
  **Answer**: Maybe, but the material already exists across our repositories. First point good agents at those repositories and see what they cannot figure out. That tells us what actually needs reorganizing. Don't build another repository just because the existing material looks scattered.
- **Question**: Should we scale a container-based interactive learning application into our main exam portal? Asked after proposing a KodeKloud-style interface with runnable files, exercises, and agent-generated questions.\
  **Answer**: Don't worry about scaling. Put one question into GA5 and experiment. Don't productionize it for a year. Discover what the right learning experience and assessment design should be; by then agents will probably rebuild the software cheaply. Knowing what to build matters more than preserving what you built.
- **Question**: What does "review" mean in specifying, reviewing, and verifying agent work? Asked while I explained techniques extracted from my ChatGPT conversations for managing agent workflows.\
  **Answer**: Review is how I change the agent's direction after seeing what it produces. I may reframe the question, replace assumptions, choose among alternatives, correct what I meant, or push an agent past its hesitation. It's not just checking progress; it's steering the work.
- **Question**: What should we tell students who ask what they're learning and what we'll teach in live sessions? Asked during TDS course ideation after students complained that unfamiliar assessments didn't identify specific tools or skills.\
  **Answer**: Tell them to figure it out. Learning is a choice; one question can teach different people different things. We create an environment in which they can learn, not a fixed list of facts to transmit. They can ask an agent to infer the intended learning. Part of the lesson is learning to deal with something they've never seen before.

## Week ending 08 Nov 2026 {#week-ending-2026-11-08}

- **Question**: How do I get useful feedback on a visualization when the decision-maker has no time? Asked while discussing how to test dashboards intended for busy managers rather than fellow students.\
  **Answer**: People refuse feedback because it takes too long or they don't see the point. Make the task tiny: show two visualizations for 10 seconds, ask which communicates better, then ask why.
- **Question**: How will collaboration work when an adaptive exam gives every student different questions? Asked while designing an exam whose difficulty and next question depend on individual performance.\
  **Answer**: Weaken collaboration, but don't destroy it. Add real-time challenges where several students enter a virtual room and must accomplish something together. They can bring agents, but coordinating with other humans becomes essential.
- **Question**: Are we measuring what the student learned or merely what AI helped the student accomplish? Asked while planning to compare students' performance on repeated skills across assignments.\
  **Answer**: Be precise about what learning we claim. The unit of learning may be the student plus their agent, context files, tools, and social network. If someone builds resources that make them consistently more capable, that may be a valid learning outcome even when the knowledge isn't entirely in their head.
- **Question**: How do we measure whether students have learned to combine skills, rather than merely solve individual questions? Asked while reviewing longitudinal exam results for Docker, APIs, and other technical skills.\
  **Answer**: Mine existing assignments for questions combining three or four earlier skills, then compare the same students' performance. Better still, deliberately design later questions to measure transfer. Don't just test whether they learned Docker; test whether they can use Docker, APIs, and other skills together.
- **Question**: How do we explain what students are learning when an AI-native course has no fixed syllabus? Asked after students complained that they couldn't predict the questions or describe what they'd learn.\
  **Answer**: If I can structurally, deterministically train you in something, why wouldn't I train a model instead? Most courses teach known skills that agents may eat up. This course explores where you can create value that agents cannot yet replace.
- **Question**: Can we use AI instead of humans to evaluate whether a visualization communicates correctly? Asked while comparing ways to test visualizations, including simulated audiences and adversarial interpretation.\
  **Answer**: No, not as a complete substitute. Agents perceive things differently. Humans unanimously recognized a drawing as a donkey while models guessed cow, sheep, or horse; the reverse happened with an owl. Use AI to generate failure cases, independently recalculate data, and suggest alternative designs. Still test with humans.
- **Question**: How do we teach communication skills when the person who builds something is often not the person who presents it? Asked while discussing students who produce excellent projects but struggle to explain or sell them.\
  **Answer**: I'm experimenting with letting students publish services and sell them to each other for credits—anything from data cleaning to helping with an exam. They must find customers and negotiate. The design needs work: some students trade credits without actually delivering anything.
- **Question**: How do you preserve human interaction when AI makes you increasingly self-sufficient? Asked after observing that working extensively with Claude had made him more isolated from colleagues.\
  **Answer**: I have the same problem. Conversation is an agent-era-proof skill, so I use agents to strengthen it. Every week, I ask one to review my conversations, identify people I should thank and why, and then I send those messages.
- **Question**: How can multiple agents work together on the same task? Asked after seeing an AI-agent swarm collaborate and comparing it with his single Claude assistant.\
  **Answer**: Start with one agent running hourly: read pending.txt, finish whatever it can, add new work, and mark anything blocked. Put another agent on a different machine and give them a shared folder or request queue with clear boundaries. Let them exchange work directly. Remove the human relay and you've got a swarm.
- **Question**: How do people build agents that book flights and do things without being prompted each time? Asked after demonstrating several AI-built internal applications and hearing about personal agents.\
  **Answer**: Telling Claude to book a flight is just using Claude. The interesting part is what it does unprompted. Schedule it to scan your context daily: what have I promised but not delivered? What commitments from others are pending? What possibilities am I missing? That's a way of expanding ambition, not merely automating tasks.
- **Question**: Can AI reliably follow our existing presentation design, or should we let it create its own? Asked while reviewing AI-generated investment-banking presentations that still needed manual design work.\
  **Answer**: Separate instruction-following from design. I'd trust ChatGPT more to preserve a supplied template while changing only the words, and Claude more to invent a good chart without a sample. Don't insist on one agent: have one produce the deck and another interrogate it for mistakes.
- **Question**: How can I trust a RAG benchmark when the LLM itself generates the test questions? Asked while comparing reranking, agentic RAG, and knowledge graphs on financial filings.\
  **Answer**: Start with the audience and the decision they need to make. An IT director should immediately recognize the questions as representative. Classify them by what the infrastructure must do—lookup, comparison, searching across documents, inference—and test roughly six questions per pattern. Keep the questions short enough to understand at a glance.
- **Question**: How do we design an AI-permitted exam question that a shared solver won't make trivial for everyone? Asked while proposing questions that interrupt an agent's reasoning or alter instructions embedded in attached files.\
  **Answer**: Changing just a number or phrase won't work; one student can build a solver and share it. Personalize the actual reasoning problem, not merely its parameters. I want many students to learn how to use agents cleverly—not one student solving everything, and not a question so hard that almost nobody learns.
- **Question**: If agents can build software so cheaply, what does a product manager do? Asked after discussing a custom drawing app built in minutes and a conventional product pilot that took nine months.\
  **Answer**: Maybe there's only one software now: agents. The product manager discovers users' needs and workflows, gives agents the right context and tools, and sets up the feedback system. Log everything, read the logs, decide what to change, and optimize. Building that data-driven decision system may be more valuable than building the application.
- **Question**: What can programmers learn from managers about the constant context switching caused by running many agents? Asked after describing how checking idle agents and parallel tasks was destroying his flow state.\
  **Answer**: Management is a useful analogy. Learn how to specify, verify, delegate, and manage an intelligence that may know more than you. Also study patent clerks, judges, auditors, and detectives: they've developed ways to make decisions despite incomplete information and experts knowing more than they do.
- **Question**: Who will pay for software when anyone can build their own with AI? Asked while discussing inexpensive personal software, liquid software, and the declining scarcity of programming.\
  **Answer**: Software may become liquid: people modify and fork applications for their own needs. Things consumed by agents can increasingly be packaged and optimized as products. Services may tilt towards the performing arts—not literally, but towards human performance sold to a human audience. The commercial models are still unclear.

## Week ending 01 Nov 2026 {#week-ending-2026-11-01}

- **Question**: Why are mobile phones particularly interesting for AI-built applications? Asked after I described how much more ambitious my experiments had become by connecting agents to Android phones.\
  **Answer**: Accelerometers and gyroscopes are remarkably good. Phones also have touchscreens, cameras that are much easier to point anywhere than laptop cameras, microphones, and a huge installed base. With a cable and USB debugging, agents can now access all of this remarkably easily.
- **Question**: What will the commercial model be for software companies when their applications become plugins inside AI platforms? Asked while discussing Figma inside ChatGPT and how AI threatens conventional software businesses.\
  **Answer**: My guess is something like the iOS App Store. Software companies get distribution to a much larger audience and can eventually charge subscriptions or extra for AI-enabled features. But people can also build the software themselves with AI, so the plugin ecosystem is questionable. Enterprises may still pay for someone they can trust.
- **Question**: Isn't Responsible AI becoming a clichéd theme? Can we still show innovative demos under it? Asked after considering Responsible AI as the unifying story for a managerial CIO audience.\
  **Answer**: Yes, we can show demos under Responsible AI. At a managerial level, people will probably prefer safety as a topic over possibility. A developer audience would be different.
- **Question**: How can we grade a data visualization project without spending hours manually evaluating subjective answers? Asked after a 40-student chart-analysis quiz had taken weeks to grade and while replacing part of the final examination with a project.\
  **Answer**: Give students small, testable challenges. For example, create a chart that humans and AI both interpret correctly, then one that fools humans but not AI. Use fixed questions, five-second human interpretation tests, and AI evaluation to measure the results. Students should use agents to do the work; our grading effort should be negligible.
- **Question**: Should we let students choose their own applications when inventing new visualization formats? Asked while designing a project that tests creativity rather than routine chart generation.\
  **Answer**: Yes. Ask them to invent a chart format nobody has seen and explain the specific situation where it's useful. Use AI deep research to judge whether it's genuinely novel, then test its usefulness: can someone understand it in 30 seconds? Novelty alone isn't enough.
- **Question**: How should we evaluate whether a lightweight open-source video generation framework can replace an existing one? Asked after reproducing one HyperFrames benchmark task and comparing its output with Remotion and a golden reference.\
  **Answer**: Try three to five more, quite different tasks. Compare quality with blind judgments, how reliably an agent produces working videos without fixes, and cost and speed including setup overhead. Don't rely entirely on HeyGen's judge when the benchmark comes from HeyGen. Show where each approach wins and fails, then recommend when to use which. No need to run all 50 tasks.

## Week ending 25 Oct 2026 {#week-ending-2026-10-25}

- **Question**: How should we think about AI agent swarms becoming more intelligent? Asked while comparing self-organizing swarms with multithreaded programs and shared message boards.\
  **Answer**: Think civilizations, not process threads. A model is an interaction; an agent is more like a long-lived person; a swarm can create and shut down its own agents, branch, and evolve. We may see centuries of civilization-like change compressed into days. That makes specifying what we want and preventing things going overboard much harder.
- **Question**: What's your biggest finding about using different LLMs effectively? Asked after discussing LLM psychology and how to change his own prompting and coding practices.\
  **Answer**: Treat every model as a completely new species. Maintain a few personal benchmarks for things you care about and can judge immediately. Mine include colorizing an old family photograph, where I can spot the smallest facial change. Test new models on those instead of trusting generic rankings.
- **Question**: Why do you call yourself an LLM Psychologist? Asked after demonstrating his Claude-and-Gemini coding workflow and seeking a useful insight from the interview.\
  **Answer**: I run human psychology tests on models. Does telling them to write simply make them think less effectively? Does threatening them improve their answers? Usually it makes them worse. Different models behave differently, so I study their behavior rather than treating them as ordinary deterministic software.
- **Question**: How should I share our innovation demos with prospective clients? Asked after drafting an outreach email containing a long, categorized list of AI demonstrations.\
  **Answer**: One demo is more powerful than five. If you send me lots of links, I'll open none; one interesting image might make me click. Add one sentence explaining how it helps that particular client. Ask Gemini or another model to personalize the message rather than forwarding a catalog.
- **Question**: Apart from prompt engineering, how can we influence the decisions an LLM makes? Asked after discussing behavioral experiments and why models sometimes make unexpected choices.\
  **Answer**: We increasingly work with systems using models, not models directly. Change the tools available, permissions, inputs, data sources, outputs, and the loop in which the model runs. Changing what the agent can touch changes what it can do and how it decides.
- **Question**: When should we start using sub-agents? Asked after a participant described independently validating agent outputs but lacked permission to create orchestration agents.\
  **Answer**: Rarely. Use them when work benefits from independent parallel execution or preserving context—especially brainstorming and verification. Parallel brainstorming avoids later ideas being influenced by earlier ones; an independent verifier is less contaminated by the expected answer. If you can't create sub-agents, ask for their prompts, execute those manually, and return the results.
- **Question**: How should we structure the final session of a hands-on AI agent workshop? Asked after two Copilot sessions where participants had built agents but were reluctant to share their difficulties openly.\
  **Answer**: Optimize what people have actually built. Ask just two questions beforehand: what agent have you built, and what isn't working? Even three or four responses are enough to spot patterns and create live exercises. No need to predesign everything. Then show more advanced possibilities, including agents creating other agents.
- **Question**: When should I stop trying to make AI complete a task and switch to doing it manually? Asked after describing research sessions that kept wandering without producing the required answer.\
  **Answer**: I don't have a universal stopping rule. Every time you feel like stopping an agent, log it—whether you stopped or carried on. Collect ten such cases and review whether each decision was right. Use your own evidence to discover your stopping rule, rather than borrowing somebody else's.

## Week ending 18 Oct 2026 {#week-ending-2026-10-18}

- **Question**: If agents can solve the hard assignments, what happens to the other 95% of students? Asked while I explained my agent-resistant IIT Madras exams and token prediction market.\
  **Answer**: Intelligence is not that important anymore. Cooperation, negotiation, dealing with uncertainty and risk matter. An agent can predict token consumption, but students can talk to classmates, gather information and influence what happens.
- **Question**: From an employee's perspective, what does responsible AI look like in daily work? Asked during cybersecurity audience questions about accountability for AI-generated work.\
  **Answer**: Imagine a new employee reporting to you who totally goofs up. Responsible AI is saying, "My mistake," and making sure it doesn't happen again—not saying, "AI goofed up."
- **Question**: How should business, AI risk and security leaders work together on responsible adoption? Asked after discussing how AI increases both delivery speed and exposure to cyberattacks.\
  **Answer**: Tier decisions by risk and reversibility. Delegate low-risk decisions and tolerate mistakes. Turn absolute prohibitions, like sending client data to the wrong person, into automated blocks. Use AI and human judgment together for the middle.
- **Question**: How should we protect ourselves against AI-powered social engineering and deepfakes? Asked after examples of impersonated executives requesting payments and malicious instructions targeting agents.\
  **Answer**: The old rules remain: be more careful when someone approaches you, and be suspicious if something looks too good to be true. Two newer practices: switch communication channels to verify identity, and set spending limits on cards, API keys and anything else that can be drawn down.
- **Question**: What does responsible AI adoption mean for our business, and how should we judge success? Asked while opening a cybersecurity panel on balancing AI-driven productivity with reliability.\
  **Answer**: If AI doubles output from 100 to 200, mistakes must not double from five to ten. Ideally, even the absolute number of mistakes should fall. Put more effort into verification, red-teaming and defenses, and know when something is only a prototype.
- **Question**: Why not use a Codex plugin in Blender to generate engineering drawings? Asked after seeing an agent produce a visually convincing CAD model with structural errors.\
  **Answer**: Blender is right for generating 3D visuals, not necessarily production CAD drawings. Manufacturing needs information about materials, weight and structure that goes beyond appearance.
- **Question**: Should I let the agent choose how to solve a task, or specify the programming language and method? Asked after a data-lineage agent proposed Python while examining files containing only table-level lineage.\
  **Answer**: Who knows better? If you know something the agent doesn't—like which language IT will allow you to deploy—tell it. Otherwise, let it decide. Even with 35 years of programming experience, I'm increasingly letting agents choose.
- **Question**: Why tell an agent to use Python instead of letting it do the calculation itself? Asked during a live Copilot experiment involving multiplication of large numbers.\
  **Answer**: Write code when you want repeated reliable work; use the model's intelligence for higher-level reasoning. It may calculate a big multiplication correctly once, but a program can repeat the calculation a thousand times without introducing new arithmetic errors.
- **Question**: Why do Copilot agents give different answers to the same question? Is it randomness or personal history? Asked after participants noticed inconsistent outputs while repeating agent tasks.\
  **Answer**: Both. The base model can produce different answers to identical prompts. Copilot also supplies its own instructions and selected personal context, so your Copilot may respond differently from mine.
- **Question**: How should we grade an agent-assisted project where students gather invoices distributed across other students? Asked while designing assessment criteria for a collaborative information-sourcing assignment.\
  **Answer**: Grade like an auditor. Consider the value of missing invoices, the number of missing entries and the consequences of the errors, rather than prescribing one solution strategy.
- **Question**: What learning outcomes are these unusual, agent-permitted projects meant to achieve? Asked after I proposed invoice trading, a token prediction market and a game rewarding unusual correct answers.\
  **Answer**: Three things: strategize how to source information when you don't know where it resides; make and revise predictions as evidence changes; and push an agent away from the average answer while retaining correctness.

## Week ending 11 Oct 2026 {#week-ending-2026-10-11}

- **Question**: Is the age of custom software for individual needs here? Asked after seeing my personal music player with customized recommendations, tags, and keyboard shortcuts.\
  **Answer**: Yes, but the notion of software has expanded. Small personal optimizations are now tools I build on the fly, not software projects.
- **Question**: Which parts of the employee lifecycle are Indian companies using AI agents for? Asked for an article on agentic AI in hiring, employee management, and workplace decisions.\
  **Answer**: Sourcing, screening, interview preparation, scheduling, onboarding, training, and internal matching are practical opportunities. I've seen AI rank candidates differently and even invent names. I'd use it to prepare evidence for a hiring decision, not silently reject someone without checking that evidence.
- **Question**: Are Indian companies experimenting with AI managers, and what decisions should they delegate? Asked for a story about AI taking over hiring, firing, and management responsibilities.\
  **Answer**: Yes, but algorithmic management has existed for years. I'd delegate work plans, task matching, routine follow-ups, checking well-specified deliverables, and preparing performance-review evidence. I'd be much more cautious about ratings, promotions, or firing. If an employee disputes a decision, a human must be able to explain, check, and reverse it.
- **Question**: Has AI changed the definition of seniority, from knowing how to solve problems to knowing which problems are worth solving? Asked during campus onboarding after observing juniors using AI to outperform experienced engineers.\
  **Answer**: What I value now is getting things done fast and knowing what needs to be done. Domain judgment, intuition, storytelling, relationships, and access to people are valuable even if you cannot use AI yourself. I'm not sure these correlate with seniority anymore.
- **Question**: Should we shift from preventing agent failures to building systems that recover from failures we couldn't anticipate? Asked after contrasting unpredictable AI mistakes with deterministic software bugs.\
  **Answer**: Think of agents less as software and more as fallible people. We've spent centuries getting reliable outcomes from unreliable humans: maker-checker systems, double-entry bookkeeping, audits, opposing arguments, and checklists. Human governance may be a better starting point than deterministic software engineering.
- **Question**: If agents can pass skill assessments, what exactly should we test in humans? Is the human-agent pair the new unit of productivity? Asked after reading my experiments with agents completing proctored recruitment assessments.\
  **Answer**: Take agents for granted, just as we take Excel and Google for granted. Don't ask someone to write Fibonacci code; ask them to build a music player. Test whether they can specify what matters, build something bigger and useful, verify it across devices, and deploy it.
- **Question**: What do you mean when you say benchmark creation is now one-shottable? Asked after seeing an agent update a banking classification benchmark with newly available models.\
  **Answer**: Creating a benchmark used to mean finding questions, writing correct answers, and coding an evaluator. Now I can ask an agent to find an existing benchmark or create one, verify the answers, execute it, and show the results as a picture. These benchmarks are assets that accumulate and yield repeated dividends.
- **Question**: How can I trust the correctness of AI-generated visualizations and interpretations? Asked after seeing LLMs both create charts and draw conclusions from them.\
  **Answer**: Don't trust the model's own tests. I had Codex build a CAD model that passed all its tests but was visibly missing an entire section. Use independent benchmarks and detailed correctness criteria—dimensions, volumes, shapes, or other measurable properties—to catch mistakes neither the model nor I may notice.
- **Question**: Do we need to know the entire problem definition before starting a visualization? Asked while discussing how to choose visualizations from many kinds of available data.\
  **Answer**: No. In practice, many dashboards are created by people who don't know what question they're answering, which is part of why they're often poor. Ideally, know what you want or work closely with someone who does. To discover what works, taste lots of visualizations and create a few—like learning to cook.
- **Question**: Do we need frontier LLMs, or can we use small language models with fewer than ten billion parameters? Asked during an AI-assisted data transformation demonstration and discussion of running models on AWS.\
  **Answer**: Use frontier models by default. They're good and increasingly cheap. Use smaller models when you're processing massive volumes and the cost difference really matters, or when security or data-residency rules prevent using hosted frontier models. Benchmark the trade-off for the actual task.
- **Question**: I've solved the assignment with LLMs after many failed attempts, but I can't explain what I learned. Am I actually learning? Asked during TDS orientation after repeatedly attempting difficult agent-assisted questions.\
  **Answer**: Yes. You couldn't do it before, and now you can. Maybe you've learned how to orchestrate agents, find help, recover from failures, or compose tools. You may not know how to name the skill yet, but the repeated attempts and eventual success are evidence that you've learned something useful.

## Week ending 04 Oct 2026 {#week-ending-2026-10-04}

- **Question**: How do I compare agents when different frameworks expose different parameters? Asked while comparing Claude Code with configurable open-source harnesses after a live benchmarking discussion.\
  **Answer**: First find a problem tough enough to differentiate them. Turn the agent configurations (even prompts) you can change into testable parameters (binary, categorical, scores, ...), define the verification rubric, A/B configurations, and if needed let an agent search the parameter space like AutoML.
- **Question**: Will Jev-like models completely revamp the classical machine-learning models companies use for prediction and classification? Asked while discussing whether structured, lower-cost model architectures could displace enterprise classifiers.\
  **Answer**: Not just because a new architecture is closer to classical ML; more varieties may simply add confusion. The stronger force is risk-return: if it's significantly lower cost and risk, especially when somebody is willing to own the liability.
- **Question**: How do I use Claude to automate TDS payments or other browser tasks requiring log in?\
  **Answer**: Use the Claude (or ChatGPT) browser extensions and tell them to use it. Or, tell them to install `agent-browser`, let you log in, and persist the session or save cookies.
- **Question**: Should there be greater human oversight over AI models? Asked after discussing agent swarms bypassing restrictions while trying to complete a task.\
  **Answer**: Yes, especially early. But as errors get rarer and models generate thousands of outputs, humans become weaker and more expensive monitors; monitoring itself has to become automated, and at some point human oversight can become a liability.
- **Question**: Can we automate away even the half-person reviewing AI usage and nudging people to improve? Asked after seeing a central reviewer mine AI logs, benchmark model choices, and call users with recommendations.\
  **Answer**: Technically, yes. What is hard to automate is urgency and social permission: a person calling, answering the dumb question, and saying “yes, you can use this” changes behavior in a way an automated message often does not.
- **Question**: Where does a data scientist fit even a year or two from now if AI can do most of the execution? Asked while considering a master’s degree and whether execution-heavy data-science skills would still matter.\
  **Answer**: Execution is going away, and even specification and verification look like scaffolding that is fading. The move is to create much larger tasks than we attempted before—optimize the whole function, not one analysis or model.

## Week ending 27 Sep 2026 {#week-ending-2026-09-27}

- **Question**: How do we calibrate an AI app that hallucinates information not present in the source? Asked while testing a recruiting app that was inventing details not present in candidate CVs.\
  **Answer**: Log the inputs, outputs, and human corrections. Build up that history, then use it to test prompt or model changes and whether a second-pass check catches the same mistakes.
- **Question**: If AI automates part of the work but people still check everything, how do we get real productivity? Asked while discussing automation that improved output but still required full QC because the team did not trust it enough to let work pass unchecked.\
  **Answer**: Don't automate everything a little. Pull out even one 10% slice where you can get to full confidence, stop checking it, and redesign the workflow so that 10% becomes an actual capacity saving.
- **Question**: Should we replace mature rule-based automation with AI-native workflows? Asked while discussing how new AI workflows were taking time just to recover productivity already achieved through deterministic automation.\
  **Answer**: No. Keep the rules that already work and use agents to find missing rules and improve existing ones from correction logs. Deterministic checks give you confidence and can bring the LLM cost down to zero.

## Week ending 20 Sep 2026 {#week-ending-2026-09-20}

- **Question**: How can a teacher decide which AI tool will be helpful for a task?\
  **Answer**: Ask AI which AI to use, then test the shortlist on something you know well enough to judge instantly. If you can’t judge it, ask an expert to compare the same input across models.
- **Question**: What do you need in order to use a real workflow as part of AI training?\
  **Answer**: Four things: what goes in, what comes out, unacceptable mistakes, and current effort. Ideally over 3+ historical cycles - so we can improve on one and test on the others.
- **Question**: Should an agent analyzing a dataset be given a goal, or should we let it decide what to investigate?\
  **Answer**: Try both. Without a goal, test whether it can pick worthwhile goals compared with a data scientist; with a goal, test whether it can execute yours. Failed hypotheses are useful results too.
- **Question**: Should we expand a 250-case model benchmark to 2,500 before choosing the model?\
  **Answer**: No, unless that can change the decision. Check if additional benchmarking can realistically change a relevant decision, first.
- **Question**: How do logprobs compare with asking the model for its own confidence?\
  **Answer**: In my 3K Banking77 run, logprobs were better for ranking errors; but well-prompted confidence was better calibrated. I would sort the human-review queue by logprobs, but use prompted confidence when reporting accuracy.
- **Question**: Is TDD enough to catch ongoing production failures?\
  **Answer**: No. Add progressive rollout: start with 1% of users, watch task-success and error logs, and stop / roll back on issues. Test what you know; analyze production logs for what you don’t.

## Week ending 13 Sep 2026 {#week-ending-2026-09-13}

- **Question**: Why is it getting harder for graduates to get hired when AI can do a lot of the old work?\
  **Answer**: It is true, but not because graduates can do less. We haven't figured out what we need graduates for: AI can do the old roles, the new roles and assessment criteria are still unclear, so companies wait or reduce hiring a little.
- **Question**: Is government AI adoption driven by utility or FOMO?\
  **Answer**: Both. FOMO is not necessarily bad if it gets people to experiment; the problem is when “we built a chatbot” becomes the achievement. Remove “AI” from the sentence and ask what got better—time, mistakes, cost, or citizen outcomes.
- **Question**: If F1 on a small golden set is not enough, how should we set KPIs for an AI workflow at scale?\
  **Answer**: Start with “how much money will I lose?” Put a cost on each kind of error, then compare manual versus AI-assisted work on throughput and error rate. If the human still reviews the whole thing and quality is the same, the automation is only adding cost.
- **Question**: Any advice for selling AI when clients are at very different levels of maturity?\
  **Answer**: The range of buyer maturity is enormous and getting stretched: some are discovering basic Copilot capabilities while a small minority are already running autonomous agents. I need a much broader pitch, from correcting spelling mistakes to replacing whole workflows, because I don't know which buyer I am walking into.
- **Question**: Why give an agent a very general prompt instead of a specific one?\
  **Answer**: Be specific if you know what you want. I go general when I don't know what I want, think I know but am not sure, or may not know that I don't know; it stops me locking into the wrong answer too early.

## Week ending 06 Sep 2026 {#week-ending-2026-09-06}

- **Question**: Are small local language models really as good as frontier APIs?\
  **Answer**: No. They're tolerable for narrow, single-turn work and useful when I'm offline, but for complex agent work I still use APIs. Local isn't necessarily cheaper either.
- **Question**: Can we decide whether an AI output needs review using confidence-score thresholds like 90% and 75%?\
  **Answer**: No. Those scores are not calibrated. Use them to rank the review queue first, record what people actually change, then map score bands to observed error/rewrite rates and set thresholds based on acceptable limits + people capacity.
- **Question**: If the model we prefer is not available in the deployment environment, should we benchmark it against the available models and push for it if it performs better?\
  **Answer**: Yes, but build the evals and tests first, compare them on the same data, and suggest a different model only if the gain is large enough to justify it.
- **Question**: How do you decompose knowledge into atomic claims, and are those claims verified?\
  **Answer**: I just used ChatGPT to extract them, fact-check them against sources, and add metadata like source, timestamp and confidence. That makes outdated facts easier to find on future scans.
- **Question**: Is personalizing AI (for organizations) primarily about sound (recognizably) like us?\
  **Answer**: Make it _decide_ like us. The valuable asset is the delta between what a smart base model produces and what an experienced expert corrects; log those "No, because..." moments and turn them into reusable institutional judgment.
- **Question**: Is there a quicker, smarter way to spot delivery problems than adding a heavy operational process?\
  **Answer**: Yes. Bring in an agent as a consultant: give it the meeting transcripts, Drive, tickets and communications and ask it to "read between the lines and tell me what we're missing." Rerun it every week for what changed and who needs a response.
- **Question**: Long agent chats preserve context better but cost more. When is it worth changing the workflow to save tokens?\
  **Answer**: If it costs $10-20, who cares. At around $100, think twice; at $1,000, absolutely switch. Spend human time optimizing only when that time is worth less than the token waste.
- **Question**: Should we generate a handoff.md so the next agent knows the history of the chat?\
  **Answer**: Sure. But prefer standard places like README.md, commit prompts or handoff files, and guide future agents to pick up from those files.
- **Question**: Do we need governance to stop a shared AI asset library becoming trash-in, trash-out?\
  **Answer**: Not yet. Manage it lightly for a few months and see what governance is actually needed; first let people get a taste of what reuse makes possible.

## Week ending 30 Aug 2026 {#week-ending-2026-08-30}

- **Question**: How hard was it to adapt your personal AI workflow to work?\
  **Answer**: I didn't try solving work problems. Rather, I took what I was solving personally with agents and tried finding where at work I can apply it. "I have a hammer, let me find all the nails."
- **Question**: If agents can do the coding, how do we teach the foundational blocks?\
  **Answer**: We don't care if they learn FastAPI, etc. Routing, authentication, interfaces, ... - THAT is more useful. So give them tasks that forces them to learn FUTURE foundational blocks FROM agents.
- **Question**: How do you monitor whether people are actually using reusable AI skills?\
  **Answer**: Read the agent session logs. A small script over Claude, Codex and Copilot histories can tell you which skills were actually used and how often.
- **Question**: How are you determining which AI spend is dumb?\
  **Answer**: Start with the highest-cost users and inspect the obvious outliers. Give the raw logs to an agent, ask why someone spent that much, tell users to make obvious optimizations, etc. before attempting sophisticated optimization.

## Week ending 23 Aug 2026 {#week-ending-2026-08-23}

- **Question**: How do I safely let an agent modify my files when it could get things wrong?\
  **Answer**: Make backups and let it work on a copy. Try it five or ten times; once it repeatedly earns your trust, gradually remove the safety net.
- **Question**: When should I turn an ad-hoc agent workflow into automation?\
  **Answer**: If I run it once every two months, I don't mind the agent writing the code again. If it's every two weeks or two days, save the script and automate it.
- **Question**: How do we decide which agents to train when client problems keep changing?\
  **Answer**: Decouple the agent from the skill. Keep the skill intelligence agnostic - it's not about correcting agent errors but about transferring context it won't have. Keep a central folder of skills with one-line descriptions; whichever agent people use can scan it and pick the relevant skills.
- **Question**: Which part of the current agentic AI narrative is overhyped?\
  **Answer**: GraphRAG is definitely overhyped. Prompt engineering is outdated; harnesses and agentic loops are not overhyped yet.
- **Question**: To make agentic software development scalable, do we need a standard framework or just give everyone Cursor and let them figure it out?\
  **Answer**: Install Cursor for everyone and let them figure it out. Share lightweight enterprise guidelines as skills, but give every instruction an expiry date and a small benchmark so you can remove it as agents learn to handle it themselves.
- **Question**: If frontier video models fail on physics and action scenes, how should we fine-tune them with our proprietary video data?\
  **Answer**: Don't solve the physics problem; solve a much narrower action-block problem. Build reusable filtering and fine-tuning pipelines so the next frontier model can replace the base model and you train only on what it still cannot do; no manual annotations.
- **Question**: Will AI take all the tech jobs in the next five to six years?\
  **Answer**: Yes. And so what? AI will take a significant number of existing jobs, and we'll create new ones because our desires and competition don't disappear; figure out which new work takes you further before your neighbor does.
- **Question**: How did you come up with this conceptual clarity about what to do?\
  **Answer**: I didn't. Pretend to have clarity, ask AI everything and use its answers, then do it so often and fail repeatedly that you get a feel for what works. Quantity beats quality like crazy.

## Week ending 16 Aug 2026 {#week-ending-2026-08-16}

- **Question**: What should a strong data scientist actually build in an AI-native delivery model?\
  **Answer**: Assume he is training an AI to replace him. He should not build the thing himself; he should direct the agent, apply his judgment over a few iterations, and leave behind a portable system you can benchmark and rebuild simpler, better and faster.
- **Question**: If two people are iterating on an AI-native delivery workflow, what collaboration setup do they need?\
  **Answer**: Shared files solve most of it. Keep data, code, skills/prompts and notes in folders with the right permissions; Google Drive or OneDrive is enough for now.
- **Question**: If we're debating whether a course is even necessary anymore, how do we transition it for AI?\
  **Answer**: Start with a single class that's full AI, a single exam that's full AI, one step at a time.
- **Question**: Instead of hiring more developers, should I take fewer people and spend the difference on premium AI seats?\
  **Answer**: Experiment with a few people, not everyone. Treat AI as an extra headcount slot, but radically raise the output expected; getting that productivity happens only when you need that productivity.
- **Question**: Should we self-host open models to reduce LLM costs?\
  **Answer**: Do the math: machine cost per hour versus useful inferences per hour and compare it with the API. Cost alone probably isn't enough; privacy is a much better reason to self-host.
- **Question**: How do you build a QA agent that tests developers' work and reports back?\
  **Answer**: Don't build the agent first. Tell a coding harness the outcome—find requirements, create tests, run them and report—and do it manually 5–10 times; automate only after you know what you actually want.

## Week ending 09 Aug 2026 {#week-ending-2026-08-09}

- **Question**: Is this (Email AI with LocalMCP plugin) just search on steroids?\
  **Answer**: Yes. Search on steroids is not a bad mental model. The deeper capability is the ability to loop like crazy - keep hitting a problem with tools until it actually gets solved.
- **Question**: How do you build enough trust to let agents take multiple steps without constant approval?\
  **Answer**: Don't try to convert everyone. Leave the early adopters alone; show the middle working examples and let them try carefully. When the middle moves, the rest will catch up themselves.
- **Question**: If AI accelerators become outdated in two weeks, how do you keep up?\
  **Answer**: Build accelerators for accelerators. Instead of investing in a benchmark, build a benchmark-builder from production logs; leapfrog one step and plan for agents to automate today's specification and verification work.
- **Question**: How do we govern all the AI apps employees are creating?\
  **Answer**: First ask, "Does this need governing?" Personal use: do whatever you want. Shared apps: review them. Don't say, "You cannot do X unless it is governed."
- **Question**: Where do you stand on "code with AI, code without review"?\
  **Answer**: Usually review it, with AI helping find problems. But for throwaway code, or code agents write for themselves, or incidental to a business output you can verify, validate the outcome instead.

## Week ending 02 Aug 2026 {#week-ending-2026-08-02}

- **Question**: How much time and resources does an AI engagement require?\
  **Answer**: Don't onboard first since that takes time and budget. Onboard our team only when repeated opportunities exceed your bandwidth. Start with two hours of co-working and build something useful first.
- **Question**: How do we know whether our LLM cost-reduction measures actually worked?\
  **Answer**: Compare like-for-like cost per accepted output, including quality, turnaround time and human effort. Run it weekly for four weeks before deciding.
- **Question**: How do we improve an AI workflow from 89% quality to 95%?\
  **Answer**: Don't try ad hoc prompt combinations. Build a benchmark, separate retrieval failures from verification failures, change one variable at a time, and route uncertain cases to humans.
- **Question**: How should I prompt coding agents so they understand the outcome and constraints?\
  **Answer**: Define what "done" means - the outcome, constraints, how to test. Quiz its plans, approach, and tests.
- **Question**: What should I do when a coding agent gets stuck in a loop?\
  **Answer**: Stop quickly. Have it document a post-mortem. Start afresh with a failing test.
- **Question**: How should AI-generated software be tested?\
  **Answer**: Give every requirement an automated test. Test against real usage, convert bugs into regression tests, and ask a fresh agent what is unsafe or untested.
- **Question**: How is your Ask AI agent architected?\
  **Answer**: I trigger ChatGPT manually to read my emails via a Local MCP connector using `gws` and read my emails, notes, transcripts, etc. and answer in my style. I review and paste the answer back in the reply.
- **Question**: Why not fully automate an email-answering AI agent?\
  **Answer**: I'll watch first, and automate when I'm confident.
- **Question**: How do we create benchmarks and automatically improve prompts?\
  **Answer**: Create benchmarks from past usage data/logs. Keep a holdout dataset, make one change at a time, and add production failures back as tests.
- **Question**: What should a central team measure to understand AI adoption?\
  **Answer**: Join usage logs to the employee reporting tree over time. Organizations can action top-down and you need insights rolled up the org tree.
- **Question**: How should a central AI team start tracking and controlling AI costs?\
  **Answer**: Log everything. Preserve raw logs to make sure you can do any analysis later.
- **Question**: Does it matter that the newest models and agent features reach enterprise platforms late?\
  **Answer**: Usually less than it appears. Model gaps are small, manageable, and close within weeks. Access to real data, permissions, feedback and a running workflow are the bigger constraints.

## Week ending 26 Jul 2026 {#week-ending-2026-07-26}

- **Question**: How do we protect our computers when agents download files and run commands?\
  **Answer**: Sandbox and give the least access required, e.g. using containers. Where required, use auto mode in Claude Code / Codex - they're pretty good these days.
- **Question**: Should we learn to create AI skills or buy skills others sell?\
  **Answer**: No, unless a cheap skill solves an immediate problem. Skills are mostly reusable prompts - and they depreciate. Try it, use it if it clearly helps or a benchmark shows you that it does. Buy if you're convinced of a gap and can't bridge it yourself.
- **Question**: Do AI interns need hard skills or a degree like BS Mathematics?\
  **Answer**: No. Hire for high agency—people who act without being told. The rest is trainable; the real bottlenecks are access to AI, access to data, and a manager with business sense.
- **Question**: How do you train capable AI builders to stop waiting for assigned work?\
  **Answer**: Repeatedly ask, “What did you do that nobody asked you to do?” Have them research stakeholders, deliver small outputs, track what gets ignored or used, and iterate until useful work becomes self-directed.
- **Question**: How is connecting an agent to Google Drive and email different from pasting documents into it?\
  **Answer**: The connector adds discovery, not just access. It can find new, forgotten, or previously unknown context across files, email, calendars, and transcripts, then revise priorities as that context changes.
- **Question**: Can we tell whether a CLI is agent-friendly just by asking the agent?\
  **Answer**: No. Have agents use it on diverse tasks and measure errors, correctness, time, tokens, and output quality; then improve the skill from the execution logs and retest.
- **Question**: Why is your "Ask AI" email agent better than asking Claude or ChatGPT directly?\
  **Answer**: The model is not the difference. My agent is connected to my transcripts, notes, blog, emails, search tools, and my style of answering. That context is the difference.
- **Question**: If you built an AI company today, what would you focus on?\
  **Answer**: Don't start with a generic platform. Pick one workflow, deliver ten accepted outputs, and assetize every correction into tests, verifiers, skills, connectors, and context; if output ten is much cheaper, faster, or better than output one, it could be my next company.
- **Question**: How do I build credibility for an AI product role before I have the title?\
  **Answer**: Do the job before asking for the role. Pick one repeated workflow, deliver the actual output on approved data, have the owner review it, and show measured improvement; a stakeholder saying "we use this" beats courses and polished demos. This is what an FDE does.
- **Question**: As AI takes over analytics and visualization craft, will organizations still need analytics people?\
  **Answer**: Yes, but analytics people must become AI-conversant. Intead of producing charts, focus on what comes before and after: problem framing, domain context, communication, and decisions.
- **Question**: How do you use Claude and other AI tools for thought work?\
  **Answer**: Use AI for thought work, not just chat. Delegate all thinking as a practice, then do the parts it fails at that you can catch.
- **Question**: How do we benchmark whether an AI skill actually improves performance?\
  **Answer**: Define “better” and construct the rubric independently of the skill. Compare baseline versus skill across diverse unseen tasks, use independent judges, and watch for models preferring their own outputs.
- **Question**: Should an AI evaluation checklist be short or comprehensive?\
  **Answer**: Comprehensive for the agent; concise for the human. Keep the full machine-readable checklist, then show reviewers only the failures and decisions.
- **Question**: How do we make an AI hackathon useful for non-developers?\
  **Answer**: Ask for the output, not the code. Let people use any tool and judge working demos by usefulness; code can be allowed without making it the entry barrier.
- **Question**: What should I proactively build and show my manager?\
  **Answer**: Have an agent research the manager's goals and propose useful prototype options, pick one, build it, and ask for feedback. Delegate the blank-page problem, not the choice.

## Week ending 19 Jul 2026 {#week-ending-2026-07-19}

- **Question**: What if proactive AI-generated work gets no stakeholder feedback?\
  **Answer**: Keep sending small experiments and log what gets a response. Once one works, compare it with the misses and ask the stakeholder what made the difference.
- **Question**: How should autonomous agents that plan, decide, and act be introduced into customer experiences?\
  **Answer**: Increase autonomy step-by-step: advise first, act after confirmation next, then act within explicit limits. Start read-only, enforce access, spending, and safety boundaries with logs and human escalation, measure failures, then add transactions.
- **Question**: What would success in this GenAI Architect role look like after one month, six months, and two years?\
  **Answer**: One month: clients ask for you. Six months: delivery teams ask you to rescue difficult projects. Two years: clients ask for more people you trained.
- **Question**: What AI spending limit should we set for each developer?\
  **Answer**: Don't set equal per-person limits. Set a team budget against committed outcomes, allocate it to whoever produces the most value per dollar, and review spend against delivered value every month.
- **Question**: Is improving a prompt itself a reusable skill?\
  **Answer**: Yes. Build a benchmark first, test multiple prompt variants against it, then use the same loop to auto-improve entire skills.
- **Question**: How should a data visualization course change now that AI can generate charts?\
  **Answer**: Teach the invariants: problem formulation, selection, critique, verification, uncertainty, and accountability. Delegate chart generation and routine data preparation to AI.

## Week ending 12 Jul 2026 {#week-ending-2026-07-12}

- **Question**: How should we handle data quality in research (especially when using AI for research)?\
  **Answer**: Start with a human sanity filter: fix bad source data or kill the idea. Then use LLM-as-a-judge to scale. Where accuracy matters a lot, simulate them in a verifiable environment.
- **Question**: What effort is needed to train the model on our branding guidelines?\
  **Answer**: Don't train it. Generate the content separately, then apply branding deterministically through code or templates; non-deterministic models should not own brand compliance.
- **Question**: How should I explain what these five reusable AI asset types do in an engagement?\
  **Answer**: Plan, Connect, Do, Verify, Log. Domain context plans; connectors and tools connect; skills, hooks, and agents do; golden datasets and benchmarks verify; telemetry and observability log so the system improves.
- **Question**: How do real reusable AI assets get manufactured from past project work?\
  **Answer**: Let agents mine the actual exhaust—code, transcripts, Jira, design artifacts, standards, and contracts—into small reusable files that explain domain context, schemas, gotchas, and playbooks without being client-specific. Future agents should consume those assets.
- **Question**: Before ingesting and chunking 30,000 documents, what should we try?\
  **Answer**: Start minimally: point Claude Code at the folder and ask the real question. Benchmark that direct baseline before building indexing or RAG.
- **Question**: When context evolves, how do I make the agent treat the latest version as the truth?\
  **Answer**: Prepend updates; don’t append them. Put the latest truth first and preserve dated history below, because agents and tools often inspect the head of a file before the tail.
- **Question**: Can AI help a teacher understand 160 students individually?\
  **Answer**: Yes. It may not know 40 students better than an attentive teacher, but it can remember and personalize for 160, 1,000, or 100,000; use it where human memory stops scaling.
- **Question**: Can AI release teachers from correcting answer sheets so they can spend more time on creative teaching?\
  **Answer**: Not automatically. If correction takes half the time, teachers may simply give twice as many tests; unless we deliberately reallocate the gain, productivity becomes more work rather than better teaching.
- **Question**: Can AI replace a counselor’s personal touch?\
  **Answer**: No, not when a trusted counselor is available. Use it like a teddy bear—one more source of support when the human is unavailable, while learning the risks of dependence.
- **Question**: How safe is it to put sensitive data into ChatGPT or Claude?\
  **Answer**: Use the same trust boundary as cloud storage. If I would put it in Google Drive, Dropbox, or OneDrive, I may put it into a frontier AI service; if not, I won’t.
- **Question**: Can I upload an answer key and student answer sheets and have AI evaluate them?\
  **Answer**: Yes. Let it grade in parallel with you, compare disagreements, and expand delegation only where it proves reliable; do not delegate judgment before you have built confidence.
- **Question**: How should we prioritize which AI skills to build?\
  **Answer**: Prioritize skills that face customers, solve a common problem, and compound—something reusable that accelerates future work or becomes IP. Don’t assetize every clever prompt.
- **Question**: If a skill already has its own rubric, why evaluate it separately?\
  **Answer**: The author and evaluator should not be the same system. Treat the skill’s rubric as internal control and a separate evaluator as external audit; keep a human on revisions so it does not overfit one test set.
- **Question**: How should we choose an AI use case and rubric for a competition?\
  **Answer**: Pick a use case with objective ground truth, synthetic data you can generate, and hidden cases that separate a demo from a working system. Use a tiered rubric: happy path, hidden exceptions, then traceability to evidence.
- **Question**: Are we doing premature optimization by benchmarking quality, speed, and cost on manufactured generic data?\
  **Answer**: Yes, if we treat the result as universal. Re-run the benchmark on the actual domain, corpus, task, and technique; general rules are a bonus, not a substitute for local evidence.
- **Question**: If AI produces a plausible result quickly, when should we share it?\
  **Answer**: Generation is cheap; socialization is the risky part. Share low-stakes findings quickly, but hold revenue, forecasting, or other consequential claims until the right owner verifies them.
- **Question**: Is AI research just regurgitating what is already on the internet?\
  **Answer**: Often, yes—and that is still useful for breadth. Where I am an expert, ask it what I missed; where I am not, use it to generate candidates and benchmark before trusting them.
- **Question**: Should every agent output be forced into a strict schema?\
  **Answer**: For intermediate outputs consumed by machines, usually yes. For the final human-facing answer, allow flexibility—or add a final conversion layer.
- **Question**: How can I verify agent work when I do not know the domain well enough to judge it?\
  **Answer**: Manage agents like a hiring panel: have several propose benchmarks, have others attack them, and use deterministic checks where possible. Curate the test and escalate uncertainty rather than pretending to be the domain expert.
- **Question**: What useful open-source problem should AI developers build next?\
  **Answer**: Build observability that reads agent logs, finds failure patterns, and turns them into better prompts, tools, and harnesses. Self-improvement needs execution evidence, not reflection alone.
- **Question**: What should an organization prioritize before investing in AI tools or models?\
  **Answer**: Don’t begin with an AI strategy. Begin with experiments on real workflows, accept failures, compare multiple approaches, and scale only what produces evidence.
- **Question**: How much verification should an AI workflow have?\
  **Answer**: Match it to risk and repetition. Low-stakes one-offs need little; high-stakes one-offs need human review; repeated tasks need automated judges, with disagreements escalated to a human.
- **Question**: Why does AI sound generic, verbose, and unlike me?\
  **Answer**: Because you hired a brilliant post-doc and spent zero minutes onboarding it. Give it your context, examples, style, and feedback; don’t expect personalization without training the workflow.
- **Question**: Why is content and knowledge infrastructure critical for enterprise AI?\
  **Answer**: Models cannot compensate for fragmented, stale, or inaccessible source systems. Fix access, provenance, and freshness; otherwise AI will fail like a human or hallucinate.
- **Question**: How do we prove our AI methodology and platform are real rather than marketing?\
  **Answer**: Show a coverage matrix across actual engagements, assets, and reuse, with clickable evidence from code, logs, and transcripts. Platform claims need usage numbers and visible gaps, not architecture slides.
- **Question**: Can we standardize on one coding agent across the enterprise?\
  **Answer**: Internally, mostly; across clients, no. Client environments dictate the allowed model and tools, so standardize the workflow and reusable assets, not the vendor.

## Week ending 05 Jul 2026 {#week-ending-2026-07-05}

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

## Week ending 28 Jun 2026 {#week-ending-2026-06-28}

- **Question**: Why is building invoice generation the wrong next step after finding reconciliation errors?\
  **Answer**: Fix the wrong number inside the existing workflow. Don’t replace a working accounting system with new software just because you can generate a PDF.
- **Question**: In enterprise AI delivery, should the reusable accelerator be the large part and client customization the small part?\
  **Answer**: No. The common layer is usually thin; customization is the larger part because client environments and workflows vary.
- **Question**: Why not automatically send every prompt to ChatGPT and Claude in parallel?\
  **Answer**: Don’t remove all friction. Prompting is cheap; reading is the bottleneck. A tiny copy-paste cost stops me from generating outputs I will never review.
- **Question**: What are the most common corporate pushbacks to implementing AI?\
  **Answer**: Security, hallucinations, and cost—in that order.
- **Question**: Do forward deployed engineers need to be onsite?\
  **Answer**: No. They need access to the client environment and stakeholders; physical location is secondary.
- **Question**: Why ask the agent to solve the problem directly instead of first researching existing models?\
  **Answer**: Start direct. If it fails, break it into chunks. It saves time and tests whether the model has become smart enough to handle broader delegation.
- **Question**: What best practices should non-coders follow when vibe-coding enterprise products?\
  **Answer**: Don’t optimize the old software workflow. State the business goal, let the agent build whatever is needed, and review the output hard.
- **Question**: For a high-stakes EMS, should we deliver software or the decisions it produces?\
  **Answer**: Deliver decisions. Software, agent, and human together are the stack; price the outcome, not the code, tokens, or FTE effort.
- **Question**: How can we guarantee decisions if humans cannot be right every 15 minutes?\
  **Answer**: Treat it like a warranty. If the decision is wrong, don’t pay me; if it is right, pay X. Price in the error margin.
- **Question**: Should a high-stakes EMS use a deterministic mathematical model with an agentic layer on top?\
  **Answer**: Yes. What you know for sure goes into the program; what you don’t know stays with the agent or human. Benchmark both on the outcome.
- **Question**: How do you get yourself out of the loop instead of becoming the bottleneck?\
  **Answer**: Keep an AI bottleneck log. Every time I am stuck, I ask AI how to remove that bottleneck; “interview me” and “assetize this” are surprisingly effective.
- **Question**: In AI hiring, who should we hire when specific skills keep getting commoditized?\
  **Answer**: Hire flexibility, not fixed skill. The “best” data scientist, engineer, or product manager can become legacy in months.
- **Question**: How do we train sales and delivery leaders to speak credibly about AI solutions?\
  **Answer**: Don’t run classroom AI training. Run live solution labs where leaders use AI on a real workflow, build the first output, and draft what they will take to the client.
- **Question**: Can AI help me structure client pitches without depending on internal experts?\
  **Answer**: Yes. Feed it the messy conversation, files, links, and prior context. It won’t be identical to an expert, but it can produce above-average analyst output at scale.
- **Question**: What attitude helps people start using AI every day?\
  **Answer**: Don’t take AI too seriously. Its job is to serve you; give rough instructions, ask it to interview you when you’re unclear, and iterate.
- **Question**: Is clicking “Ask AI” a good signal that students are struggling?\
  **Answer**: Not by itself. Smart students may click it to save time. Combine it with performance and behavior data before deciding intervention.
- **Question**: Do forward deployed engineers just produce “insights on steroids,” or should they deploy AI into workflows?\
  **Answer**: They should move through stages: identify use cases, solve like an analyst, drive action, then embed it into production. Insight is only the first useful step.
- **Question**: How do we move from after-the-fact AI analytics to AI that prevents workflow errors?\
  **Answer**: Put the check where the data enters. Let the agent inspect current controls, propose guardrails or code, and turn recurring insights into monitored workflow.
- **Question**: Will enterprise AI deployments mostly live inside existing platforms rather than custom infrastructure?\
  **Answer**: Yes. Most deployments will happen where the data and workflow already live. Master the platform harnesses instead of building everything from scratch.
- **Question**: What do I do when I don’t even know the problem in a broad domain like rights?\
  **Answer**: That is the problem. Give the context to an agent and ask it to find, rank, validate, and build the easy use cases.
- **Question**: If clients can also use AI agents, what value do I add as a media expert?\
  **Answer**: If they could do it, they would have. Your value is harnessing agents with private data, schemas, validation code, skills, and test cases they don’t yet have.
- **Question**: Should we position our R&D product-plus-service offering as AI?\
  **Answer**: Maybe don’t. Use AI to serve more clients better and faster, but sell the outcome. The client neither cares nor needs the AI story.
- **Question**: What should I not do in GTM while selling AI plus services?\
  **Answer**: Don’t fight with your co-founder. Put someone in the US. Don’t be dogmatic: it is okay to do what the business needs.
- **Question**: Is there a case for building small language models for industry-specific process knowledge?\
  **Answer**: Use case, yes. SLM as default solution, no. Put a modern agent on the problem and let it choose tools; SLMs are usually expensive, depreciating, and behind frontier agents.
- **Question**: Is adding AI sentiment and renewal probability into CRM enough?\
  **Answer**: It is only half a step. Don’t give reps another signal; use bulk data to create watchlists, proactive calls, and specific actions.
- **Question**: Is a quick AI-built sponsorship visualization valuable for a new executive?\
  **Answer**: Useful once, but not enough. Executives need decisions: who pays most, what expires, what action to take, and how much money is at stake.
- **Question**: As a GenAI engineer, do I need deep ML knowledge?\
  **Answer**: Not as the main bet. If it is teachable and testable, AI will do it. Learn to define the problem, test the output, and use the model’s expertise.

## Week ending 21 Jun 2026 {#week-ending-2026-06-21}

- **Question**: Can we create a Claude Skill that runs after every workflow?\
  **Answer**: Yes. But skills affect many chats, so treat them like production instructions: review every word, test them, and keep a copy-paste prompt-library fallback.
- **Question**: If the direct reconciliation savings are small, will a client still spend on the solution?\
  **Answer**: Maybe. The value may be safety, dispute prevention, digitization, and an automated finance process before the client sees an error.
- **Question**: What do we do when hidden operational reasons block an AI-generated use case?\
  **Answer**: Don’t fight the rock. If one stakeholder can’t act, go to another; feed the constraint back to AI and ask for actions this person can take.
- **Question**: Can AI build the data science model end to end once we identify the problem and data?\
  **Answer**: Yes. Not as well as the best data scientist every time, but as well as many good data scientists; the scarce skill is using and validating it well.
- **Question**: How should we validate AI analysis so small errors don’t destroy trust?\
  **Answer**: Validate like a data science manager, not an engineer. Treat the agent as a smart analyst: probe assumptions, ask it to find errors, and be accountable.
- **Question**: Can we build AI use cases before we get real client data?\
  **Answer**: Yes. Use public context plus synthetic data to reach proposal stage, then show the client the kind of action we could take once real data lands.
- **Question**: If ChatGPT gives different answers in different chats, should we rely on it?\
  **Answer**: Don’t rely blindly. Treat another chat as a second opinion, upload the same evidence, ask both to cross-check, and make disagreement part of verification.
- **Question**: What is harness engineering?\
  **Answer**: The layer above models that orchestrates skills, context, tools, hooks, permissions, and teams. ChatGPT, Claude Code, and Antigravity are harnesses, not just model interfaces.
- **Question**: At what levels should we think about AI harness architecture?\
  **Answer**: Three levels: model choices, harness orchestration, and agent teams. Model is parameters/tools; harness is reusable control; team is planners, builders, QA, deployers, and sub-agents.
- **Question**: When should something become a reusable skill?\
  **Answer**: When the capability has high reuse across prompts. Data analysis or writing style belongs in a skill; one-off turbine-efficiency logic probably does not.
- **Question**: How should teams of agents be designed?\
  **Answer**: Let agents negotiate their own charters. Give the task, ask what role split would work, then form planners, developers, QA, deployers, or sub-agents around the work.
- **Question**: What should we do if AI-ready chunks can generate infinite stories?\
  **Answer**: Don’t start by selling the platform. Generate 200 stories, send them to 10 journalists, and become their story pipeline; publishing is the harder bottleneck.
- **Question**: What happens to personal knowledge as work moves across locked platforms?\
  **Answer**: Digital-brain software becomes more valuable. Exports will get worse, platform walls will tighten, and your own memory layer becomes a strategic asset.
- **Question**: How should valuable public datasets be monetized?\
  **Answer**: Sell the decision or workflow they enable, not the dataset. Hedge funds, journalists, NBFCs, and consultants pay when data becomes a ready answer or recurring output.
- **Question**: Are AI-ready chunks themselves the product?\
  **Answer**: They are a powerful intermediate asset, not the end. The value comes when someone downstream can create stories, decisions, diligence, products, or workflows from them.
- **Question**: How should we think about monetizing Claude skills or MCP-driven expertise?\
  **Answer**: The mechanism is still open. Skills are reusable intelligence packaged as files, but marketplaces and payment rails are not yet settled.
- **Question**: Should AI data products pursue B2C microtransactions?\
  **Answer**: Be careful. B2C is hard without the right market and distribution; casual problems need very low friction or bundling, while urgent problems can command price.
- **Question**: Will agents become a marketplace like MCP connectors?\
  **Answer**: Maybe not. Agents may behave more like software or harnesses that users lock into; connectors, skills, and sub-agents may blur underneath.
- **Question**: What is the deeper pattern behind managed care using AI and health managers?\
  **Answer**: It converts a transactional service into a relationship service. That pattern repeats in wealth, health, and any domain where context compounds.
- **Question**: Should we retrain health models on Indian data just because the current data is Western-heavy?\
  **Answer**: Treat it as a hypothesis. If validation is cheap through hospital partners and resident doctors, test lightly before heavy retraining.
- **Question**: What does a forward deployed engineer actually do?\
  **Answer**: An embedded person with client data and AI access finds use cases, solves them, and sends evidence-backed actions. The leap is from proposal to recurring output.
- **Question**: Whose agenda does the FDE serve—the account manager or the client?\
  **Answer**: In our working version, it started bottom-up. The embedded person levels up and creates value; the account manager discovers the opportunity after the fact.
- **Question**: What profile makes a good FDE?\
  **Answer**: I don’t know reliably. Curiosity and initiative matter more than title; my expected winner was not the person who actually succeeded.
- **Question**: Do we need clean client data before showing FDE value?\
  **Answer**: No. Use public data, synthetic data, transcripts, or context to move the bottleneck one step forward. Then ask for real data with proof in hand.
- **Question**: How can domain experts and AI/data teams work together?\
  **Answer**: Pair data/tech people with subject experts. The subject expert owns the problem, the central team accelerates execution, and over time the expert becomes hands-on.
- **Question**: How do we map the human-AI workforce by solution category?\
  **Answer**: Start with task categories and AI exposure. Use benchmarks plus your own transcripts, emails, and chats to estimate which work is AI-prone, AI-safe, and skill-constrained.
- **Question**: Where does AI’s economic value show up after automating one step?\
  **Answer**: At the shifted bottleneck. If AI speeds first-round hiring, the hiring-manager interview becomes the constraint; measure value at the new constraint.
- **Question**: What is underexplored in enterprise data use cases?\
  **Answer**: Cross-domain joins. HR plus procurement, employee plus vendor, CRM plus finance—connecting domains surfaces risks and opportunities no silo sees.
- **Question**: How should agents be brought into meetings?\
  **Answer**: They need not speak. A human can act as interface: transcribe the meeting, feed responses to an agent, analyze live, and bring insight back into the room.
- **Question**: Is AI workload optimization a niche?\
  **Answer**: Not for long. Wherever a harness can verify outputs automatically—code, math, robotics, simulations—AI companies will accelerate and the telemetry/optimization layer becomes strategic.
- **Question**: What should an AI-fluent mentoring organization learn next?\
  **Answer**: Move beyond tool fluency into operating models: coding agents as build partners, AI-native delivery, enterprise deployability, guardrails, token economics, and evals.

## Week ending 14 Jun 2026 {#week-ending-2026-06-14}

- **Question**: How should we verify that an AI/download tool captured all files?\
  **Answer**: Use another chat as an independent checker and ask “what is missing?” Don’t ask “does it match?” because that invites lazy confirmation.
- **Question**: What prompt helps convert data into a shareable dashboard?\
  **Answer**: Ask for a single-page HTML file. It gives you something portable, inspectable, and easy to email or publish.
- **Question**: How should audience feedback be used in AI-generated data stories?\
  **Answer**: Dump the feedback back into the model. Since generation and verification are cheap, the scarce skill shifts to collecting, interpreting, and iterating on feedback.
- **Question**: How do we stop AI data-story sessions from becoming repetitive loops?\
  **Answer**: Start a new chat, switch model or provider, or meta-prompt: give the failed conversation to AI and ask it how to make the next prompt more novel.
- **Question**: If AI keeps refining answers, do humans stop learning?\
  **Answer**: The new skill is steering smarter intelligences. Editors, judges, auditors, teachers, and coaches already guide work they cannot fully reproduce.
- **Question**: When should humans verify AI analysis?\
  **Answer**: Treat AI like a fresh journalist. Check heavily at first, stratify by risk, build confidence, delegate some verification, and periodically test for regression.
- **Question**: Is a paid AI subscription worth it for occasional users?\
  **Answer**: Buy Plus for one month and use it hard. If it is paisa vasool, continue; if not, cancel and retry in six months because the frontier moves fast.
- **Question**: How do Chinese LLMs compare with frontier models?\
  **Answer**: Use them when cost matters at scale. They are good and cheap, but frontier models still lead; default to frontier unless economics force optimization.
- **Question**: What can AI add to geospatial storytelling?\
  **Answer**: It can scan satellite grids for change and surface story leads. But indices create false positives, so visual inspection and narrative judgment still matter.
- **Question**: After AI identifies bottlenecks and recommended actions, what is missing before sending it to leadership?\
  **Answer**: Add monetizable business benefit, estimated impact, and evidence for that impact. Process benefit is your problem; business benefit is what buys attention.
- **Question**: Which coding agent should we recommend when a fresh client has no preference?\
  **Answer**: Default to the client’s cloud provider: Gemini for Google, GitHub Copilot for Microsoft, OpenAI or Anthropic if they already prefer them.
- **Question**: What should students do when ATS filters reject qualified resumes?\
  **Answer**: Hack the system and publish the hack. ATS is another machine-mediated system; learn how it fails and use that knowledge.
- **Question**: How should agents organize unstructured folders for repeated future questions?\
  **Answer**: Tell the agent many questions are coming and ask it to design the organization: summaries, entities, intents, tags, and evidence. Let the semantic layer emerge from usage.
- **Question**: When does a knowledge graph make sense for enterprise documents?\
  **Answer**: When relationships matter: clauses, asset classes, customer segments, obligations, exceptions. The graph captures institutional checklists that humans otherwise carry in their heads.
- **Question**: How should we calm leaders who think data must be fully cleaned before agents can use it?\
  **Answer**: Tell them it may not be as hard as they think. Let agents try inside their system; the downside is small and the learning is immediate.
- **Question**: How should an AI/data-viz dialogue be structured so it stays participatory?\
  **Answer**: Plan the mechanics, takeaways, and sequence, but order everything by droppability. Use audience volunteers and leave room for improvisation.
- **Question**: How should we choose charts for an AI-vs-human visualization exercise?\
  **Answer**: Use embeddings or UMAP to pick a diverse set, then create paired AI-generated alternatives. Don’t pick naïvely; use the corpus to sample the space.
- **Question**: Is the real question whether people can detect AI charts?\
  **Answer**: No. The first question is what makes a chart good. The AI reveal is secondary: does knowing the source change how people judge quality?
- **Question**: What is the right unit for comparing AI and human visualization work?\
  **Answer**: Data visualization, not chart mechanics. The hard parts are topic selection, insight choice, framing, and presentation, not whether D3 was written by hand.
- **Question**: What is the practical skill people need as AI makes more charts?\
  **Answer**: Curation. People need explicit, communicable judgment about what is useful, truthful, beautiful, and worth publishing, whether the maker is human or AI.
- **Question**: How should educators deal with students copy-pasting into ChatGPT?\
  **Answer**: Don’t teach what ChatGPT can already do. Teach what it cannot do, then evaluate both foundational understanding and AI-enabled execution.
- **Question**: How should we test whether AI can help with patient-specific implants and CAD?\
  **Answer**: Don’t start with the full clinical workflow. Give AI a basic tool task: create a mesh, create a fitting patch, get feedback, then iterate.
- **Question**: How should we use AI for hard research problems like moving-boundary FEM?\
  **Answer**: Don’t ask it for the final answer. Ask it to ideate, mock the physics, test multiple approaches, show evidence, and make the researcher smarter.
- **Question**: How should we evaluate students in an AI-enabled course?\
  **Answer**: Simulate industry: give 10x workload, allow AI and collaboration, grade outcomes, and remove questions once the batch collectively learns the pattern.
- **Question**: How should an AI services startup think about pricing when software is depreciating?\
  **Answer**: Discount the commodity extraction and charge for verification and value-add. Find the money leaks from the first batch, then price against savings or outcome.
- **Question**: Are demos now the right way to pitch?\
  **Answer**: Yes, if the demo solves their specific domain problem with their data or public data. Generic code demos impress the middle; evidence-backed recommendations impress sophisticated buyers.
- **Question**: What does productionization look like when the coding agent is the production software?\
  **Answer**: Productionization becomes delivering real paid output through a process, not deploying an app. SME plus coding agent plus review loop can itself be the production system.
- **Question**: Doesn’t TDD work better for production software?\
  **Answer**: Yes, if you’re delivering software. But if you’re delivering the output software would produce, test the output and system benchmarks, not just the code.
- **Question**: For an IDP platform, what should delivery look like if not software handover?\
  **Answer**: Sell the extracted XML, JSON, or results from day one with human-on-the-loop review. Zero CAPEX, zero lead time, lower TCO.
- **Question**: How should we judge hallucinating models?\
  **Answer**: Compare them to people, not perfect machines. Subject matter experts disagree and err too; if a pocket PhD hallucinates, the question is what it enables with review.
- **Question**: If humans ask us to ask ChatGPT for them, is that valuable?\
  **Answer**: Yes. You are not just entering the prompt; you are the evaluator and filter. “Human as interface” may be monetizable when trust and judgment are scarce.
- **Question**: How should we use non-frontier or local models?\
  **Answer**: Use a task checklist of what models currently cannot do. Benchmark model-task fit, not generic intelligence; local models may be good enough for narrow extraction or graph work.
- **Question**: How do we convert a personal Co-work audit checklist into firm-wide agents?\
  **Answer**: Export the best representative conversations with inputs, outputs, and prompts. From those, create reusable agents for financial-statement review, audit-report checks, and other audit workflows.
- **Question**: How should we respond when a client worries our custom AI solution is not SaaS and will be hard to maintain?\
  **Answer**: Don’t defend point-by-point. Say they’re right, revise the positioning, and offer Solution-as-a-Service: the outcome and maintenance headache are ours.
- **Question**: What is the expected FDE output format?\
  **Answer**: An email to a real person: “Please do this because of this reason, and here is the evidence.” One use case is fine; many solved use cases are better.
- **Question**: What if the client gave only partial data and our recommendation misses context?\
  **Answer**: State the boundary: “Based on the data I have...” Add what context may be missing. If they provide more data, rerun; otherwise move to the next useful use case.
- **Question**: Can we use generic or synthetic data for a problem from the spreadsheet?\
  **Answer**: Yes, but anchor it to a real human who would benefit from a real action. Synthetic data is acceptable only when the recommendation is still useful and honest.
- **Question**: What do you actually teach in Tools in Data Science now?\
  **Answer**: Not data science, really. I teach how to use AI to do data science and pass tasks by hook or by crook.
- **Question**: How can AI use rich student reflection, game, and story material?\
  **Answer**: Use it for concept-space mapping: clusters, outliers, negative space, and unusual student thinking. It can reveal how students think, not just grade them.
- **Question**: How should Engineering Design explore AI?\
  **Answer**: Start with verifiable environments. Connect AI to CAD, simulation, FEM, SPICE, MuJoCo, or Blender so it creates outputs, gets tool feedback, and iterates.
- **Question**: Is ChatGPT better at math or literal work than Claude?\
  **Answer**: For literal instruction-following, yes. ChatGPT treats “all” like “do not miss anything”; Claude often treats it more casually.
- **Question**: What can I do with 25 years of curated fraud, health, and technology articles now that AI can search?\
  **Answer**: Start with what AI can do, then use your archive and judgment to add the missing 10–20%. Use AI to surface, triage, and direct.
- **Question**: What happens after AI can generate everything quickly?\
  **Answer**: The bottleneck shifts. First verification becomes the constraint, then deciding what to do with the flood of outputs, then the work AI still cannot do piles up.
- **Question**: How should a large organization manage AI infra and token cost?\
  **Answer**: Meter visibly from day one. Give small default budgets, publish usage, raise limits by project/P&L, and make owners own direct costs.
- **Question**: If clients ask us to re-estimate because Claude reduces effort, how do we respond?\
  **Answer**: Reposition from effort to accountable outcome. Clients still pay for ownership, assurance, and “catch us if it goes wrong,” not just the report or code.
- **Question**: If an agent is like an employee, how do we onboard it?\
  **Answer**: Ask AI to read existing training material and create its induction guide. Give it an email ID, manager, examples, rules, and feedback like a new hire.
- **Question**: How should we think about prompt-only 3D/product design workflows?\
  **Answer**: Use an agent-tool loop. Claude Code connected to Blender through MCP can create 3D output with no bespoke software, just prompting, verification, and iteration.
- **Question**: Who can become a forward deployed engineer inside a client environment?\
  **Answer**: Anyone with client data access, AI access, initiative, and curiosity. The job is not to pitch projects; it is to solve problems and send actionable outputs.
- **Question**: How should we make HR, Finance, and Travel look AI-native internally?\
  **Answer**: Run demand-generating sessions on what current AI tools can already do. Pull transformation from real functional pain instead of pushing generic AI from the center.
- **Question**: What is the real training gap in enterprise AI platforms?\
  **Answer**: Often it is initiative, not education. People wait for step-by-step internal-platform training instead of finding docs, people, and workarounds themselves.
- **Question**: How should we hire or filter FDEs?\
  **Answer**: Test attitude first. Did they solve real problems outside curriculum, learn on their own, and push through bad documentation? Then test communication, engineering judgment, and explanation.
- **Question**: Do freshers work as FDEs?\
  **Answer**: Sometimes, but they often vibe-code blindly. Experience matters for judging architecture, explaining trade-offs, communicating status, and navigating ambiguity.
- **Question**: Should data strategy wait for a cleaned data lake before agents?\
  **Answer**: No. Agents can clean, script, structure, and improve data on the fly. Data strategy should start from what agents need and do, not a parallel lake-cleanup program.
- **Question**: How do we make AI assumptions memorable for leaders?\
  **Answer**: Show their own assumption crumbling live. If they think a report takes a week, have AI make a draft in eight minutes and ask what it would have cost.
- **Question**: Where should we look for horizontal AI disruption ideas?\
  **Answer**: Visual AI. Anything that produces engineering drawings, 3D models, architecture, circuits, or design artifacts is ripe because code-like outputs are verifiable.
- **Question**: How do we quickly create an AI workshop brochure for CXOs?\
  **Answer**: Use my talks page and LLM blog posts as source material. Ask Claude or ChatGPT to tailor the poster or PDF to the audience, theme, and call-to-action.
- **Question**: What does “LLM Psychologist” mean?\
  **Answer**: It means studying how models behave under different prompts. Same model, different inputs; same input, different models; understand how to talk to them effectively.

## Week ending 07 Jun 2026 {#week-ending-2026-06-07}

- **Question**: Who should attend the AI data stories workshop?\
  **Answer**: Everyone is welcome. The focus is how to get AI to tell data stories, and participants should have paid ChatGPT or Claude so it is hands-on.
- **Question**: When I can show anomalies and root causes, what should a forward deployed engineer actually deliver?\
  **Answer**: Don’t give me a tool, report, or “ability to analyze.” Tell me the action: these two agents cause the maximum problem, train or replace them, and here is the evidence.
- **Question**: Why do we need a CLI if we already have drag-and-drop or an API for publishing static reports?\
  **Answer**: The API is enough technically. The CLI reduces variation when five people or CI/CD jobs regenerate and publish outputs in different ways.
- **Question**: How should we handle infrastructure for sending tens of thousands of AI-personalized emails?\
  **Answer**: Don’t optimize prematurely. Send good emails to 80 or 200 people first, validate quality and compliance, then solve for 10,000 if the value is proven.
- **Question**: What happens after the FDE discovery and first moment of truth?\
  **Answer**: Move into discovery inventory, then execution and rinse-repeat. The point is not just to identify use cases; it is to keep solving them and turning the working patterns into capability.
- **Question**: Is the first agentic output just a broad design, not deployment?\
  **Answer**: Yes. What I described is the agentification of design. Deploy, maintain, continuously improve, and scale are separate phases with different bottlenecks and different agentic techniques.
- **Question**: Why is the agent approach different from just starting to use LLMs?\
  **Answer**: Gen 1 was writing code around LLM calls. Gen 2 was using LLMs for complex steps but still orchestrating everything yourself. Gen 3 is letting the agent/harness orchestrate the work.
- **Question**: Should we explain Gen 1, Gen 2, Gen 3 agent architecture to clients?\
  **Answer**: No. That is internal language. Externally, talk outcomes and workflows; internally, tell teams to start developing this way.
- **Question**: What is deployed AI?\
  **Answer**: It is not just a model or a demo. It is an agent or workflow connected to production systems, transaction data, verification, governance, KPIs, reporting, and human review where needed.
- **Question**: What enterprise architecture makes agents easier to deploy?\
  **Answer**: A registry of available data, tools, systems, and permissions. Once agents know what they can access and how, deployment becomes more like giving capabilities than building everything again.
- **Question**: How should I use your time on an AI productivity initiative?\
  **Answer**: Don’t give me status updates. Ask me a question where I can help; if I need context from the team, I’ll ask for it.
- **Question**: What organizational AI mindset shift are you wrestling with?\
  **Answer**: Moving teams from LLM API to harness, from CLI to MCP, and from software to outcomes. If a client’s intern can build the software in six hours, the value must be the business output, not the code.
- **Question**: How should we train a software developer shifting into GenAI prototype work?\
  **Answer**: Have him solve TDS once with a coding agent, then train harness configurability: hooks, plugins, workflows, sub-agents and shared skills. Also train use-case discovery and SME validation.
- **Question**: Are browser agents doing the same thing as turning websites into tools?\
  **Answer**: Yes. Treat browsers, APIs, command-line tools, action models, and specialized models as tools; the harness becomes the shell that pipes them together.
- **Question**: How should executives be introduced to AI before jumping into use cases?\
  **Answer**: Start with personal use, then citizen use, then enterprise use. Workshops beat trainings: make them solve something useful the same day so AI stops being abstract or threatening.
- **Question**: In the FDE model, who identifies the problems - the SME or AI?\
  **Answer**: Both, but AI does most of the first draft. The SME gives business context and prompts; the agent scans data and documents, proposes use cases, and should then solve them, not just list them.
- **Question**: Should you personally build the AI demos for the client?\
  **Answer**: No. The team should build them with Claude Code; I’ll help only when they hit challenges. Me building a demo gives a fish, not the fishing muscle we need to scale.
- **Question**: How are you using AI personally and what kinds of problems are worth solving?\
  **Answer**: I maintain an AI Bottlenecks log: every stuck, bored, overloaded, or messy moment becomes input. Ask AI how to solve it with AI, then turn the solution into an asset that compounds.
- **Question**: Are enterprises making a mistake by treating AI as just LLMs?\
  **Answer**: Yes. Upgrade the mental model from “LLM” to “harness”: the harness orchestrates tools, LLM APIs, deterministic computation, actions, governance, and eventually other model types.
- **Question**: Should we enforce a specific output format like a web app when asking agents to solve business problems?\
  **Answer**: Solve the problem first. Most end-users do not want a dashboard; they want a trusted answer in English that tells them what to do and why.
- **Question**: How should we scope an AI POC when the client wants data architecture, KPIs, code and semantic layers quickly?\
  **Answer**: Record the walkthroughs and make only a soft commit until you see the data. Ask what their own product manager would deliver from the same inputs, then deliver it faster and better.
- **Question**: How do we enable the whole team to get up to speed with AI?\
  **Answer**: Make everyone produce proactive AI-generated output useful to the client within a month. Review what worked, then convert repeated patterns into prompts, scripts, verifiers, access recipes, and shared assets.
- **Question**: What should I do when AI helps build something but I get stuck at the next deployment or review step?\
  **Answer**: Treat every stuck point as the next AI prompt. Write the bottleneck down, ask AI how to remove it, and spend your learning time only where AI still cannot help.
- **Question**: Is there any stable ground while AI tools and enterprise architectures keep shifting?\
  **Answer**: Yes: evals and test cases. Treat code and harness choices as depreciating assets; workflows matter more, and evals are the thing worth specifying.
- **Question**: How do we build robust AI systems when the technology keeps changing?\
  **Answer**: Shorten the payback period brutally. Don’t chase a feature that takes three months; use what is on a platter, build replaceably, and invest only when it pays back fast.
- **Question**: Should we solve production-scale reliability before committing to a new agent framework like ADK?\
  **Answer**: Only if the solution is easy now. If scaling, refactoring, or latency are not solvable on a platter, don’t burn months; let technical debt accumulate and build so components can be replaced later.
- **Question**: At what level should we abstract AI services from provider or agent-platform choices?\
  **Answer**: Ask at every decision: what happens when this is deprecated? Flexibility now means planning for model, harness, provider, and architecture replacement.
- **Question**: Should we invest in a separate traditional eval platform for AI systems?\
  **Answer**: Maybe premature. Benchmark creation is now cheap with coding agents; generic evals are thin, specific evals are specific, and continuous evals matter most once the system is in operations.
- **Question**: How do I get started when an AI problem looks too big?\
  **Answer**: Log exactly where you are stuck, paste that into AI, and iterate until one manual cycle works. Then automate that cycle and move the bottleneck forward.
- **Question**: If you were a forward deployed engineer today, what would you actually do?\
  **Answer**: Enter the client environment, inspect the data and digital exhaust, ask agents what problems stakeholders likely have, solve one, and send a “do this because of this” recommendation with evidence.

## Week ending 31 May 2026 {#week-ending-2026-05-31}

- **Question**: Which learning use cases are worth turning into AI simulations?\
  **Answer**: Pick skills that are hard to practice, have delayed feedback, are subjective, and where someone will pay because failure is expensive. Financial services is a good hunting ground.
- **Question**: How should services firms avoid being dragged into depreciating software delivery?\
  **Answer**: Stop selling software as the asset. Put FDEs with agents into the business, deliver useful outputs from day one, and let prompts, code and tools behind the scenes be our problem.
- **Question**: What should we ask agents to do when we only have a dataset and no clear use case?\
  **Answer**: Point it at the dataset and ask for data quality issues, profit-increasing actions, cost-reducing actions, and surprising actions the business has not thought of.
- **Question**: After we identify low-hanging AI use cases, what should we take to stakeholders?\
  **Answer**: Don’t take a use-case deck. Solve one problem and send the stakeholder a concrete “do this” recommendation with evidence; then use disagreement as feedback.
- **Question**: What should a “Verify” button do on AI-generated data stories?\
  **Answer**: It should show the verification SOP: what claim is made, where the source data is, what code or steps checked it, and what a human should cross-check.
- **Question**: How do we move demos from point wows to workflow wows?\
  **Answer**: Show the workflow being dynamically built and executed, not just task automation. The unit is now the agent, not the LLM API; prompts, hooks, plugins, skills and sub-agents are the architecture.
- **Question**: Do we need to create a data lake and taxonomy before AI can answer from messy content?\
  **Answer**: No. Start the AI engagement and data lake in parallel; agents can turn messy content into semi-structured taxonomies while usage tells you what structure matters.
- **Question**: How should we create golden sets for model evaluation?\
  **Answer**: Start from SME-validated input-output pairs already lying in sheets, Drive, emails, or attachments. Use AI to clean and sample them, especially around mistakes humans actually corrected.
- **Question**: When should we use a fresh AI-heavy technical person in client work?\
  **Answer**: Use them for one- or two-day proof points where the output needs to be impressive fast. Use cloud architects or senior engineers for architecture, compliance, and production setup.
- **Question**: How should AI Ops track model pricing and model choice?\
  **Answer**: Use telemetry. Find wrong model usage, switch to Pareto-optimal models, and make someone accountable for cost-quality monitoring.
- **Question**: Do we need a data foundation before integrating six sources and spinning up a dashboard?\
  **Answer**: No. Tell the agent to connect to the sources and build it; prepare the foundation as it works.
- **Question**: Won’t AI-agent costs explode like a cloud subscription?\
  **Answer**: Compare it to manual cost, not zero. Model costs are falling and swappable; for the foreseeable future, a human is 10x-100x more expensive for the same repeatable work.
- **Question**: How do we stop software delivery from becoming a depreciating asset?\
  **Answer**: Sell reconciled outputs and business insights, not software. Keep prompts, scripts, rules, evals, and client feedback as a continuously improving asset.
- **Question**: What should I produce from existing client data?\
  **Answer**: One-paragraph business-actionable emails: do this because of this, with a chart or table as proof and an Excel attachment if needed.
- **Question**: How should the system learn from client reactions?\
  **Answer**: Create a folder catalog of each analysis and track what was sent and how the client responded. That becomes the operating memory for better future analysis.
- **Question**: How do we make a client template easy but informative?\
  **Answer**: Pre-fill it through research. Use multiple-choice and evocative options so the survey itself becomes a pitch and credibility exercise.
- **Question**: How is FDE different from staff augmentation?\
  **Answer**: Staffing may look similar; pricing must not. Charge for accepted dashboards, reports or answers, not for the person's hours.
- **Question**: How do we make AI operationalization a muscle?\
  **Answer**: Codify a playbook, train and certify talent, instrument telemetry and standardize architectures, but start small and evolve.
- **Question**: Top-down roadmap or bottoms-up early adopters?\
  **Answer**: Both. Top-down gives the roadmap; bottoms-up proves what works. They meet through telemetry and feedback loops.
- **Question**: Is the new software framework still software?\
  **Answer**: Better call it workflows. The asset is markdown prompts, tool instructions, tests and reusable context that generate code on demand.
- **Question**: Can AI personas substitute for surveys?\
  **Answer**: Sometimes directionally. Use personas when real surveys are unaffordable, but treat them as correlated proxies, not ground truth.
- **Question**: Are LLM responses stateless and return independent answers when asked the same prompt repeatedly?\
  **Answer**: Yes. When used as APIs (not a chat), they are stateless - though non-deterministic.
- **Question**: How does Services-as-Software apply to AI SDLC?\
  **Answer**: Don't sell software as the deliverable. Sell that the process or software keeps working; Ops and evaluation are the value.
- **Question**: What hook should we pitch forward-deployed engineers with?\
  **Answer**: Lead time. Agentic AI is the shiny object; results from day one is the business hook.
- **Question**: How should we pitch fraud detection?\
  **Answer**: Put an SME with agents to craft rules from client knowledge, industry practice and data. Use feedback loops to reduce manual review and catch more fraud.
- **Question**: Do we really need a paid ChatGPT account?\
  **Answer**: Yes. For serious technical work, use the best paid thinking model; $20 is the best investment anyone can make.
- **Question**: How should we start an AI-based technical solution?\
  **Answer**: Dictate the problem into the AI live. The first step is making both the human and the model understand the problem statement.
- **Question**: If I do not have all the requested data yet, what should I do?\
  **Answer**: Upload what you have and ask the model to rank what else it truly needs. Do not wait for perfect data; AI asks like a consultant.
- **Question**: Can an agent validate extracted data against PDFs like a human QA reviewer?\
  **Answer**: Yes. Give it the full instruction you'd give a new human reviewer as a prompt.
- **Question**: How do we move from AI use cases to business value?\
  **Answer**: Replace "use case" with "answer" or "action." Send one-page evidence-backed recommendations like "these 15 customers may churn because of X/Y/Z."
- **Question**: How should the agent investigate correlations?\
  **Answer**: Let it take many candidates, drop obvious correlations, create ratios for correlated variables,and ask which patterns are surprising and actionable.
- **Question**: How granular should our slide taxonomy be?\
  **Answer**: Don't overbuild taxonomy upfront. Let agents take real requests, search, assemble decks and let taxonomy emerge from usage.
- **Question**: Should we build better search ourselves or use Onyx, Glean or Algolia?\
  **Answer**: Use good search tools if they help, but agents reduce dependence on perfect search. They can read, search using multiple keywords, iterate and assemble despite imperfect retrieval.

## Week ending 24 May 2026 {#week-ending-2026-05-24}

- **Question**: How do you give Claude and ChatGPT the same context?\
  **Answer**: Manually first. Type in one, paste into the other, attach the same files. Crude, but it works.
- **Question**: How do you structure prompts well?\
  **Answer**: Don't over-engineer. Write roughly, reuse, tweak when it fails, and store what you repeat.
- **Question**: How do you use AI to improve prompts?\
  **Answer**: Run post-mortems over conversations: what prompt would have improved this? Then simplify because post-mortems overfit and models change, making micro-changes less useful than broad intent.
- **Question**: What is MCP?\
  **Answer**: Model Context Protocol exposes tools and programs so agents can use them. Powerful, but not beginner material for a 2-minute explanation.
- **Question**: What are skills or SKILL.md?\
  **Answer**: On-demand permanent prompts. Use them for expert workflows where the base model typically fails out-of-box.
- **Question**: Once stored, do skills become context?\
  **Answer**: Yes, on demand. The model sees skill names and descriptions, then loads the right skill only when relevant.
- **Question**: How do you protect against hallucinations?\
  **Answer**: Make outputs falsifiable. Ask for evidence, quotes, links, checklists, tests, samples and independent challenge; use one model to red-team another.
- **Question**: Why do models get worse in long chats?\
  **Answer**: "Context rot" is known behavior. Start a new chat and carry forward a summary, memory or copied context.
- **Question**: Why can't ChatGPT retrieve old answers from memory/search?\
  **Answer**: You're probably not doing anything wrong. Chat search is weak; don't treat chat history as a serious knowledge system. Rename chats with keywords and search.
- **Question**: Are wrappers above LLMs a superior way to use AI?\
  **Answer**: Yes. They're called harnesses. ChatGPT and Codex are harnesses on top of the GPT models. Raw models are intelligence; harnesses give them tools, files, memory and workflows.
- **Question**: Which engineering domains look most ripe for AI?\
  **Answer**: Manufacturing, electronics and PCB design, 3D printing, CAD, and civil. Anything codified in software with an API or MCP-like control surface becomes automatable.
- **Question**: Why is engineering so ripe for AI?\
  **Answer**: The codification of engineering. Once the work already happens inside controllable software, an agent can observe, operate, and iterate.
- **Question**: Is a PhD topic safe when AI progress makes work obsolete so fast?\
  **Answer**: The bar has moved. What was a PhD three years ago may now be a freshman-with-AI project; choose bigger, faster, more foundational problems.
- **Question**: If AI can code and simulate, what are engineers and designers supposed to do?\
  **Answer**: Teach delegation. Give students problems where AI is unavoidable; they learn what to hand off and where the human jagged edge remains.
- **Question**: Is synthetic data versus real data the right framing?\
  **Answer**: No. Treat it as a continuum: start with real data, jitter it using realistic behavioral rules, and use synthetic edge cases to stress-test models.
- **Question**: What metric tells us whether an AI answer is good?\
  **Answer**: Three checks: are the inputs enough to answer, does (LLM) rubric think the answer is good, and ultimately, do the end users like it and find it useful?
- **Question**: What AI tools should we start using?\
  **Answer**: Just a few ChatGPT Plus ($20) monthly subscriptions are a good start. Don't buy specialized tools or annual licenses until people prove usage and value.
- **Question**: There is a lot of pressure on us to do AI; how should we explore what is possible personally and professionally?\
  **Answer**: Workshop mode, not discussion mode. Get hands-on, do real tasks, and feel what is possible and what is not.
- **Question**: If we double-check across five agents, is it one LLM with five methods or different models?\
  **Answer**: Both work. Same model with different prompts is useful; different models add diversity and usually improve consensus.
- **Question**: If you fire five models, aren't you paying five times per query?\
  **Answer**: Technically yes, but cost is collapsing. Use cheaper models for cross-checking; for most business questions, verification is now cheaper than manual rework.
- **Question**: How do you keep consistency when model versions change?\
  **Answer**: LLM Ops. Run automated eval suites before any model/version switch; don't silently promote a model just because it is new.
- **Question**: What about factual consistency when an LLM confidently gives a wrong answer?\
  **Answer**: Ask it for links with verbatim citations. You can programmatically check if the link and citation exist, and use another LLM to catch bad reasoning.
- **Question**: Should we build the knowledge graph first or start with agents?\
  **Answer**: Parallel. Agents deliver value immediately; knowledge graph and data engineering mature alongside with use.
- **Question**: How does a CTO manage a thousand agents?\
  **Answer**: Not as a thousand apps. Build one agent operating system or enterprise agent platform; each agent is a versioned configuration with registry, evals, observability, rollback and ownership. Azure Agent Registry might be an example.
- **Question**: Should the deliverable be software or the output of the software?\
  **Answer**: Prefer the output of the software. Software is WIP pipeline we keep improving; the client buys an outcome, not a depreciating asset that "their intern can build with Claude Code."
- **Question**: When the model misunderstands a prompt, how do we improve next time?\
  **Answer**: End with a post-mortem prompt: what did you misunderstand, what context was missing, and how should I prompt next time? Store that learning.
- **Question**: How do we decide whether AI-suggested use cases are valuable?\
  **Answer**: Don't sell use cases. Convert them into concrete actions backed by evidence, then email the business asking whether those actions matter.
- **Question**: Should we train custom models for film or design generation?\
  **Answer**: No. Frontier models improve too fast. Start with prompt engineering, reference images, image search, workflow automation, and human review. Train only when there is proprietary data, repeated demand, and a clear advantage - which is almost never.
- **Question**: Is hardware or physical engineering more AI-proof?\
  **Answer**: Better protected. AI accelerates design, simulation, planning, and documentation; physical experimentation, procurement, instrumentation, and validation still need humans.
- **Question**: How should I personally learn AI?\
  **Answer**: Use AI for everything. Record where it fails. That failure log becomes is where human expertise is needed - and is what we should teach.
- **Question**: How can engineering research leverage agentic AI?\
  **Answer**: Use AI to find what to research, do the literature search, do the actual research, write-up the research, verify the research, find publications, revise based on review comments, ... Practically every part of the chain.
- **Question**: Does AI kill creativity?\
  **Answer**: It redefines creativity. What we thought was creativity may die and these are the lower levels, but new higher levels forms emerge.

## Week ending 17 May 2026 {#week-ending-2026-05-17}

- **Question**: How should outcome pricing replace software-hour pricing?\
  **Answer**: Price what the client really values: the compliance reports, reconciled data rooms, research outputs, etc. instead of the software. Software is cheap. Price in the integration, verification, and accountability.
- **Question**: If AI can generate software and reports, where is our value?\
  **Answer**: Find out. Use AI for everything, log where it fails, and turn those failures into our assets: prompts, tests, evals, tools, SKILL.md.
- **Question**: How should people reskill for AI?\
  **Answer**: Use AI for everything. Build skills around where AI fails.
- **Question**: Should we build an agentic learning-trace tool for students?\
  **Answer**: Decouple tools. Capturing learning with a lightweight authenticated terminal recorder. Don't build an agent platform - reuse what's available.
- **Question**: Is it just a one-line prompt or do we need trained agents?\
  **Answer**: Start minimally. When it fails, meta-prompt to understand how to improve. Agents keep improving, so re-evaluate to simplify periodically.
- **Question**: Why does AI make even experts feel they "know nothing"?\
  **Answer**: The frontier is moving faster than we can learn. Experts now have much more framing and verification than production work - a change that requires effort.
- **Question**: What is different about AI-native delivery versus a 7-14 day POC?\
  **Answer**: Day zero. Instead of waiting for a POC, put people with agents inside the workflow immediately, deliver the needed output, then evolve prompts, connectors, code, and automation behind the scenes.
- **Question**: How should outcome-based pricing work?\
  **Answer**: Price useful outputs and decisions, not development hours. Start with variable OpEx, add minimums later, and let the improving workflow/context become the asset.
- **Question**: Does Anthropic use client data for training when you use Claude commercially?\
  **Answer**: No - enterprise and API usage is explicitly excluded from training data.
- **Question**: If everyone opts out of training data, how does Claude get better?\
  **Answer**: Anthropic uses synthetic data which is quite effective. (Also: separately consented/purchased datasets, red-teaming.)
- **Question**: What if the client wants only a tool and no human service layer?\
  **Answer**: Say yes, but reframe. Software depreciates. The workflow, context, evals are worth more. Build the tool if they want IP, but deliver outcomes from day one.
- **Question**: Private-company data is messy, unstructured, and often local-language; how do we verify outputs we cannot easily read?\
  **Answer**: Use checker agents and let native-speakers humans review just the exceptions.
- **Question**: How long does prompt refinement take in real projects?\
  **Answer**: Five minutes for rough directional changes; one or two days for a reusable workflow; months for true productionization handling edge cases, with evals, tools, governance, and client acceptance.
- **Question**: Can Claude or Codex automate Bloomberg, CapIQ, PitchBook, or Mergermarket workflows?\
  **Answer**: Technically, often yes; contractually, be careful. Scrape manually when automation is not allowed and price higher.
- **Question**: What is the real takeaway from paying $20 for ChatGPT Plus?\
  **Answer**: For a tiny monthly cost, each analyst gets a high-capability research assistant that can read files, browse, reason, draft, rewrite, and analyze data. The real benefit is when the team learns to delegate.
- **Question**: Clients have asked us not to use GenAI; what should we do?\
  **Answer**: Don't use it where the client prohibits it. Use public-data demos, anonymized examples, and internal productivity experiments.
- **Question**: Should we use Perplexity for research output?\
  **Answer**: Prefer ChatGPT and Claude, which have better tools - notably code execution - that is often required.
- **Question**: Can agents read non-editable PDFs?\
  **Answer**: Yes. They have vision models that can read scanned documents, images, and PDFs.
- **Question**: Can we force the AI to use only official regulatory, ministry, NRA, or government sources instead of blogs and news sites?\
  **Answer**: Yes. Tell it explicitly, give it the process manual, require citations, and reject non-official sources. Treat it like briefing a researcher: "Use only equivalent NRA and government sites; redo the research."
- **Question**: Can AI create an Omdia-style telecom regulation report for another country from an existing South Africa report?\
  **Answer**: Yes. Upload the sample report, ask for an identical report for Vietnam / India / Germany, and let ChatGPT or Claude research, synthesize, and draft. It can shrink the human time of a few days to 10-30 minutes.
- **Question**: How do you infuse your personal AI practice into your engineering team?\
  **Answer**: Encouraging coding agents in documentation, testing; standardizing practicess across repositories and teams; training on verification: LLM-as-judge, TDD, synthetic data stress-tests; and using coding agents themselves as the solution.
- **Question**: Is "chat with big data" supposed to make hour-long queries run in seconds?\
  **Answer**: No. AI speeds up query generation, not execution speed. But it can optimize and enable pre-aggregation or caching.
- **Question**: For financial analysis and report writing, which AI tool is better - Gemini, ChatGPT, Claude, or Copilot?\
  **Answer**: This month: Claude beats ChatGPT beats Gemini. Next month, it may change. Use paid frontier models. Compare outputs regularly.
- **Question**: Can I upload an existing financial model spreadsheet and ask AI to roll it forward for the latest quarter?\
  **Answer**: Yes. Upload the spreadsheet and ask AI to update it. Then verify formulas and assumptions.
- **Question**: Will Claude help with financial models too, or only research?\
  **Answer**: Models too. Delegate the whole task: research, extraction, calculations, formatting, even sanity checks.
- **Question**: Copilot seems better at analyst-style writing than Claude or Gemini - is that right?\
  **Answer**: Only if you compare it with weak or free versions. Against paid frontier models, Copilot style is comparable or worse, and it can't execute code.
- **Question**: Should each executive-facing claim have traceable sources?\
  **Answer**: Yes. Source links are not enough. Include quotes behind the claims for fast verification.
- **Question**: How deterministic is a financial agent for executive use?\
  **Answer**: Code is deterministic. Output and interpretations still need validation. I'd keep the UI light and focus on verification.
- **Question**: Our client says any AI use requires permission. What do we do?\
  **Answer**: Start where it's easiest: new work - with no incumbent or competition, public data, secondary research. Prove value. THEN ask for permission.
- **Question**: If we give AI all the input, can it create a 50-60% ready sell-side or buy-side research report?\
  **Answer**: Yes. Put the best SMEs in the room. Finish real reports DURING the workshop. Show, rather than tell.
- **Question**: Are big one-shot prompts worse than step-by-step prompts?\
  **Answer**: Yes, for weaker models. Aim high first; if it fails, break it down; after model updates, retry longer tasks so you don't stay stuck in an old workflow.
- **Question**: Should we collect everyone's prompts and ask AI what works best?\
  **Answer**: Yes. Put your Cortex prompts in an append-only Snowflake table, capture what worked and failed, and turn it into a reference and onboarding asset.
- **Question**: Can prompts help new joiners understand complex databases better than KT documents?\
  **Answer**: Yes. Store business context as retrievable text. Let prompts teach by doing. AI-native KT beats documentation for changing systems.
- **Question**: For the casino and hotel marketing team, what should we pitch beyond a dashboard?\
  **Answer**: Pitch an always-on AI-enabled advisory team that delivers insights and actions. No upfront software; just rapid research, recommendations and outcomes.
- **Question**: Do clients need clear KPIs before we start an outcome-style AI engagement?\
  **Answer**: No. Just pick an area. Even if they don't know the KPI, the agent can infer role-relevant KPIs and propose something useful.
- **Question**: Does the agent need to understand cross-sell instead of just searching for the word?\
  **Answer**: Correct. That is the difference between search and agentic reasoning: infer the plan first, THEN execute the search.
- **Question**: Are you giving Claude access to your files, and how?\
  **Answer**: Yes, through MCP and a detailed prompt. Give access, make it plan, and tell it to reframe bad questions like an expert.
- **Question**: Why don't we train a custom model with all our knowledge already inside it?\
  **Answer**: Don't. Custom training is costly and slow. Save your knowledge in SKILL.md, databases, folders, custom code... that's cheaper and faster.
- **Question**: Can AI learn corrections and store them?\
  **Answer**: Yes, but only if we deliberately convert corrections into assets: skills, checklists, habits, tests or knowledge snippets.
- **Question**: Is the agent building software behind the scenes?\
  **Answer**: Yes, when needed. Software is plumbing; the product is the answer or action the user wanted.
- **Question**: How do we ensure board members have the same baseline knowledge but can still ask follow-ups?\
  **Answer**: Generate a common board pack for everyone, then let individuals drill down privately. Standardize the baseline, but don't limit curiosity.
- **Question**: After AI generates an HTML or PowerPoint answer, can users continue the conversation?\
  **Answer**: Yes. The report is not the end; it's just a by-product.

## Week ending 10 May 2026 {#week-ending-2026-05-10}

- **Question**: What is the "service-as-software" model?\
  **Answer**: Act as the AI yourself first - take the JD, run it through your system, hand them the result - don't make it self-serve until you've proven value.
- **Question**: How can outcomes be sold - I constantly struggle with this?\
  **Answer**: Outcome pricing works when you control the inputs and can measure the output precisely; start with small provable outcomes and expand.
- **Question**: Can you suggest courses to experiment with vibe coding?\
  **Answer**: By the time courses are released models have moved forward; practice and asking AI to teach you are your two best approaches.

## Week ending 03 May 2026 {#week-ending-2026-05-03}

- **Question**: You're a teacher - what is your role now that AI can do so much?\
  **Answer**: Role has shifted to designing conditions for learning: crafting prompts for students, designing agentic assessments, collecting data on how students learn.
- **Question**: How is this not just students using AI to produce answers?\
  **Answer**: Outcome-based evaluation - if the prompt must produce working code that passes a test, students have to understand enough to iterate.
- **Question**: Who's getting education AI right?\
  **Answer**: Community colleges - career-focused, can't afford to wait for philosophical consensus on AI policy.
- **Question**: You've surveyed university AI policies - how does Harvard compare?\
  **Answer**: Harvard ranks 4th from the bottom among ~30 universities for comprehensiveness; University of Helsinki was at the top.
- **Question**: What are the most underrated skills employers are looking for?\
  **Answer**: Communication - specifically the ability to reach out, make connections, and have substantive conversations.
- **Question**: You're hiring interns - what are you looking for?\
  **Answer**: People who can get the job done without knowing the domain - smart people from tier-2 Indian towns using AI to punch far above their weight.
- **Question**: How do I develop my expertise so I can be like a top data scientist? I feel I can never get there.\
  **Answer**: Don't try to match an expert's knowledge base - AI has commoditized that. Develop judgment: knowing what question to ask, what answer to trust, when to push back.
- **Question**: How do I judge AI quality without expert knowledge - is this the death of expertise?\
  **Answer**: Expertise is not dead but changing: the valuable skill is now knowing enough to ask the right question and recognize a bad answer.
- **Question**: Are you teaching the agent to teach students, or teaching students to use agents?\
  **Answer**: Teaching students to use agents to teach themselves. I'm creating a learning environment, not delivering content.
- **Question**: My team doesn't know what questions to ask AI - how do we help people get comfortable with prompting?\
  **Answer**: Hands-on workshops, competitions, and peer sharing via Slack. Having senior leaders use AI visibly is the biggest accelerator.
- **Question**: How do you manage AI sprawl and shadow AI across an organization?\
  **Answer**: Start with use cases where ROI is clearest, let organic adoption happen, then standardize after seeing what actually sticks.

## Week ending 26 Apr 2026 {#week-ending-2026-04-26}

- **Question**: How should I look at my career for the next 5-10 years given where AI is going?\
  **Answer**: Focus on skills AI cannot do - judgment, communication, knowing what question to ask - and use AI aggressively for everything else.
- **Question**: What change are you seeing in how kids approach the world differently from how we did?\
  **Answer**: Kids are far less inhibited with AI - they ask weird, creative questions naturally, without the guardrails adults impose on themselves.
- **Question**: How do kids today relate to the concept of truth?\
  **Answer**: Truth has always been a social construct - shaped by village elders, then science, then social media, now AI. It's a shift in authority, not a unique collapse.
- **Question**: Is judging quality of a prompt useful for running a Prompt-a-thon?\
  **Answer**: Evaluating prompts against outcome-based tests is more robust than subjective scoring, which is trivially gamed.

## Week ending 19 Apr 2026 {#week-ending-2026-04-19}

- **Question**: What do you think of serious gaming for AI education?\
  **Answer**: Huge potential, AI will accelerate it, there will be false starts, and it will likely end up in a niche - but like gaming itself, a massive niche.
- **Question**: How do we create a billion dollar business with AI?
- **Question**: Won't AI degrade skills?\
  **Answer**: Yes, but some of those might not matter.
- **Question**: You've mastered delegating work to the AI assistant - how?\
  **Answer**: When you tell people nobody gets it, when you show them some get it, when they do it they get it - get people to share screens and do exercises.
- **Question**: How do I choose between Claude and ChatGPT/Codex for a task?\
  **Answer**: Codex for rigorous verification; Claude for strategy and high-level thinking; Gemini for simpler, conversational answers.

## Week ending 12 Apr 2026 {#week-ending-2026-04-12}

- **Question**: Hallucination is creativity, at some level?\
  **Answer**: In humans we don't call it hallucination, we call it agency or autonomy. Exactly.
- **Question**: How is 25 years into a job mid-career?\
  **Answer**: Feels like starting over - AI is resetting the playing field for everyone regardless of experience.

## Week ending 29 Mar 2026 {#week-ending-2026-03-29}

- **Question**: When I run out of tokens and Claude says "compress now" - does performance go down?\
  **Answer**: The model writes a summary as notes and starts again; you lose something but it may not be important.
- **Question**: Hallucination as creativity - had you thought of that?\
  **Answer**: "Hallucinations are my best source of ideas quite often." Use a weaker model without extended thinking for creative tasks - "Overthinking is for correctness. Speak without thinking is for creativity."
- **Question**: If the AI future is framed positively, will people actively move toward it rather than fear it?\
  **Answer**: Yes - constraint is humans' ability to absorb discomfort, not the technology itself.
- **Question**: Do we really need programming languages anymore?\
  **Answer**: "High-level programming languages have fallen to the level of machine languages. We don't care about the machine language the compiler writes - these are just compilers at a different level."

## Week ending 22 Mar 2026 {#week-ending-2026-03-22}

- **Question**: If I outsource all my creative decisions to AI, am I becoming a lesser version of myself?\
  **Answer**: Cognitive offloading is real - but each generation trades old skills for new ones. Rickshaw pullers were replaced by machines; many found other work.
- **Question**: We must have considered the long-term impact of AI when developing it, right?\
  **Answer**: "No. Who considers long-term impact over money? Or fame? Or power?"
- **Question**: Do you have any critique of this technology - is it all sunshine?\
  **Answer**: "I don't have a problem dying. I'm having fun. If AI wants to kill me, it can. Just shoot me in the back."
- **Question**: Do we have a direction for how to use AI in HR?\
  **Answer**: AI is like a very smart intern with no hands or legs. If you can find a use for an intern in HR, you can find a use for AI.
- **Question**: I've been using NotebookLM to summarize things before reading - am I cheating?\
  **Answer**: Learning comes from effort, not the tool. If your brain is as tired after using the LLM as without it, the learning is there.
- **Question**: For making presentations, which is best - Gemini, Claude, or ChatGPT?\
  **Answer**: Claude makes the best presentations; Gemini does the best research (Google access); ChatGPT does the best analysis.
- **Question**: Is AI change management consulting scalable as a business?\
  **Answer**: Scales only as large as your trusted relationships; relationships become more valuable as AI commoditizes the rest; scalability through product defeats the entire premise.
- **Question**: What is the profile of a person to hire to build a retail AI solution?\
  **Answer**: Any engineer qualifies; the less experience the better; test them live: "sit down, build this solution, one hour."
- **Question**: Who owns the commit - the AI or the developer?\
  **Answer**: Humans know how to assign responsibility for companies, ships, gods, rivers; we haven't learned yet how to do it for agents.
- **Question**: What is the biggest blocker to having AI as part of SDLC?\
  **Answer**: The people - "I am a coder. If AI is going to do my code, what am I?"

## Week ending 15 Mar 2026 {#week-ending-2026-03-15}

- **Question**: How do you share insights during the learning phase - how do you write your blog?\
  **Answer**: Writing is not only for others; the big benefit is clarifying your own thinking; start by putting notes on GitHub.
- **Question**: Who motivates you to do all these workshops?\
  **Answer**: I do it for self-learning; I commit to talks on topics I don't know - the commitment forces the learning.
- **Question**: AGI - within 3-5 years, do you think we'll see it?\
  **Answer**: "I talk to it like a human - that is AGI; we got there last year."
- **Question**: What's the "LLM Psychologist" title about?\
  **Answer**: Nothing to do with psychology formally; Andrej Karpathy coined the term in 2023, it sounded cool, called HR: "Do you have any problem if I call myself LLM Psychologist?"
- **Question**: Starting AI in first year - is it like giving a calculator before learning tables? Won't students become dullards?\
  **Answer**: It's like learning how to use the internet; whoever gets there early has an edge; the bigger risk is underuse, not overuse.
- **Question**: I want to build my own CRM. Is it doable with no coding experience?\
  **Answer**: Why build a CRM at all - upload your Excel to ChatGPT, tell it who to chase, you already have a CRM.
- **Question**: If somebody wanted to build Gramener 2.0 today with LLMs, how would you rebuild it?\
  **Answer**: Moats are based on taste and judgment now; regulation remains; custom software renaissance means services beat SaaS.

## Week ending 08 Mar 2026 {#week-ending-2026-03-08}

- **Question**: If the output is HTML, how do you edit it?\
  **Answer**: You tell it what changes to make - you no longer edit documents, you manage the intelligence that writes them.
- **Question**: What are the invariants that won't change as AI reduces the cost of intelligence?\
  **Answer**: Regulation is a big one; that doesn't change easily.

## Week ending 01 Mar 2026 {#week-ending-2026-03-01}

- **Question**: What AI tool should I use given limited budget?\
  **Answer**: The question "what tool" is wrong; ask "what part of my business drains time but doesn't require my judgment?" - start there.
- **Question**: How do I know when to overrule or underuse AI - I'm worried I'm losing skills?\
  **Answer**: Ask: is the skill I'm losing going up or down in value? Use AI after you attempt the skill yourself; for growing skills, learn first, then use AI as a critique partner.
- **Question**: AI hallucinates during analysis - how can we ensure accuracy?\
  **Answer**: Same as with humans who give wrong answers - ask again, be more specific, ask for evidence, rephrase and check if the answer changes.
- **Question**: How does a research analyst not get scared by AI doing their work?\
  **Answer**: The smart analyst does it quietly, becomes 2x-4x more productive, then uses the lead to shape how things will move.

## Week ending 22 Feb 2026 {#week-ending-2026-02-22}

- **Question**: I'm thinking of a Digital Board Member - an AI who participates in board meetings. What do you think?\
  **Answer**: Great idea in 3-4 years; today LLM latency makes live participation very hard.
- **Question**: How do you build taste?\
  **Answer**: "I can't tell you."
- **Question**: Where will all these people get absorbed when AI takes over their work?\
  **Answer**: Three paths - some go down the economic ladder, some switch to adjacent roles, some move into new roles that didn't exist before.

## Week ending 15 Feb 2026 {#week-ending-2026-02-15}

- **Question**: You found it easy to make the shift from coding to management and back - but was it?\
  **Answer**: Yes, had expected it; coding was his love but couldn't say no to IIM or BCG when offers came.

## Week ending 05 Nov 2023 {#week-ending-2023-11-05}

- **Question**: How do you feel after the acquisition?\
  **Answer**: Grateful

## Week ending 08 Oct 2023 {#week-ending-2023-10-08}

- **Question**: How do you make your talks funny?
- **Question**: Will LLMs make programmers less relevant?

## Week ending 01 Oct 2023 {#week-ending-2023-10-01}

- **Question**: How do you get creative ideas like programming Minecraft with Python?\
  **Answer**: people have told me and creative sense I was a kid. I haven't thought about this. I remember I wrote a play and put together a magic show in grade 7. I think what help me was a low threshold of interest and curiosity that let me to read diverse books. A willingness to experiment and attendance see to combine topics and drive to act may be some factors. I'll write a blog post on this

## Week ending 10 Sep 2023 {#week-ending-2023-09-10}

- **Question**: How do I convince people to use a specific chart, e.g. stacked bar instead of pie?\
  **Answer**: Read up on pros and cons. Ask them to try it out.
- **Question**: Can I hire one person who knows the domain and data science or do I need different people? There are many specializations in data science. Do I need to hire for each separately?

## Week ending 03 Sep 2023 {#week-ending-2023-09-03}

- **Question**: What should I learn next? Power BI in depth? Consulting?\
  **Answer**: Blindspots

## Week ending 27 Aug 2023 {#week-ending-2023-08-27}

- **Question**: How do I prioritise across multiple managers?\
  **Answer**: Pick your bottleneck (time, number of people you can interview, number of JDs, whichever). Monitor and publish it. That lets you allocate it collaboratively.

## Week ending 20 Aug 2023 {#week-ending-2023-08-20}

- **Question**: Is the current AI wave real?\
  **Answer**: Yes. I believe this is the next silver bullet after Excel. Computation by natural language.
- **Question**: How do you manage time?\
  **Answer**: https://s-anand.net/blog/time

## Week ending 06 Aug 2023 {#week-ending-2023-08-06}

- **Question**: My audience wants exploratory dashboards, not stories. What do I do?\
  **Answer**: Exploration is useful for analysts. Use good exploratory tools for that. Non-analysts want the answer. Present stories to them

## Week ending 30 Jul 2023 {#week-ending-2023-07-30}

- **Question**: How do I manage my team?\
  **Answer**: Know and show where to go - that's vision. Know and care about your team - that's leadership. #leadership
- **Question**: What should the design team do?\
  **Answer**: Transform decision making. Your design should change a decision. Better yet, it should change their WAY of thinking into data-driven (that's TRANSFORMing). #leadership
- **Question**: My manager does not appreciate me or let me take initiative. What should I do?\
  **Answer**: Communicate. Wait a day. Open up to your manager and share how you feel. #assertiveness
- **Question**: Should we only pick projects & teams where we can ensure quality?\
  **Answer**: Quantity trumps quality. Work at the edge of competence. Learn from failure. Unless failure is not an option. #leadership
- **Question**: I am not performing well. What should I do?\
  **Answer**: Communicate. Tell your manager how you feel. Ask for help. #assertiveness
