---
title: When AI Agents Start Spending Money
date: 2026-12-03T09:26:00+08:00
categories:
  - llms
description: What happens when AI agents start using programmable money? Lessons from spending limits that failed, invoice reconciliation, policy as code, and students trying to con AI.
tags: [ai-agents, fintech, payments, tokenization, verification]
---

<!-- Source: https://chatgpt.com/c/6b10b02d-c5d4-83ec-ad88-b0e5a2fe7fcf + Comic: https://chatgpt.com/c/6b10c567-fd2c-83ec-8ff6-0b163fde2951 -->

Here's what I shared for a request from Forbes about FinTech to watch:

**Q1. What major developments should fintech and banking leaders have on their radar while preparing their 2027 strategies?**

There are few things I'm keeping an eye on.

First, the GENIUS Act starts January 18, 2027 - a clearer regulatory framework in the US for issuing payment stablecoins. Banks need to decide whether to issue them, use stablecoins from others, offer tokenized deposits, or just provide the infrastructure for some of these.

Second, in October, DTCC [launched its tokenization service](https://www.dtcc.com/press-releases/2026/dtcc-tokenization-service-goes-live). In fact, [in July, J.P. Morgan used tokenized securities as collateral with CME Group](https://www.dtcc.com/products-and-services/digital-assets/tokenization/live-production-trades). If they needed to post $50M of collateral over a weekend, they could just transfer tokenized Treasury securities via the [Canton Network](https://www.canton.network/) - roughly like SWIFT, on blockchain. They don't need to hop through custodian notifications, settlement instructions, multiple systems, etc.

But I'm particularly interested in what happens when _AI agents_ start using these.

For example, I run a small service, [aipipe.org](https://aipipe.org/), that lets my students access AI models within a $1 spending limit. But, strangely, some students had incurred bills of $7 or $12, and there was a day when my bills were over $200.

How? My software was checking the cost *AFTER* making the request. Some requests were to expensive AI models, and my approach stopped the _NEXT_ request but by then the money was spent. (Also, some hacker mined all leaked keys from students.)

Now, imagine this at the scale of a bank. where AI agents are managing a company's cash or buying things on behalf of millions of customers.

Interestingly, in November, Singapore [announced an Agentic Money Sandbox](https://www.mas.gov.sg/news/media-releases/2026/mas-and-future-of-finance-institute-set-out-initiatives-in-support-of-national-ai-missions) to explore how AI agents can make payments and manage treasury operations within defined limits. This combination of AI agents and programmable payments will be particularly interesting in 2027.

**Q2. How do new technologies help the industry meet 2027 strategies, adapt to new standards, navigate compliance, and prepare the sector for 2027?**

I've been experimenting with converting policies into computer programs.

For example, in [a session earlier this year](https://talks.s-anand.net/2026-03-18-verifiable-agents/), I showed how we could take an insurance policy written in English and use AI to convert it into a series of [Prolog rules](https://mynkpdr.github.io/insurle-demo/). When someone submits a claim, we can check _WHICH_ rules it follows / breaks and why.

It's worth trying something similar with the [new US stablecoin regulations](https://occ.treas.gov/news-issuances/bulletins/2026/bulletin-2026-50.html).

Take the regulations. Use AI to identify which processes they affect. Get a compliance expert to review the rules it extracts. Convert those rules (where possible) into software tests that run regularly.

For example: if there aren't enough eligible assets backing an issued stablecoin, why wait for a report post-facto? We could check _WHENEVER_ the balances change - as long as we have good data on the reserves.

We don't need AI to _MAKE_ the compliance decision. AI speeds up writing the tests, and conventional software runs them.

**Q3. What exactly do these technologies do, and why should fintech leaders consider them when drawing up their 2027 U.S. token strategies?**

When I ask my AI agent to "Book me a business class flight to New York if the price drops below $2,000," I'd be reluctant to share my credit card number. It doesn't need access to _ALL_ my money. It just needs the authority to make that particular purchase.

Payment tokenization helps with this. We can replace the card number with a credential that can be restricted to certain uses. It's similar Claude Code's [auto-mode](https://www.anthropic.com/research/claude-code-auto-mode) which checks if it's safe to run risky program - and if that's what the user intended. [Mastercard and Google are also working on Verifiable Intent](https://www.mastercard.com/content/mccom/ap/sg/en/news-and-trends/stories/2026/verifiable-intent.html) - a way of providing evidence of what I actually authorized the AI agent to do.

Programmable payments can take this further. For example, a company could authorize a payment to a supplier _PROVIDED_ the goods were delivered and the amount matches the purchase order.

But figuring out how much to pay can be surprisingly hard. For example, In June, we used AI agents to reconcile ~19,000 invoice lines for an air cargo handling company. We found they'd underbilled customers by about €256,000.

Or so we thought!

The client reviewed this, and said there was _NO_ underbilling. One customer had negotiated different rates, one depended on which airline carried the cargo, etc. Good catches, but it didn't know the contracts, they said. (But we did find about €16,000 of genuine _overbilling_.)

Given that context, AI can help companies figure out _HOW MUCH_ to pay - or even _WHETHER_ to pay at all. And programmable payments can execute that decision. There's a lot of value for banks in helping companies decide what to pay, in addition to helping them pay.

**Q4. Is there anything else you would like to add?**

[When selling my furniture online](https://www.s-anand.net/blog/the-olx-upi-con/), a "buyer" tried to convince me to GIVE him money to him in order to RECEIVE money from him. He sounded so confident that I was almost taken in.

Would my AI agent have fallen for that?

![](https://files.s-anand.net/images/2026-12-03-when-ai-agents-start-spending-money.avif)

Last year, [I asked ~700 of my students to con an AI into revealing a secret](https://www.s-anand.net/blog/students-hacking-llm-prompts/). Overall, 97% of the attacks failed. But one approach that asked the AI to tell a story succeeded 61% of the time! Poetry worked surprisingly well, too.

This January, [researchers tested a shopping agent built using Google's Agent Payments Protocol](https://arxiv.org/abs/2601.22569) and found that they could manipulate its behavior using prompts.

Apart from the usual security tests, I'd have banks hire people to try psychological / phishing tactics on their AI agents. Can you persuade an agent to pay a fake invoice? Can you convince it that something is a refund when it's actually a payment?

We've spent decades studying how humans get conned. We probably need to start studying how AI gets conned, too.
