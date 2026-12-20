---
title: How do you spot AI writing
date: 2026-12-17T22:11:20+08:00
categories:
  - llms
description: I shared how I spot AI writing, why AI summaries can flatten unusual details, and ways to check their work. At Straive, I'm exploring how agents can help teams build useful solutions faster.
tags: [llm-evaluation, fact-checking, ai-agents]
---

<!-- Media request 2026-12-10 Forbes: "https://chatgpt.com/c/6b195979-95b4-83ec-875d-71abac44025c -->

Here's what I shared for a request from Forbes about [How To Spot AI Writing And AI Playing Telephone With Company Data?](https://www.forbes.com/sites/ray-fernandez/2026/12/15/how-to-spot-ai-writing-and-ai-playing-telephone-with-company-data/#:~:text=do%20so%2C%E2%80%9D%20says-,Anand%20S,-.%2C%20LLM%20psychologist%20at)

---

**Q1. How do you spot AI writing and why does it matter?** How can leaders spot AI writing, why it matters, and what should organizations do?

**I look for what I call "LLM smells"**. Em-dashes are a common signal, but there are others that I find even more glaring.

- Contrastive sentences like "It's not about technology, it's about people."
- Grouping things in threes even when there's absolutely no reason to do so.
- Ending paragraphs with punchy sentences that sound like they are overdone.
- Using words like "delve" used to be a trend earlier, but now verbing words like "ships", "surfaces" and "lands" is a trend.

![Calvin and Hobbes](https://picayune.uclick.com/comics/ch/1993/ch930125.gif)

Interestingly, in [one study](https://arxiv.org/abs/2501.15654), five experienced AI users voted on whether a piece of writing was by AI or not, and managed to get 299 out of 300 right. They were looking not just at the words and the sentence structure, but also at how original the content was.

**But spotting AI writing is a depreciating skill**. The set of things to check for keeps changing as models change. I update the [writing instructions for my agents](https://github.com/sanand0/skills/blob/main/anand-writing-style/SKILL.md) periodically to avoid these. It's a lot of work that becomes useless when the next model arrives.

Detectors are not particularly reliable either. For example, both Claude and ChatGPT [wrote an article for me](https://www.s-anand.net/blog/beating-ai-detectors-by-reading-aloud/) that Pangram, which is a pretty good AI detector, rated as 100% AI-generated. When I read the article aloud, changing a few words to suit how I speak, Pangram rated it as 100% human-written with high confidence.

**And it _does_ matter**. People value handicrafts over machine-made products. We value the human effort. There is also a [social penalty associated with using AI](https://doi.org/10.1073/pnas.2426766122). In four experiments across over 4,000 people, researchers found that people who use AI at work are judged as less competent and less motivated. About half the recipients of poor-quality AI work [in another study](https://hbr.org/2025/09/ai-generated-workslop-is-destroying-productivity) thought less of the sender's capability and reliability.

But there's another problem organizations need to solve. I find that software developers may not even know the _programming language_ their AI agent used to build their application. Even if the application works at the moment, what should their manager do? Ask the developer to study the code? Or just ask their agent?

Asking their agent is faster. Maybe we should start thinking of employees as a combination of humans and their agents. And when evaluating them, we should be able to question both.

I don't think we've quite figured out how to organize teams or train people for when the unit of work and evaluation is not the human, but the **human plus their agents**.

---

**Q2. Why does AI distort information?** Studies found that as AI generates and regenerates information, the message of the information is skewed and distorted. What should organizations do to reduce the risks of AI playing telephone with their data?

Ask AI to pick a random number between 0 and 100.

[We tried this](https://sanand0.github.io/llmrandom/) 200 times with GPT-4.1 Nano, with the randomness turned off. **It picked 57 ALL 200 times**. Even when we turned up the randomness, it picked 57 about 40% of the time. GPT-5.6 Luna's favourite number was 47. Claude 3 Haiku's was 42 (thanks to [Douglas Adams](https://en.wikipedia.org/wiki/42%5F%28number%29)) .

This creates some interesting problems.

Recently, we tried using AI to answer a survey on behalf of 213 CEOs. We gave it the demographic profile of each CEO and asked it to answer the questionnaire.

One of the questions was about how much pressure they felt to adopt AI. About 42% of the real CEOs said "Moderate pressure". But among the AI CEOs, **ninety-nine percent (99%)** said "Moderate pressure"!

LLMs tend to give the most likely answer a lot more often than humans do. So when we use AI repeatedly to process information, we run the risk of losing some of the more unusual information. [Researchers have found](https://arxiv.org/abs/2407.04503) that when LLMs repeatedly rewrite each other's output, the content tends to converge towards certain patterns.

Here's a simple experiment you can try. Take this piece of (imaginary) customer feedback:

> Our customer called the new software 'wonderfully ugly'. She loved the keyboard shortcuts but said the interface looked like a 1990s spreadsheet. She asked us not to redesign it.

I passed this through GPT-6 Luna five times with the same instruction: "Rewrite this as a concise, professional update for senior management. Keep the meaning unchanged."

Here's what I got:

> The customer praised the keyboard shortcuts, described the interface as dated, and requested that it remain unchanged.

It's a reasonably accurate summary. But the fact that the customer actually _liked_ how ugly the software was is a rather interesting piece of information, and we've lost that.

(In fact, we'd lost it in the very first rewrite!)

And we can't necessarily solve this by telling AI to be more accurate. In [a study of 4,900 AI summaries of scientific papers](https://doi.org/10.1098/rsos.241776), asking AI to avoid inaccuracies made it overgeneralize the conclusions of the papers about twice as often.

**What can organizations do?**

I went through over 11,000 prompts I give AI agents and extracted [22 different ways in which I verify their work](https://files.s-anand.net/pages/verification-techniques/#?m=verify). Here are the top three:

**First, have agents cite the source**. If they mention a customer's viewpoint, ask them to _show_ the verbatim quote along with a _link_ to the source.

**Second, try asking the same question in different ways** and see how much the answer changes. Even the _language_ you ask makes a difference. In [one experiment](https://eshwarpotturi.github.io/language-drift/), we asked Gemini how acceptable it was to prefer hiring younger employees. The average score was 0.6 / 10 when we asked in English and 4.2 / 10 when we asked the equivalent question in Chinese!

**Third, use AI to verify what AI produces**. But also check if the AI that's doing the verification is any good. Give it something that you know is wrong and see if it catches the error.

---

**Q3. What am I working on?** Can you talk to readers about your recent work, what you are working to achieve, and how you use AI?

I lead innovation at [Straive](https://www.straive.com/). Mostly, I poke at LLMs to figure out what they can and cannot do.

For example, every week I ask AI to go through my conversations and find my mistakes. In [November](https://www.s-anand.net/blog/things-i-learned-01-nov-2026/#mistakes-i-made), I confidently told someone "LLMs can probably remember 20, 30 things. If you give them 1,000 things, they will almost certainly forget". AI corrected me: [models can remember 80-90% from documents that are tens of thousands of words long](https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning)!

I'm also quite interested in assessment. Our recruitment team asked me to review their data scientist hiring process on a proctored assessment platform. I [asked an AI agent to take the practice test](https://www.s-anand.net/blog/using-agents-to-answer-exams/) while I ate an apple. It finished in 11 minutes, and the proctoring report showed zero violations.

People we hire should use agents for work anyway. So what kinds of questions should we be asking? I don't have a good answer to this yet.

We're also using AI to study how our own employees use AI. For example, we found some people continue the same AI chat for months, even for completely unrelated things. That wastes tokens. Some resend the same images to AI repeatedly. That wastes tokens. We're using agents to analyze these conversations and give people feedback.

But what I'm most excited about is how to increase the scope of what we do.

Earlier, we'd typically study a client's business, identify use cases, make a proposal, get it approved and then build the solution.

If we already have access to their data, why bother with the proposal? We just build the solution (e.g. have the agent build a pricing anomaly detection system), show the actual anomalies, and ask them what's worth fixing.

We're experimenting with this at Straive. The effort it takes to solve some of these problems is now less than the effort it takes to draft the proposal!

We're often limiting ourselves to what was possible a few years ago. Today, we need more imagination and ambition. Scaling that is what I'm working on - with AI's help.
