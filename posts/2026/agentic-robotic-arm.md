---
title: Agentic Robotic Arm
date: 2026-12-23T21:40:35+08:00
categories:
- llms
description: I used Gemini and Claude Code to connect a LewanSoul xArm 1S to my laptop and get it moving. While I was out, the arm danced, did aerobics, and picked up my cycle light on camera.
tags: [ai-coding-agents, claude-code]
---

I bought a [LewanSoul Robot Arm](https://www.amazon.sg/dp/B0CHY63V9P) in May - for this year's ["Build a robot" goal](https://www.s-anand.net/blog/my-year-in-2025/).

I waited until today - the _last_ day I could actally do something (since I'm traveling tomorrow) - to get started.

This was intentional.

1. I'm lazy.
2. Agents are getting smarter.

This evening, I realized it was my last chance to cross of an annual goal, so I dictated to Gemini:

> I have a LewanSoul xArm 1S robotic arm. Guide me step by step on how I can connect it to my laptop so that a coding agent like Claude Code can control it and do interesting things with it... Focus on the hardware and the prompts - that's where I need guidance.

I'm so hardware-naive that I had to take a picture and ask Gemini:

> Which washer goes where?

![](https://files.s-anand.net/images/2026-12-23-agentic-robotic-arm-washer.avif)

The answer happens to be:

1. Suction cup
2. Flat washer above it
3. Then the blue metal plate
4. Then the smaller split ring
5. Then the acorn nut with the dome on top

I connected arm the power, then to my laptop via USB, and told Claude if it could find the arm and do something with it.

> I have a LewanSoul xArm 1S connected to this laptop via USB and powered on.
>
> - Install what's needed to control the xArm 1S over USB HID (e.g. `xarm` / `ccourson/xArmServoController` `hidapi` in a uv venv?)
> - Write an agent-friendly CLI script to accept commands to move individual servos at specific speeds, etc.
> - Try moving all 6 servos, e.g. to a safe, upright neutral 'home' pose slowy

That's it - and here's what it did!

<video controls autoplay loop muted playsinline preload="metadata" poster="https://files.s-anand.net/pages/xarm1/img/look.avif" width="1600" height="1200" style="max-width: 100%; height: auto;">
  <source src="http://media.s-anand.net/2026-12-23-xarm1/hello.webm" type="video/webm">
  <a href="https://files.s-anand.net/pages/xarm1/">See the robotic arm in action</a>
</video>

I also pointed my webcam at the arm so it could see it and take videos.

> Also, I've pointed my C922 laptop camera at the arm. See if you are able to see the movement yourself and test it out.
>
> My aim is to record a video of the arm doing interesting things. Record a few.

Then I stepped out for dinner and watched a [movie](https://en.wikipedia.org/wiki/O.M:_Operation_Mole).

In the meantime, the arm danced, picked up my cycle light, performed aerobics, all in front of a webcam that was recording it.

[**See the full video story**](https://files.s-anand.net/pages/xarm1/)
