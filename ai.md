---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2027-01-01T03:07:28.726044+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- news
- repositories
- videos
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Jan 01, 2027 03:07 UTC):** Top headline: "How Elon Musk Copied Anthropic’s A.I. and Got Caught" (The New York Times).

**Last Updated:** January 01, 2027 at 03:07 UTC  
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

**[How Elon Musk Copied Anthropic’s A.I. and Got Caught](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html)**

The New York Times • 1d ago

---

**[Workers Aren’t Ready for What’s About to Happen to Their Jobs](https://www.theatlantic.com/ideas/2026/12/future-ai-work-ceo/689964/)**

The Atlantic • 1d ago

---

**[Denver restaurant owner says AI images suspected in dine-and-dash](https://www.cbsnews.com/colorado/news/denver-restaurant-dine-dash-ai-images/)**

Imagine serving a table of customers, only to realize they've left without paying.

CBS News • 1h ago

---

**[My Top 3 Under-the-Radar AI Stocks for 2027](https://finance.yahoo.com/technology/ai/articles/top-3-under-radar-ai-162102018.html)**

Cerebras, SentinelOne, and GitLab are three under-the-radar stocks that could have big years in 2027.

Yahoo Finance • 10h ago

---

**[Is Nvidia Still the Best AI Stock to Own?](https://www.fool.com/investing/2026/12/31/is-nvidia-still-the-best-ai-stock-to-own/)**

The chip giant may be mired in controversy right now, but it continues to push the envelope in AI.

The Motley Fool • 8h ago

---

**[Michael Burry Thinks AI’s Biggest Boom Is Already Over — Nvidia Is at the Center of His Warning](https://finance.yahoo.com/technology/ai/articles/michael-burry-thinks-ai-biggest-013004675.html)**

Quick Read Michael Burry warned that Nvidia and the broader AI industry could face years of losses as massive infrastructure spending, complex financing arrangements and questions about future demand expose weaknesses in the AI boom. Burry argues that AI companies...

Yahoo Finance • 24m ago

---

**[Exclusive: Meta AI Chief Apologizes to Employees Over Leaked Remarks](https://www.theinformation.com/briefings/exclusive-meta-ai-chief-apologizes-employees-leaked-remarks)**

Meta Platforms’ Chief AI Officer Alexandr Wang told employees that he doesn’t believe humans are “stupid or replaceable” in an internal apology over remarks he made at a private AI gathering that were  reported  by The New York Times. 

 “I wouldn’t be here helping build personal superintelligence if I didn’t believe in its positive impact on the world,” Wang wrote in a Wednesday post to

The Information • 8h ago

---

**[At Private Retreat, Meta A.I. Chief Called Humans ‘Retards’ Whom A.I. Will Supplant](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html)**

The New York Times • 2d ago

---

**[Meta A.I. Chief Apologizes to Colleagues for Comments About A.I. and Human Workers](https://www.nytimes.com/2026/12/31/science/meta-ai-chief-apologizes.html)**

The New York Times • 1h ago

---

**[An “AI Chernobyl” looks horrifyingly plausible](https://www.economist.com/leaders/2026/12/30/an-ai-chernobyl-looks-horrifyingly-plausible)**

The Economist • 1d ago

---

---

## HackerNews: "ai"

**[Sony updates PlayStation privacy policy with AI rules users can't opt out of](https://news.ycombinator.com/item?id=51102198)**

Sony has updated the PlayStation Privacy Policy to say it may use players' personal information to train AI and machine learning models. The rules took effect in late September, yet many users were only emailed nearly three months later, and there is no dedicated way to opt out.

⬆️ 726 • 💬 423 • 2d ago • [Notebookcheck](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html)

---

**[SpaceX used Anthropic AI to train Grok](https://news.ycombinator.com/item?id=51121955)**

⬆️ 560 • 💬 445 • 1d ago • [nytimes.com](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html)

---

**[Sri Lankan 'academy' trains hundreds to flood Britain with AI-generated hate](https://news.ycombinator.com/item?id=51130327)**

⬆️ 500 • 💬 512 • 17h ago • [tamilguardian.com](https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite)

---

**[Every "rogue AI" incident was prompted to go rogue](https://news.ycombinator.com/item?id=51098769)**

◆ Emerald Pages ◆ AI & Accountability Not One Case: How Every Single “Rogue AI” Incident Was Prompted to Go Rogue Emerald Book Publication December 25, 2026 8 min read There has never been a single documented case of an AI system acting against its instructions. Every headline-making incident traces back to a human-written prompt,

⬆️ 474 • 💬 248 • 2d ago • [Emerald Book – Connecting You to the Black Economy](https://emeraldbook.org/news/dec-2526-2/)

---

**[Show HN: Trapman – Endless honeypot maze for AI attack agents like ARTEX](https://news.ycombinator.com/item?id=51102137)**

Endless honeypot maze for AI attack agents. Contribute to colombo-77/Trapman development by creating an account on GitHub.

⬆️ 201 • 💬 60 • 2d ago • [GitHub](https://github.com/colombo-77/trapman)

---

**[Nobody asked for this AI future](https://news.ycombinator.com/item?id=51123733)**

Few people outside the bubble want the world the AI labs are promising, even if everything goes right. Expect 2027 to bring a massive backlash.

⬆️ 200 • 💬 227 • 1d ago • [natesilver.net](https://www.natesilver.net/p/nobody-asked-for-this-ai-future)

---

**[California outlaws free AI tools that won't tag your pictures](https://news.ycombinator.com/item?id=51129875)**

Lawmakers were warned that a screenshot can wipe the tag off a fake, and that a real photo can end up wearing one. They liked the idea anyway.

⬆️ 190 • 💬 99 • 19h ago • [Reclaim The Net: Free Speech, Privacy, Digital Rights](https://reclaimthenet.org/california-outlaws-ai-tools-without-image-tagging)

---

**[AI is making everything sound the same](https://news.ycombinator.com/item?id=51099528)**

⬆️ 156 • 💬 82 • 2d ago • [thereader.mitpress.mit.edu](https://thereader.mitpress.mit.edu/ai-is-making-everything-sound-the-same/)

---

**[Honest errors or fraud? AI audits of scientific papers raise host of questions](https://news.ycombinator.com/item?id=51139415)**

⬆️ 140 • 💬 102 • 5h ago • [science.org](https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions)

---

**[Researcher Used an iPhone Camera and AI to Reconstruct Sound from a Vinyl Record](https://news.ycombinator.com/item?id=51103500)**

The idea of reconstructing sound from photos of the grooves in a vinyl record is not new, but with AI, it's possible to achieve with just an iPhone and some software.

⬆️ 134 • 💬 101 • 2d ago • [PetaPixel](https://petapixel.com/2026/12/28/researcher-used-an-iphone-camera-and-ai-to-reconstruct-sound-from-a-vinyl-record/)

---

---

## YouTube Videos: "ai"

**[They’re Dumping the AI Bubble on Us](https://www.youtube.com/watch?v=XyAFQKIMbdo)**

Try Lovable here: https://link.lovable.dev/GUmxYmN. This video is sponsored by Lovable. After years of debate about an AI ...

📺 Casual Finance

👁️ 266K • 👍 4K • 💬 416 • ⏱️ 11:06 • 11h ago

---

**[I Spoke to 100+ AI Experts, Here are My 2027 Predictions](https://www.youtube.com/watch?v=TmfS7265uGg)**

Here are my AI predictions for 2027: seven calls on what's next for maths, humanoid robots, the AI boom and cancer. What will ...

📺 The Beyond Tomorrow Podcast with Julian Issa

👁️ 58K • 👍 241 • 💬 83 • ⏱️ 13:51 • 1d ago

---

**[Google&#39;s AI Hack Is Much Worse Than We Thought.](https://www.youtube.com/watch?v=aEWIJ3-Ah4Y)**

Google says a hacker got into a standalone cloud testing environment on Dec. 24 and 25, 2026, and used a weakness tied to an ...

📺 In the Loop AI

👁️ 151K • 👍 3K • 💬 689 • ⏱️ 13:33 • 15h ago

---

**[AI Just Made The Biggest Discovery In Human History.](https://www.youtube.com/watch?v=MGY9Xyy5I88)**

An anonymous GitHub account has posted an 18-million-line computer proof that claims a big piece of the Langlands program, ...

📺 In the Loop AI

👁️ 473K • 👍 8K • 💬 1K • ⏱️ 13:19 • 1d ago

---

**[What Neil deGrasse Tyson Thinks AI Can&#39;t Do | Sam Harris](https://www.youtube.com/watch?v=dYzvXaHegIQ)**

This is only the first part of the conversation. Get the full episode at https://www.samharris.org/subscribe Sam Harris speaks with ...

📺 Sam Harris

👁️ 440K • 👍 4K • 💬 1K • ⏱️ 14:29 • 2d ago

---

**[Meta’s AI Chief Reveals His DISGUSTING Views Of Humanity](https://www.youtube.com/watch?v=LEBv7leaj64)**

Leaked audio exposes Meta's Chief AI Officer Alexandr Wang's offensive insult toward humans, claiming AI will replace everyone ...

📺 The Young Turks

👁️ 118K • 👍 2K • 💬 1K • ⏱️ 12:10 • 23h ago

---

**[Google DeepMind Chief WARNS: We&#39;re NOT Ready For The Next Phase of AI](https://www.youtube.com/watch?v=nT8-eHxO_JM)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Google ...

📺 Neural Nutshell

👁️ 69K • 👍 485 • 💬 90 • ⏱️ 26:04 • 2d ago

---

**[I Played 13 AI-Generated Video Games – Here&#39;s What I Learned](https://www.youtube.com/watch?v=xmTz2CjlRJ4)**

You can now create entire video games using AI prompts — but are AI-generated games actually any good? In this video, I play ...

📺 Adamental Gaming

👁️ 219K • 👍 2K • 💬 787 • ⏱️ 36:08 • 2d ago

---

**[AI Just Exposed a Nobel Prize Winner](https://www.youtube.com/watch?v=NiBgMupz1wM)**

In 2024, David Baker won the Nobel Prize in Chemistry for his pioneering work in protein design. Two years later, a small AI ...

📺 Mr. Gulfstream

👁️ 90K • 👍 1K • 💬 205 • ⏱️ 24:39 • 2d ago

---

**[Train Your Own AI Today (Free, No Code)](https://www.youtube.com/watch?v=KO5OU85c_Ts)**

Business & Collaboration Inquiries: clayaicollab@gmail.com Everybody uses AI, and almost nobody has trained one. In this ...

📺 AI Castle

👁️ 21K • 👍 705 • ⏱️ 3:44 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)**

*Telegram Messenger*

`automatic-speech-recognition`

⬇️ 0 • ❤️ 3,760 • 2d ago

---

**[MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)**

*OpenBMB*

`any-to-any` `35.9B`

⬇️ 3,182 • ❤️ 960 • 16h ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 639,930 • ❤️ 12,688 • 23d ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 21,384 • ❤️ 1,243 • 5d ago

---

**[MAGI-2](https://huggingface.co/sand-ai/MAGI-2)**

*Sand AI*

`text-to-video` `482.3B`

⬇️ 1,919 • ❤️ 688 • 2d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 115,570 • ❤️ 2,610 • 13d ago

---

**[neutts-mini-1](https://huggingface.co/neuphonic/neutts-mini-1)**

*Neuphonic*

`text-to-speech` `37.0M`

⬇️ 22,587 • ❤️ 1,017 • 2d ago

---

**[Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)**

*inclusionAI*

`image-text-to-text` `564.5B`

⬇️ 7,607 • ❤️ 669 • 2d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 52,172,787 • ❤️ 5,457 • 2d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 63,506 • ❤️ 3,312 • 10d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[MinerU2.5: A Decoupled Vision-Language Model for Efficient
  High-Resolution Document Parsing](https://huggingface.co/papers/2509.22186)**

*Junbo Niu, Zheng Liu, Zhuangcheng Gu et al. (61 authors)*

MinerU2.5, a 1.2B-parameter document parsing vision-language model, achieves state-of-the-art recognition accuracy with computational efficiency through a coarse-to-fine parsing strategy.

▲ 187 • 💬 3 • ⭐ 90,593 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.22186) • [💻 code](https://github.com/opendatalab/MinerU) • [🔗 project](https://opendatalab.github.io/MinerU/)

---

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 15 • 💬 1 • ⭐ 11,782 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 33 • 💬 3 • ⭐ 4,733 • 25d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 85 • 💬 5 • ⭐ 34,383 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Marlin: Recurrent KV Memory for Looped Language Models](https://huggingface.co/papers/2612.39723)**

*Konstantinos Sarantinos, Gregory Sarantinos*

🏢 Simeron AI

A parameter-free recurrent key-value memory mechanism aligns hidden states to the input embedding manifold and stores them in virtual prefix slots, enabling pretrained looped Transformers to perform multi-hop reasoning without chain-of-thought.

▲ 1 • 💬 0 • ⭐ 446 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.39723) • [💻 code](https://github.com/simeronAI/marlin)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 129 • 💬 10 • ⭐ 15,531 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[SkyCUA: Towards Real-Time Computer-Use Agents](https://huggingface.co/papers/2612.48821)**

*Yuhan Guo, Pengfei Wang, Qiankun Shi et al. (10 authors)*

🏢 Accio

Computer-use agents rely on vision-language models to map screenshots to actions. Generating a reasoning trace before every click delays execution. We introduce SkyCUA, a dual-speed framework that learns direct action prediction while preserving explicit reasoning on a shared frozen backbone. First, learned thinking slots and structured heads let a fast policy predict clicks in one forward pass. Second, we distill a slow teacher's pre-action hidden state into the fast action slot so the fast policy can act without generating a rationale. Third, fast-slow collaboration routes difficult steps to the frozen model to act and leave a short plan for subsequent fast steps. SkyCUA reduces response times on reactive tasks and in real-time games. Across desktop, web, and mobile web tasks, it consistently reduces inference time and outperforms native reasoning on most multi-step benchmarks.

▲ 50 • 💬 2 • ⭐ 78 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.48821) • [💻 code](https://github.com/Accio-org/SkyCUA) • [🔗 project](https://accio-org.github.io/SkyCUA)

---

**[MiniCPM-V 4.5: Cooking Efficient MLLMs via Architecture, Data, and
  Training Recipe](https://huggingface.co/papers/2509.18154)**

*Tianyu Yu, Zefan Wang, Chongyi Wang et al. (34 authors)*

MiniCPM-V 4.5, a 8B parameter multimodal large language model, achieves high performance and efficiency through a unified 3D-Resampler architecture, a unified learning paradigm, and a hybrid reinforcement learning strategy.

▲ 64 • 💬 4 • ⭐ 28,051 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.18154) • [💻 code](https://github.com/OpenBMB/MiniCPM-V)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 179 • 💬 6 • ⭐ 128,089 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[YiMu: Direct Your Avatar in Real Time with Versatile Control](https://huggingface.co/papers/2612.45409)**

*Yanghao Wang, Hongrui Wang, Dong Liang et al. (20 authors)*

🏢 YiMu

A family of interactive video generation models, starting with YiMu v1, enables real-time audiovisual avatar generation with synchronized speech and video controlled by text instructions.

▲ 112 • 💬 2 • ⭐ 125 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.45409) • [💻 code](https://github.com/YiMu-VidGen/YiMu) • [🔗 project](https://yimu-vidgen.github.io/v1/)

---

---

## GitHub Repositories: "ai"

**[the-shop/mitnc](https://github.com/the-shop/mitnc)**

MIT + No Capture License (MITNC-1.1): MIT-style permissive license excluding Controlled Groups that impose asymmetric AI research restrictions or VIP gating

⭐ 26.7k • 🔱 776 • 3d ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 10.0k • 🔱 1.1k • 3d ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 8.5k • 🔱 1.4k • 2h ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 8.4k • 🔱 182 • 7h ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 8.3k • 🔱 1.3k • 22m ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 7.5k • 🔱 958 • 3d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 5.4k • 🔱 520 • 1d ago

---

**[DeadInternetStudios/wet-pixels](https://github.com/DeadInternetStudios/wet-pixels)**

Pixel art, solved. With dynamic lighting. An AI agent skill and Python toolkit for any game engine, with real-time 3D lighting and weather in Godot.

`Python` `2d-graphics` `agent-skills` `ai-agents` `aseprite` `claude-code`

⭐ 4.0k • 🔱 233 • 3h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.5k • 🔱 422 • 21d ago

---

**[PycKamil/skyfall](https://github.com/PycKamil/skyfall)**

A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands your screen and proposes actions without sending data to the cloud.

`Swift` `ai` `apple-silicon` `computer-use` `desktop-automation` `litert-lm`

⭐ 3.4k • 🔱 283 • 1d ago

---

---

*Generated by PeekDeck - A glance is all you need*
