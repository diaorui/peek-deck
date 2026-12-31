---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-31T16:39:34.899375+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- videos
- repositories
- news
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 31, 2026 16:39 UTC):** Top headline: "N.S.A. Warns of A.I.’s Threat to Encryption for Messaging, Banking and More" (The New York Times).

**Last Updated:** December 31, 2026 at 16:39 UTC  
**HTML Version:** [ai.html](https://peekdeck.ruidiao.dev/ai.html)

---

## Table of Contents

1. [Reddit: r/artificial](#reddit-rartificial)
2. [Google News: "ai"](#google-news-ai)
3. [HackerNews: "ai"](#hackernews-ai)
4. [YouTube Videos: "ai"](#youtube-videos-ai)
5. [HuggingFace Models: 🔥 Trending](#huggingface-models--trending)
6. [HuggingFace Papers: 🔥 Trending](#huggingface-papers--trending)
7. [GitHub Repositories: "ai"](#github-repositories-ai)

---

## Reddit: r/artificial

**[Anthropic S-1: $216bn of staff equity, $160bn still to grant](https://www.reddit.com/r/artificial/comments/1xycep1/anthropic_s1_216bn_of_staff_equity_160bn_still_to/)**

Anthropic's amended filing shows employee options and RSUs worth more than three times the IPO itself, plus a reserve for future hires. Every other startup now writes offer letters against that.

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 1mo ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 1mo ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

1mo ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

1mo ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 1mo ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

1mo ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

1mo ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

1mo ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

1mo ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 1mo ago

---

---

## Google News: "ai"

**[N.S.A. Warns of A.I.’s Threat to Encryption for Messaging, Banking and More](https://www.nytimes.com/2026/12/30/us/politics/ai-encryption-nsa-warning.html)**

The New York Times • 18h ago

---

**[NSA, CISA Urge Immediate Action on 3 Cryptographic Systems After AI Discoveries](https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html)**

NIST will disallow new P-256 and Ed25519 signatures and P-256 key establishment after 2027, eight years earlier than planned.

The Hacker News • 14h ago

---

**[AI Threatens Encryption Standards Used by Millions of Businesses, NSA Warns](https://www.yahoo.com/news/science/articles/ai-threatens-encryption-standards-used-155437881.html)**

NSA and AI labs warn of cryptographic flaws in DSA and legacy algorithms, urging organizations to begin post-quantum migration now.

Yahoo • 44m ago

---

**[Google treated consent as a ‘speed bump’ in the AI race – a $1bn miscalculation](https://www.theguardian.com/technology/2026/dec/31/google-ai-schools-consent)**

In its hasty endeavor to lift Gemini out of the underdog position, the tech giant steamrollered users’ consent

The Guardian • 4h ago

---

**[Hacker steals Google's powerful AI code, feds search for attacker](https://www.npr.org/2026/12/30/nx-s1-6096162/hacker-steals-googles-powerful-ai-code-feds-search-for-attacker)**

Software that powers Gemini AI taken after Google employee credential were swiped in cyber attack

NPR • 23h ago

---

**[Google says the Gemini hack was material. It hasn’t said why](https://news.google.com/rss/articles/CBMimwFBVV95cUxOUnZtSzNpYjdRMEpVd0VTSjlKaGlxR2xzYjFJX1dQYXFnN1Nwcy04Q1BFaW9aZ2VDWkNkREJwSFNDZ3U1NG5aT3F3Z1VWMWRjLTd3TmFtdHJkeWVLMl9XM0JTblF4NEpaMm5zQlpTQUNSQVNwWVNjU0l5VWppR2FPc29qY2xmbEFmdFpLcHlUdzNlWGRWU0JYWnFQb9IBoAFBVV95cUxPMVktdUdyS2RUbG9USjlUMDd5SW9hd1o0My0zZ2NscUN2bVBGLWdic2VTekJFbnp6aE9zVnBaSHozM1U0YjBPdXc2Z1JJbFJpeExGNTRMa2xZRUdqSFhCNGdjajJCMUlkNWdyYnE1ZGFoV0phX0trd2lqaHhMaUlCNDNITi12VUFqanYwZWdWZEhia1drMm1tdm5MQTh2c3gw?oc=5)**

CNBC • 23h ago

---

**[BIGGEST stories of 2026; AI, Jensen Huang, rise of leftist politicians | RISING](https://thehill.com/video-clips/biggest-stories-of-2026-ai-jensen-huang-rise-of-leftist-politicians-rising-atcmppys_ts/)**

The Hill • 1h ago

---

**[Private Credit Finds Opportunity in the AI Boom That Rattled It](https://www.bloomberg.com/news/articles/2026-12-31/private-credit-finds-opportunity-in-the-ai-boom-that-rattled-it)**

Bloomberg.com • 36m ago

---

**[If AI Can Make Cuba Great Again, Why Do Socialists Hate AI?](https://www.newsweek.com/why-socialists-hate-ai-cuba-grimes-alexandr-wang-12903639)**

Untangling the strange ties between Meta’s AI chief, Cuba’s president, the DSA, Grimes—and the end of capitalism.

Newsweek • 39m ago

---

**[‘Our deep soul need for intimacy gets buried by AI rubble’: Andrew Garfield on cults, daddies and doomsday](https://www.theguardian.com/film/2026/dec/31/andrew-garfield-simon-rich-artificial-interview-ai-sam-altman)**

Garfield plays OpenAI head Sam Altman in Artificial, Simon Rich’s extraordinary story of the tech titan’s rise to power. They talk about vampirism, recipes and the ‘glacial’ speed of awareness about the AI apocalypse

The Guardian • 11h ago

---

---

## HackerNews: "ai"

**[Sony updates PlayStation privacy policy with AI rules users can't opt out of](https://news.ycombinator.com/item?id=51102198)**

Sony has updated the PlayStation Privacy Policy to say it may use players' personal information to train AI and machine learning models. The rules took effect in late September, yet many users were only emailed nearly three months later, and there is no dedicated way to opt out.

⬆️ 725 • 💬 423 • 2d ago • [Notebookcheck](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html)

---

**[SpaceX used Anthropic AI to train Grok](https://news.ycombinator.com/item?id=51121955)**

⬆️ 548 • 💬 437 • 22h ago • [nytimes.com](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html)

---

**[Every "rogue AI" incident was prompted to go rogue](https://news.ycombinator.com/item?id=51098769)**

◆ Emerald Pages ◆ AI & Accountability Not One Case: How Every Single “Rogue AI” Incident Was Prompted to Go Rogue Emerald Book Publication December 25, 2026 8 min read There has never been a single documented case of an AI system acting against its instructions. Every headline-making incident traces back to a human-written prompt,

⬆️ 474 • 💬 248 • 2d ago • [Emerald Book – Connecting You to the Black Economy](https://emeraldbook.org/news/dec-2526-2/)

---

**[Sri Lankan 'academy' trains hundreds to flood Britain with AI-generated hate](https://news.ycombinator.com/item?id=51130327)**

⬆️ 392 • 💬 399 • 7h ago • [tamilguardian.com](https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite)

---

**[Show HN: Trapman – Endless honeypot maze for AI attack agents like ARTEX](https://news.ycombinator.com/item?id=51102137)**

Endless honeypot maze for AI attack agents. Contribute to colombo-77/Trapman development by creating an account on GitHub.

⬆️ 197 • 💬 54 • 2d ago • [GitHub](https://github.com/colombo-77/trapman)

---

**[Nobody asked for this AI future](https://news.ycombinator.com/item?id=51123733)**

Few people outside the bubble want the world the AI labs are promising, even if everything goes right. Expect 2027 to bring a massive backlash.

⬆️ 196 • 💬 217 • 20h ago • [natesilver.net](https://www.natesilver.net/p/nobody-asked-for-this-ai-future)

---

**[California outlaws free AI tools that won't tag your pictures](https://news.ycombinator.com/item?id=51129875)**

Lawmakers were warned that a screenshot can wipe the tag off a fake, and that a real photo can end up wearing one. They liked the idea anyway.

⬆️ 169 • 💬 83 • 8h ago • [Reclaim The Net: Free Speech, Privacy, Digital Rights](https://reclaimthenet.org/california-outlaws-ai-tools-without-image-tagging)

---

**[Mistral AI discloses breach, asks users to rotate credentials](https://news.ycombinator.com/item?id=51091536)**

Paris-based artificial intelligence (AI) company Mistral AI notified customers of a security breach after attackers accessed their Vibe sandboxes in early November.

⬆️ 168 • 💬 27 • 2d ago • [BleepingComputer](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/)

---

**[AI is making everything sound the same](https://news.ycombinator.com/item?id=51099528)**

⬆️ 156 • 💬 82 • 2d ago • [thereader.mitpress.mit.edu](https://thereader.mitpress.mit.edu/ai-is-making-everything-sound-the-same/)

---

**[AI artist crash: Spotify biggest AI acts lost 68% of their listeners in 6 months](https://news.ycombinator.com/item?id=51113632)**

The biggest AI artists on Spotify lost two thirds of their listeners between June and December 2026: 14.3 million down to 4.9 million. Who fell furthest, who held on, and the one that grew.

⬆️ 116 • 💬 132 • 1d ago • [soullessmusic.com](https://soullessmusic.com/articles/biggest-ai-artists-december-2026)

---

---

## YouTube Videos: "ai"

**[I Spoke to 100+ AI Experts, Here are My 2027 Predictions](https://www.youtube.com/watch?v=TmfS7265uGg)**

Here are my AI predictions for 2027: seven calls on what's next for maths, humanoid robots, the AI boom and cancer. What will ...

📺 The Beyond Tomorrow Podcast with Julian Issa

👁️ 52K • 👍 221 • 💬 79 • ⏱️ 13:51 • 1d ago

---

**[The AI That Enslaved Humanity 10,000 Years Before Dune](https://www.youtube.com/watch?v=tyJ3pUa5sJY)**

Omnius, the AI that enslaved humanity 10000 years before Dune, ruled 500 worlds of thinking machines. This is how it rose, and ...

📺 Golden Path Studios

👁️ 13K • 👍 109 • 💬 19 • ⏱️ 21:35 • 1d ago

---

**[What Neil deGrasse Tyson Thinks AI Can&#39;t Do | Sam Harris](https://www.youtube.com/watch?v=dYzvXaHegIQ)**

This is only the first part of the conversation. Get the full episode at https://www.samharris.org/subscribe Sam Harris speaks with ...

📺 Sam Harris

👁️ 385K • 👍 4K • 💬 1K • ⏱️ 14:29 • 1d ago

---

**[AI Just Made The Biggest Discovery In Human History.](https://www.youtube.com/watch?v=MGY9Xyy5I88)**

An anonymous GitHub account has posted an 18-million-line computer proof that claims a big piece of the Langlands program, ...

📺 In the Loop AI

👁️ 396K • 👍 7K • 💬 1K • ⏱️ 13:19 • 1d ago

---

**[AI in 2027 May Lead to 300 Years Leap](https://www.youtube.com/watch?v=BNeLyBbdevg)**

Three days before 2027, artificial intelligence crossed a threshold that barely existed twelve months ago: live voice-driven desktop ...

📺 New Horizons

👁️ 619K • 👍 4K • 💬 251 • ⏱️ 23:33 • 2d ago

---

**[AI Just Exposed a Nobel Prize Winner](https://www.youtube.com/watch?v=NiBgMupz1wM)**

In 2024, David Baker won the Nobel Prize in Chemistry for his pioneering work in protein design. Two years later, a small AI ...

📺 Mr. Gulfstream

👁️ 63K • 👍 725 • 💬 131 • ⏱️ 24:39 • 1d ago

---

**[BLACKOUTS, JOB LOSSES AND BANKS GOING DARK – WHAT AI COULD BRING IN 2027 – w/ Liron Shapira](https://www.youtube.com/watch?v=88npREHjlXY)**

Join this channel to get access to perks: https://www.youtube.com/channel/UCTWBp-39z6tvz4-LQB-Z_QA/join ...

📺 Mario Nawfal

👁️ 61K • 👍 1K • 💬 250 • ⏱️ 50:50 • 2d ago

---

**[Google’s secret AI code was just stolen. What now? | BBC News](https://www.youtube.com/watch?v=xNprT8uuWk0)**

Google said on Tuesday that hackers have stolen copies of the code behind two of its cutting-edge AI models after a ...

📺 BBC News

👁️ 1.6M • 👍 7K • 💬 2K • ⏱️ 8:50 • 21h ago

---

**[Nora AI&#39;s 2027 Predictions Are Scaring People](https://www.youtube.com/watch?v=OT-m1593E20)**

Nora and Emma AI from Nuance Labs 2027 Predictions. They are freaking some people out because they said your days are ...

📺 Sling and Stone

👁️ 154K • 👍 4K • 💬 847 • ⏱️ 18:33 • 1d ago

---

**[Did AI Just Make the Biggest Math Breakthrough in History?!](https://www.youtube.com/watch?v=wppnMmDReNc)**

An anonymous GitHub account just uploaded 18 MILLION lines of code claiming to solve some of the biggest problems in ...

📺 AI Copium

👁️ 366K • 👍 4K • 💬 753 • ⏱️ 11:01 • 1d ago

---

---

## HuggingFace Models: 🔥 Trending

**[TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)**

*Telegram Messenger*

`automatic-speech-recognition`

⬇️ 0 • ❤️ 3,592 • 2d ago

---

**[MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)**

*OpenBMB*

`any-to-any` `35.9B`

⬇️ 702 • ❤️ 920 • 5h ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 19,361 • ❤️ 1,219 • 4d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 620,206 • ❤️ 12,621 • 23d ago

---

**[MAGI-2](https://huggingface.co/sand-ai/MAGI-2)**

*Sand AI*

`text-to-video` `482.3B`

⬇️ 1,113 • ❤️ 667 • 2d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 106,653 • ❤️ 2,597 • 12d ago

---

**[neutts-mini-1](https://huggingface.co/neuphonic/neutts-mini-1)**

*Neuphonic*

`text-to-speech` `37.0M`

⬇️ 19,390 • ❤️ 986 • 2d ago

---

**[Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)**

*inclusionAI*

`image-text-to-text` `564.5B`

⬇️ 6,402 • ❤️ 657 • 2d ago

---

**[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)**

*Z.ai*

`image-text-to-text` `754.0B`

⬇️ 23,342 • ❤️ 1,452 • 11h ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 60,383 • ❤️ 3,295 • 10d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[MinerU2.5: A Decoupled Vision-Language Model for Efficient
  High-Resolution Document Parsing](https://huggingface.co/papers/2509.22186)**

*Junbo Niu, Zheng Liu, Zhuangcheng Gu et al. (61 authors)*

MinerU2.5, a 1.2B-parameter document parsing vision-language model, achieves state-of-the-art recognition accuracy with computational efficiency through a coarse-to-fine parsing strategy.

▲ 187 • 💬 3 • ⭐ 90,224 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.22186) • [💻 code](https://github.com/opendatalab/MinerU) • [🔗 project](https://opendatalab.github.io/MinerU/)

---

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 15 • 💬 1 • ⭐ 11,718 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 33 • 💬 3 • ⭐ 4,679 • 24d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 84 • 💬 5 • ⭐ 34,285 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Marlin: Recurrent KV Memory for Looped Language Models](https://huggingface.co/papers/2612.39723)**

*Konstantinos Sarantinos, Gregory Sarantinos*

🏢 Simeron AI

A parameter-free recurrent key-value memory mechanism aligns hidden states to the input embedding manifold and stores them in virtual prefix slots, enabling pretrained looped Transformers to perform multi-hop reasoning without chain-of-thought.

▲ 0 • 💬 0 • ⭐ 415 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.39723) • [💻 code](https://github.com/simeronAI/marlin)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 129 • 💬 10 • ⭐ 15,475 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[YiMu: Direct Your Avatar in Real Time with Versatile Control](https://huggingface.co/papers/2612.45409)**

*Yanghao Wang, Hongrui Wang, Dong Liang et al. (20 authors)*

🏢 YiMu

A family of interactive video generation models, starting with YiMu v1, enables real-time audiovisual avatar generation with synchronized speech and video controlled by text instructions.

▲ 112 • 💬 2 • ⭐ 112 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.45409) • [💻 code](https://github.com/YiMu-VidGen/YiMu) • [🔗 project](https://yimu-vidgen.github.io/v1/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 179 • 💬 6 • ⭐ 128,042 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 96 • 💬 6 • ⭐ 1,838 • 10d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction](https://huggingface.co/papers/2604.27393)**

*Junbo Cui, Bokai Xu, Chongyi Wang et al. (36 authors)*

🏢 OpenBMB

MiniCPM-o 4.5 enables real-time full-duplex multimodal interaction through Omni-Flow, a unified streaming framework that aligns inputs and outputs temporally for simultaneous perception and response.

▲ 70 • 💬 4 • ⭐ 27,896 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.27393) • [💻 code](https://github.com/OpenBMB/MiniCPM-o) • [🔗 project](https://huggingface.co/openbmb/MiniCPM-o-4_5)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 43.0k • 🔱 3.3k • 2d ago

---

**[the-shop/mitnc](https://github.com/the-shop/mitnc)**

MIT + No Capture License (MITNC-1.1): MIT-style permissive license excluding Controlled Groups that impose asymmetric AI research restrictions or VIP gating

⭐ 26.6k • 🔱 772 • 3d ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 10.0k • 🔱 1.1k • 3d ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 8.4k • 🔱 1.4k • 11m ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 8.4k • 🔱 181 • 1h ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 8.2k • 🔱 1.3k • 13h ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 7.4k • 🔱 949 • 2d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 5.4k • 🔱 516 • 23h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 5.0k • 🔱 281 • 11d ago

---

**[DeadInternetStudios/wet-pixels](https://github.com/DeadInternetStudios/wet-pixels)**

Pixel art, solved. With dynamic lighting. An AI agent skill and Python toolkit for any game engine, with real-time 3D lighting and weather in Godot.

`Python` `2d-graphics` `agent-skills` `ai-agents` `aseprite` `claude-code`

⭐ 3.6k • 🔱 219 • 22h ago

---

---

*Generated by PeekDeck - A glance is all you need*
