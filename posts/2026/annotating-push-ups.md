---
title: Annotating push-ups
date: 2026-11-23T08:04:21+08:00
categories:
- how-i-do-things
- llms
description: I used ChatGPT to score and annotate four weeks of push-up videos. My depth scored 100/100, but my body line scored 39/100; I was sagging, then over-corrected into a pike.
tags: [chatgpt-usage, computer-vision]
---

I asked ChatGPT to evaluate my push-ups videos with stick-figure annotations.

I do two sets of 50-60 push-ups daily. I felt pretty good that it had become easy over four months. But just in case, I thought I'd check if I was doing them right.

I recorded the videos on my phone (keeping it at an angle against my cupboard) and recorded four sets across a week. Then I [prompted ChatGPT](https://github.com/sanand0/research/blob/17e8fdef1de3800fb36ced429af41f39e30f0132/push-ups/prompts.md):

> I want to identify the quality of my push-ups... find the best library ... to do this.\
> [Show] the quality score of each push-up and the overall score...\
> ... how straight my back is, how low I go, how straight my arms are, how straight my head is...\
> ... lines drawn through the relevant frames of the video that show the angles, height, etc.

[Here's what it showed me](https://sanand0.github.io/research/push-ups/).

<video controls autoplay loop muted playsinline preload="metadata" poster="https://files.s-anand.net/images/2026-11-23-annotated-push-ups.avif" width="1600" height="1200" style="max-width: 100%; height: auto;">
  <source src="https://media.s-anand.net/2026-11-push-ups/2026-11-push-ups-summary.webm" type="video/webm">
  <a href="https://media.s-anand.net/2026-11-push-ups/2026-11-push-ups-summary.webm">Video</a>
</video>

Learning:

- My depth is great (100/100)
- My body line is terrible (39/100). I need to keep hips on the shoulder-to-ankle line.

I was sagging on 7 Nov, improved by 11 Nov, then over-corrected to a pike by 15 Nov.

Meta-learnings:

- [RTMPose](https://github.com/open-mmlab/mmpose/tree/dev-1.x/projects/rtmpose) was the best standalone model, but an ensemble worked better.
- You don't need to know computer vision. Imagination and asking helps more, sometimes.
