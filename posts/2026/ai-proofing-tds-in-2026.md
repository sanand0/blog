---
title: AI-proofing TDS in 2026
date: 2026-12-27T15:24:00+05:30
categories:
- education
- llms
description: I describe how I adapt IITM's Tools in Data Science course for students using AI, with exams that teach agent management, verification, collaboration, creativity, and learning. Practice sessions were linked to higher exam scores.
tags: [ai-in-education, tools-in-data-science, ai-agents, verification]
---

My [Tools in Data Science course](https://tds.s-anand.net/) at [IITM](https://study.iitm.ac.in/ds/course_pages/BSSE2002.html) aims to teach even when students can use AI and collaborate.

Here's how I AI-proof the course:

**1. Teach how to manage agents**.

I don't just encourage students to use AI to solve my exams. It's **mandatory**.

So, what does it teach? And how?

The ["Night chart" question](https://exam.sanand.workers.dev/tds-2026-09-ga6?#hq-night-chart-server) said, "A data science question will appear briefly in the middle of the night. Teach your agent to solve it."

68% scored zero. Students need to learn how to schedule agents, connect tools, and recover from failures. That **access to good AI isn't enough**. (For now.)

Most of the 32% whose agents attempted it scored full marks. The data science task itself wasn't difficult for agents.

[Here's a discussion on this and related questions](https://talks.s-anand.net/2026-12-21-tds-ideation/).

![](https://files.s-anand.net/images/2026-12-27-ai-proofing-tds-in-2026-night-chart-comic.avif)

**2. Teach how to verify AI**.

For example, how to write tests.

The ["Poster" question](https://exam.sanand.workers.dev/tds-2026-09-ga6#hq-ga6-poster-server) gives students air pollution data for India. Can they create an interesting data-poster plus an _SQL query to verify findings_? 98% of submissions passed SQL verification - [see results](https://files.s-anand.net/pages/tds-2026-09-ga6-q3-q5-ads-posters-animations/). **Verifying is becoming easier for agents**.

But the ["Bug hunter" question](https://exam.sanand.workers.dev/tds-2026-09-ga0#hq-bug-hunter-property-based-testing) gives students a program with a bug. Can they write a test that fails on this program but passes on a correct version? Only 78% could (so far) even with AI. **Knowing what to test isn't obvious yet**.

**3. Teach creativity, communication and taste**.

The ["Picture story" question](https://exam.sanand.workers.dev/tds-2026-09-p1#hq-trading-picture-story) asks students to create a picture story _without words_. But many of the [348 stories](https://www.s-anand.net/blog/picture-stories-we-understand-and-like/) were about thirsty crows, children adopting pets, etc. **Having AI doesn't automatically make us creative**.

The ["Advertisement" question](https://exam.sanand.workers.dev/tds-2026-09-ga6#hq-ga6-ad-server) asks students to create a 10-second ad, peer-reviewed. The [marks distribution](https://files.s-anand.net/pages/tds-2026-09-ga6-q3-q5-ads-posters-animations/) is bell-shaped: funny cartoons do better, minimalist luxury ads do worse. **Students need to learn what their audience likes**.

**4. Teach how to collaborate**.

The ["Collaborative Token Exchange" question](https://exam.sanand.workers.dev/tds-2026-01-roe#hq-share-token-server) gives each student a unique code. Can they collect 500 classmates' tokens?

My coding agent gave up. Students formed networks and exchanged bundles of tokens. But the largest bundle had just 84 tokens. [See results](https://www.s-anand.net/blog/tds-jan-2026-roe/).

After an earlier collaboration exercise, [one student messaged me](https://www.s-anand.net/blog/tds-project-1-was-an-experiment/):

> Before this i was not interacting with anyone
> Because of the online nature of this degree
>
> But **TDS helped me to connect with everyone**

**5. Teach how to give AI context**.

The ["Participation Guess" question](https://files.s-anand.net/pages/tds-2026-09-p2-participation-forecast/) asks students to predict how many classmates will answer that question - a question no agent can answer by itself.

Students ran surveys, analysed past data, built a tracker... and though no one guessed it right the first time, the collective average was almost _exactly_ right! **Students need to learn how to gather data and curate it** - [see discussion](https://talks.s-anand.net/2026-12-14-tds-ideation/).

**6. Teach where AI (and humans) fail**.

The ["Humans Only" question](https://exam.sanand.workers.dev/tds-2026-09-ga3#hq-trading-humans-only) gives students one minute to draw something people can recognise but AI can't. Only 8 drawings managed this. (For example, a ladder that AI thought was a saw.) Interestingly, 2 drawings did the opposite!

[Try guessing these drawings yourself](https://www.s-anand.net/blog/drawing-humans-only-captchas/).

**Students need to develop an intuition for what to delegate to AI and what to do themselves**. This keeps changing.

**7. Teach how to learn with AI**.

Does practice matter if AI is solving the exam?

In November 2026, we ran several practice exams where students + agents [solve questions in a maze](https://tds-network-games.sanand.workers.dev/maze/). Those who tried 4+ sessions averaged 57 marks in the actual exam - **thrice** those who didn't (who averaged 18). [See discussion](https://talks.s-anand.net/2026-11-30-tds-ideation/?utm_source=chatgpt.com).

Agents need to learn, too, not just students. **Students may be learning how to make their agents learn**.

---

AI will keep getting better at these. I'll keep changing the lessons to whatever's still hard for student-agents.

AI-proofing an ongoing [journey, not a destination](https://coppermind.net/wiki/Knights_Radiant/Immortal_Words#:~:text=Journey%20before%20destination).
