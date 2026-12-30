---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-30T13:03:14.991961+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- news
- social
- videos
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 30, 2026 13:03 UTC):** Top headline: "At Private Retreat, Meta A.I. Chief Called Humans ‘Retards’ Whom A.I. Will Supplant" (The New York Times).

**Last Updated:** December 30, 2026 at 13:03 UTC  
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

**[At Private Retreat, Meta A.I. Chief Called Humans ‘Retards’ Whom A.I. Will Supplant](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html)**

The New York Times • 14h ago

---

**[Meta AI chief apologizes after using a slur to describe ‘stupid’ humans](https://www.cnn.com/2026/12/30/business/meta-ai-chief-alexandr-wang-apology-hnk)**

The head of artificial intelligence at Meta apologized on Tuesday for remarks he made at a private event, in which he reportedly used a slur to disparage human intelligence in comparison to AI.

CNN • 7h ago

---

**[Meta AI Chief Apologizes for ‘Totally Dumb’ Remarks to Founders](https://www.bloomberg.com/news/articles/2026-12-30/meta-ai-chief-apologizes-for-totally-dumb-remarks-to-founders)**

Bloomberg.com • 8h ago

---

**[Hacker stole Gemini 4 AI code in Christmas intrusion, Google says](https://apnews.com/article/google-ai-hack-cyber-a51f30e04f8287febea1b03cefcbf938)**

AP News • 2h ago

---

**[Google says hacker stole code of two Gemini AI models in data breach](https://www.reuters.com/technology/google-says-attacker-stole-code-two-gemini-ai-models-testing-environment-breach-2026-12-29/)**

Reuters • 14h ago

---

**[Google says cutting-edge AI code stolen in Christmas hack](https://www.bbc.com/news/articles/cw3dd82971jgo)**

The breach adds to a wave of cyber-attacks that have been linked to the rise of advanced new AI systems.

BBC • 9h ago

---

**[Nvidia funded an explosion of AI companies — now it might leave them hanging](https://www.theverge.com/ai-artificial-intelligence/1063028/nvidia-neocloud-coreweave-financing)**

Neoclouds looming on the horizon.

The Verge • 3m ago

---

**[AI will bring ‘magical’ medical advances in 2027 but humans run risk of losing control, says expert](https://www.theguardian.com/technology/2026/dec/30/ai-will-bring-magical-medical-advances-in-2027-but-humans-risk-of-losing-control-mustafa-suleyman)**

Microsoft AI CEO Mustafa Suleyman predicts major ‘loss of control’ incident as advanced agents start operating from laptops

The Guardian • 1h ago

---

**[Confessions of an AI-Obsessed CEO](https://www.theatlantic.com/ideas/2026/12/future-ai-work-ceo/689964/)**

The Atlantic • 1h ago

---

**[AI money, old-school luxury watches](https://www.axios.com/2026/12/30/ai-boom-luxury-watches)**

Axios • 2h ago

---

---

## HackerNews: "ai"

**[US launches airstrikes on Cuba](https://news.ycombinator.com/item?id=51083354)**

⬆️ 1153 • 💬 2390 • 2d ago • [apnews.com](https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1)

---

**[Sony updates PlayStation privacy policy with AI rules users can't opt out of](https://news.ycombinator.com/item?id=51102198)**

Sony has updated the PlayStation Privacy Policy to say it may use players' personal information to train AI and machine learning models. The rules took effect in late September, yet many users were only emailed nearly three months later, and there is no dedicated way to opt out.

⬆️ 712 • 💬 410 • 1d ago • [Notebookcheck](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html)

---

**[Every "rogue AI" incident was prompted to go rogue](https://news.ycombinator.com/item?id=51098769)**

◆ Emerald Pages ◆ AI & Accountability Not One Case: How Every Single “Rogue AI” Incident Was Prompted to Go Rogue Emerald Book Publication December 25, 2026 8 min read There has never been a single documented case of an AI system acting against its instructions. Every headline-making incident traces back to a human-written prompt,

⬆️ 468 • 💬 238 • 1d ago • [Emerald Book – Connecting You to the Black Economy](https://emeraldbook.org/news/dec-2526-2/)

---

**[Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023](https://news.ycombinator.com/item?id=51073598)**

Nvidia's AI chips used an estimated 6–9% of the world's extreme ultraviolet (EUV) lithography capacity in 2026, up from about 1% in 2023.

⬆️ 437 • 💬 345 • 2d ago • [Epoch AI](https://epoch.ai/data-insights/nvidia-euv-capacity-share)

---

**[SomebodyGPT – Humans Replace AI](https://news.ycombinator.com/item?id=51086663)**

Slower, moodier and wrong more often. Ask it anything, or be the upgrade.

⬆️ 400 • 💬 181 • 2d ago • [Somebody](https://somebodygpt.com/)

---

**[AI debt insurance cost surges to record level](https://news.ycombinator.com/item?id=51077249)**

⬆️ 238 • 💬 166 • 2d ago • [ft.com](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de)

---

**[AI in 2050: Three obsessions and a utopia](https://news.ycombinator.com/item?id=51079804)**

Professor Bernhard Schölkopf FRS looks to the future of AI.

⬆️ 186 • 💬 160 • 2d ago • [royalsociety.org](https://royalsociety.org/opinions/2026/12/ai-in-2050-three-obsessions-and-a-utopia/)

---

**[Mistral AI discloses breach, asks users to rotate credentials](https://news.ycombinator.com/item?id=51091536)**

Paris-based artificial intelligence (AI) company Mistral AI notified customers of a security breach after attackers accessed their Vibe sandboxes in early November.

⬆️ 168 • 💬 27 • 1d ago • [BleepingComputer](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/)

---

**[AI is making everything sound the same](https://news.ycombinator.com/item?id=51099528)**

⬆️ 155 • 💬 81 • 1d ago • [thereader.mitpress.mit.edu](https://thereader.mitpress.mit.edu/ai-is-making-everything-sound-the-same/)

---

**[Show HN: Trapman – Endless honeypot maze for AI attack agents like ARTEX](https://news.ycombinator.com/item?id=51102137)**

Endless honeypot maze for AI attack agents. Contribute to colombo-77/Trapman development by creating an account on GitHub.

⬆️ 140 • 💬 36 • 1d ago • [GitHub](https://github.com/colombo-77/trapman)

---

---

## YouTube Videos: "ai"

**[Altman adds prepper amenities to house; AI expert warns of ‘bleak future’](https://www.youtube.com/watch?v=N52YUbTi6JY)**

A surge in cyberattacks recently has disrupted government services and crippled the operations of major corporations across the ...

📺 CNN

👁️ 389K • 👍 2K • 💬 641 • ⏱️ 11:15 • 18h ago

---

**[What Neil deGrasse Tyson Thinks AI Can&#39;t Do | Sam Harris](https://www.youtube.com/watch?v=dYzvXaHegIQ)**

This is only the first part of the conversation. Get the full episode at https://www.samharris.org/subscribe Sam Harris speaks with ...

📺 Sam Harris

👁️ 233K • 👍 2K • 💬 718 • ⏱️ 14:29 • 18h ago

---

**[Ex-Anthropic Researcher: The Most Dangerous AI Moment Is Coming](https://www.youtube.com/watch?v=uQsSd-LRXEU)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Jeffrey ...

📺 Library Of Wealth

👁️ 93K • 👍 590 • 💬 139 • ⏱️ 22:11 • 1d ago

---

**[AI DOOMSDAY: Nobel prize winner details what he&#39;s WORRIED ABOUT](https://www.youtube.com/watch?v=2sw2yBCiCWA)**

Nobel prize winner Daron Acemoglu analyzes stark AI doomsday warnings, potential cybersecurity risks and why current AI ...

📺 Fox Business

👁️ 74K • 👍 389 • 💬 174 • ⏱️ 9:24 • 1d ago

---

**[Hacker Steals Google Gemini AI Code](https://www.youtube.com/watch?v=MysksTXEXAs)**

Alphabet Inc.'s Google says a hacker breached its cloud-testing environment and stole copies of code for Google's Gemini 4 ...

📺 Bloomberg Television

👁️ 229K • 👍 1K • 💬 268 • ⏱️ 4:31 • 15h ago

---

**[AI is Exposing Science Fraud — But it Gets Worse](https://www.youtube.com/watch?v=To98riSlL3A)**

Full free story at StayCuriousMetabolism.com - December 30, 2026, entitled “AI Is Exposing Scientific Fraud. But the Problem ...

📺 Nick Norwitz MD PhD

👁️ 523 • 👍 65 • 💬 5 • ⏱️ 1:25 • 21m ago

---

**[‘We can create beings that aren&#39;t the results of evolution’: Hinton on AI](https://www.youtube.com/watch?v=8VaxRMgN2EM)**

ABC News' George Stephanopoulos interviews Geoffrey Hinton, the scholar known as the “godfather of AI,” on “This Week.

📺 ABC News

👁️ 842K • 👍 6K • 💬 2K • ⏱️ 10:48 • 2d ago

---

**[4 Completely Free &amp; Unlimited AI Video Generators | NO Limit, No Watermark, No Sign-in](https://www.youtube.com/watch?v=u1VbK5340B8)**

Stop paying for Higgsfield! You don't need another expensive subscription to make cinematic AI videos. In this video, I show you 4 ...

📺 Lunexa Ai

👁️ 27K • 👍 654 • 💬 377 • ⏱️ 20:19 • 23h ago

---

**[The Most Important AI Stories of 2026](https://www.youtube.com/watch?v=zVrcMZuhml0)**

2026 was a massive transitional year for AI, shaped by safety shocks, new public voices, and a growing tension between the labs ...

📺 The AI Daily Brief: Artificial Intelligence News

👁️ 4K • 👍 65 • 💬 3 • ⏱️ 25:11 • 1d ago

---

**[Give Me 18 Minutes and You’ll Be Ready for AI in 2027](https://www.youtube.com/watch?v=pIHG29aMboU)**

Free 2027 playbook, with 14 prompts to copy: https://stayingahead.com/see-2027-coming Elon Musk says 2027 will be "even ...

📺 Vaibhav Sisinty

👁️ 219K • 👍 2K • 💬 110 • ⏱️ 16:33 • 22h ago

---

---

## HuggingFace Models: 🔥 Trending

**[TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)**

*Telegram Messenger*

`automatic-speech-recognition`

⬇️ 0 • ❤️ 2,518 • 22h ago

---

**[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)**

*Z.ai*

`text-generation` `754.0B`

⬇️ 19,682 • ❤️ 1,381 • 6d ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 17,366 • ❤️ 1,067 • 3d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 99,263 • ❤️ 2,458 • 11d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 600,651 • ❤️ 12,397 • 22d ago

---

**[MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)**

*OpenBMB*

`any-to-any` `35.9B`

⬇️ 43 • ❤️ 563 • 6h ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 57,587 • ❤️ 3,209 • 9d ago

---

**[neutts-mini-1](https://huggingface.co/neuphonic/neutts-mini-1)**

*Neuphonic*

`text-to-speech` `37.0M`

⬇️ 14,764 • ❤️ 847 • 23h ago

---

**[MAGI-2](https://huggingface.co/sand-ai/MAGI-2)**

*Sand AI*

`text-to-video` `482.3B`

⬇️ 80 • ❤️ 564 • 1d ago

---

**[Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)**

*Tencent*

`image-text-to-text` `220.3B`

⬇️ 9,351 • ❤️ 707 • 6d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[MinerU2.5: A Decoupled Vision-Language Model for Efficient
  High-Resolution Document Parsing](https://huggingface.co/papers/2509.22186)**

*Junbo Niu, Zheng Liu, Zhuangcheng Gu et al. (61 authors)*

MinerU2.5, a 1.2B-parameter document parsing vision-language model, achieves state-of-the-art recognition accuracy with computational efficiency through a coarse-to-fine parsing strategy.

▲ 186 • 💬 3 • ⭐ 89,253 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.22186) • [💻 code](https://github.com/opendatalab/MinerU) • [🔗 project](https://opendatalab.github.io/MinerU/)

---

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 15 • 💬 1 • ⭐ 11,517 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 32 • 💬 3 • ⭐ 4,505 • 23d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 84 • 💬 5 • ⭐ 34,013 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 125 • 💬 10 • ⭐ 15,258 • 29d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 96 • 💬 6 • ⭐ 1,759 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 178 • 💬 6 • ⭐ 127,903 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[LLaDA3.0-Live: Listening, Speaking, and Delegating in Real-Time Full Duplex](https://huggingface.co/papers/2612.44721)**

*Haoxing Chen, Kun Chen, Xueyi Chen et al. (38 authors)*

🏢 inclusionAI

We introduce LLaDA3.0-Live, an open-source full-duplex speech-to-speech model integrating a streaming audio encoder, a 7.9B mixture-of-experts language backbone Thinker (1.3B active), and an expressive streaming audio decoder (Talker). Designed for real-time interaction, it aligns perception, generation, and delegation along a unified causal timeline to handle pauses, backchannels, and interruptions. For advanced delegation such as search and computer-use agents, it decouples dialogue from background execution and information integration. To reduce latency, Thinker jointly optimizes autoregressive and block diffusion objectives in a shared backbone for self-speculative decoding, while Talker achieves ~10~ms first-frame latency with fine-grained control over prosody, emotion, dialects, and paralinguistics. LLaDA3.0-Live scores 94.3 on the Artificial Analysis Intelligence Index Conversational Dynamics benchmark (600~ms interruption and 990~ms resumption latencies) and 53 on Full-Duplex-Bench v3, while surpassing GPT-Realtime-2 in streaming speech synthesis quality.

▲ 77 • 💬 1 • ⭐ 153 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.44721) • [💻 code](https://github.com/inclusionAI/LLaDA3.0-Live) • [🔗 project](https://www.inclusion-ai.org/LLaDA-Research/blog/llada3-live/)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 85 • 💬 2 • ⭐ 86,094 • 40mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://huggingface.co/papers/2612.41456)**

*Yiran Guan, Cheng Wang, Yuhan Liu et al. (8 authors)*

🏢 H-EmbodVis

Uspace is a native multimodal large language model that unifies streaming spatial reasoning and 3D reconstruction by decoding per-frame depth and camera pose from hidden states while answering spatial questions and deciding when to respond, aided by a temporal vision encoder called StreamLink.

▲ 100 • 💬 3 • ⭐ 137 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.41456) • [💻 code](https://github.com/H-EmbodVis/Uspace) • [🔗 project](https://h-embodvis.github.io/Uspace/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 42.3k • 🔱 3.2k • 1d ago

---

**[the-shop/mitnc](https://github.com/the-shop/mitnc)**

MIT + No Capture License (MITNC-1.1): MIT-style permissive license excluding Controlled Groups that impose asymmetric AI research restrictions or VIP gating

⭐ 26.2k • 🔱 755 • 2d ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 9.8k • 🔱 1.1k • 2d ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 8.2k • 🔱 1.3k • 2h ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 7.9k • 🔱 174 • 45m ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 7.9k • 🔱 1.3k • 1d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 7.3k • 🔱 932 • 1d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 5.1k • 🔱 485 • 9h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.9k • 🔱 281 • 9d ago

---

**[jasersandi/AI-Girlfriend-Photo-Video-Generator](https://github.com/jasersandi/AI-Girlfriend-Photo-Video-Generator)**

AI girlfriend photo & video generator: create your own AI girlfriend or boyfriend, chat, and ask for custom photos and short videos. Realistic or anime, uncensored for 18+. Start free: https://dchai.in/g/github.com/sn

`9anime` `ai-futa-generator` `ai-girfriend-call` `ai-waifu` `aigirl`

⭐ 4.2k • 🔱 11 • 14d ago

---

---

*Generated by PeekDeck - A glance is all you need*
