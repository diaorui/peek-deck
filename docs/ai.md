---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-28T01:29:35.405262+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- videos
- news
- social
- repositories
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 28, 2026 01:29 UTC):** Top headline: "AI debt insurance cost surges to record level" (Financial Times).

**Last Updated:** December 28, 2026 at 01:29 UTC  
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

**[AI debt insurance cost surges to record level](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de?syn-25a6b1a6=1)**

Financial Times • 8h ago

---

**[Trump says he will not sign bill that puts tight limits on AI chip exports](https://www.bbc.com/news/articles/cr4ggw79p2qvo)**

Donald Trump said the bill will damage the US relationship with China, but that he will still allow it to move forward without his signature.

BBC • 2h ago

---

**[Trump says he won’t sign AI chips export control bill but it will become law without him](https://www.pbs.org/newshour/politics/trump-says-he-wont-sign-ai-chips-export-control-bill-but-it-can-become-law-without-him)**

PBS • 3h ago

---

**[Trump says he will not veto bill to toughen controls on AI chip exports](https://www.theguardian.com/us-news/2026/dec/27/trump-chip-export-sales-china-legislation)**

President says he will allow ‘misguided legislation’ to advance but will not sign it because it is ‘dangerous’ for US

The Guardian • 50m ago

---

**[Musk Says AI That Outperforms Humans Could Arrive in 2027](https://www.pymnts.com/news/artificial-intelligence/2026/musk-says-ai-that-outperforms-humans-could-arrive-in-2027/)**

Elon Musk says artificial intelligence could surpass humans in every field in 2027. “Digital super intelligence will exceed almost all (maybe all) humans

PYMNTS.com • 6m ago

---

**[Binance’s North Korean Hackers Used American AI Tools](https://www.pymnts.com/cybersecurity/2026/binances-north-korean-hackers-used-american-ai-tools/)**

In October, hackers tied to North Korea stole $6.3 billion from Binance. It was the biggest such heist ever recorded, but not the first time North Korean

PYMNTS.com • 29m ago

---

**[Sam Altman Is Adding Prepper Amenities to His House. Should We Be Worried?](https://www.nytimes.com/2026/12/27/us/sam-altman-prepper-house-artificial-intelligence.html)**

The New York Times • 15h ago

---

**[Jensen Huang: Nvidia Is Going to Be a “Frontier AI Model Company.” Its Reported Biggest Customer, SpaceX, Becomes a Rival](https://finance.yahoo.com/technology/ai/articles/jensen-huang-nvidia-going-frontier-155126937.html)**

Key TakeawaysNvidia CEO Jensen Huang says Nvidia will be “a frontier AI model company,” putting it on the same turf as OpenAI, Anthropic, Alphabet’s Google and SpaceX’s xAI. SpaceX is reportedly on track to buy about $250 billion of Nvidia chips in 2027, about a third of Nvidia’s expected sales next fiscal year.

Yahoo Finance • 9h ago

---

**[Can we just not? A manifesto on defeating the AI apocalypse with laziness](https://www.theguardian.com/technology/ng-interactive/2026/dec/27/artificial-intelligence-can-we-just-not)**

We’ve spent lifetimes hearing that the singularity is not a matter of if but when. Hear me out on a radical alternative

The Guardian • 11h ago

---

**[‘Godfather of AI’ warns world risks a ‘very bleak future’ if AI isn’t adequately controlled - ABC News](https://abcnews.com/Politics/godfather-ai-warns-world-risks-bleak-future-ai/story?id=139072111)**

Nobel laureate Geoffrey Hinton, Sen. Bernie Sanders and consumer advocate Erin Brockovich appear on a special edition of "This Week," AI: The Promise & the Peril.

ABC News - Breaking News, Latest News and Videos • 15h ago

---

---

## HackerNews: "ai"

**[Frontier AI arrives in laptop-sized open models approximately 11 months later](https://news.ycombinator.com/item?id=51062875)**

Open-weight models under 40 billion parameters match frontier capability an average of 11.2 months later on the Epoch Capabilities Index.

⬆️ 1171 • 💬 465 • 1d ago • [Epoch AI](https://epoch.ai/data-insights/laptop-open-models-eci-gap)

---

**[Japan's word of the year is 'gyurareru', a term for losing your job to AI](https://news.ycombinator.com/item?id=51072023)**

Amid great strides in artificial intelligence, the Japanese dictionary publisher Sanseidō chose gyurareru as its word of the year, which is a verb describing being bested or overtaken by AI.

⬆️ 515 • 💬 250 • 16h ago • [Nippon.com](https://www.nippon.com/en/articles/-/58275)

---

**[Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023](https://news.ycombinator.com/item?id=51073598)**

Nvidia's AI chips used an estimated 6–9% of the world's extreme ultraviolet (EUV) lithography capacity in 2026, up from about 1% in 2023.

⬆️ 351 • 💬 280 • 12h ago • [Epoch AI](https://epoch.ai/data-insights/nvidia-euv-capacity-share)

---

**[Ask HN: How are you hoping to build a business in the AI era?](https://news.ycombinator.com/item?id=51063812)**

⬆️ 217 • 💬 350 • 1d ago

---

**[AI debt insurance cost surges to record level](https://news.ycombinator.com/item?id=51077249)**

⬆️ 175 • 💬 106 • 6h ago • [ft.com](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de)

---

**[Intel GPU D270: Software Ready for Evolving AI Models](https://news.ycombinator.com/item?id=51070459)**

Rapid model enablement, strong inference performance, and an open software ecosystem built for the next generation of AI.

⬆️ 143 • 💬 69 • 20h ago • [Intel](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html)

---

**[US bill would require identity checks to download certain AI models](https://news.ycombinator.com/item?id=51068225)**

The proposed TRACE Act would require AI distribution platforms to collect and retain identity information from users accessing certain AI models.

⬆️ 136 • 💬 73 • 1d ago • [Biometric Update | Biometrics News, Companies and Explainers](https://www.biometricupdate.com/202612/us-bill-would-require-identity-checks-to-download-certain-ai-models)

---

**[Things AI won't do in 2027](https://news.ycombinator.com/item?id=51077159)**

⬆️ 101 • 💬 95 • 6h ago • [arnoldkling.substack.com](https://arnoldkling.substack.com/p/25-things-ai-wont-do-in-2027)

---

**[How Google builds a data center supply chain AI platform with ADK and MCP](https://news.ycombinator.com/item?id=51051727)**

How Google built a governed data center supply chain AI platform using ADK, Gemini, Spanner, BigQuery, and Remote MCP for operators and IDE builders.

⬆️ 81 • 💬 9 • 2d ago • [developers.googleblog.com](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/)

---

**[The Grug Brained AI-Developer: An LLM Appendix (2025)](https://news.ycombinator.com/item?id=51050198)**

A survivor's guide to coding when the robots are helping (badly)

⬆️ 76 • 💬 14 • 2d ago • [blog.remote-mcp.com](https://blog.remote-mcp.com/p/the-grug-brained-ai-developer-an-e3a)

---

---

## YouTube Videos: "ai"

**[Is it too late to slow down the AI race?](https://www.youtube.com/watch?v=PwEQuQYn0ZY)**

Predictions of superintelligence taking over humanity or AI agents going rogue are just some of the fears AI safety experts have ...

📺 CNN

👁️ 97K • 👍 575 • 💬 301 • ⏱️ 7:28 • 5h ago

---

**[The police’s terrifying new AI spy vans](https://www.youtube.com/watch?v=VpL1e-FJuvI)**

That Chevy Tahoe rolling past you isn't always just an SUV. I look into Cognyte, the Israeli surveillance firm quietly turning police ...

📺 Moreno Diz

👁️ 297K • 👍 5K • 💬 1K • ⏱️ 18:04 • 1d ago

---

**[Eric Weinstein: What AI Will Do in 2027](https://www.youtube.com/watch?v=IGtJ_O40qXY)**

Eric Weinstein, a mathematician who knows the people building artificial intelligence, says what is about to happen is so big that ...

📺 The Learning Brief

👁️ 163K • 👍 2K • 💬 316 • ⏱️ 38:50 • 1d ago

---

**[Trump says he won’t sign the AI chip export bill, but won’t veto it either](https://www.youtube.com/watch?v=gRYIdCJFgp8)**

President Trump announced Sunday that he will neither sign nor veto the AI chip export bill. In a lengthy Truth Social post, Trump ...

📺 LiveNOW from FOX

👁️ 19K • 👍 221 • 💬 187 • ⏱️ 3:26 • 2h ago

---

**[AI Just Changed Politics Forever](https://www.youtube.com/watch?v=TVytyhHTKXE)**

In this video, I examine the claim that AI could begin stripping politicians of plausible deniability—from lip-reading leaders on ...

📺 Professor Gerdes Explains 🇺🇦 

👁️ 194K • 👍 10K • 💬 804 • ⏱️ 16:59 • 2d ago

---

**[AI reports from 2026 | 60 Minutes Full Episodes](https://www.youtube.com/watch?v=QHnCyfTEmV4)**

From January, Bill Whitaker's look at the progress made on AI-powered humanoid robots. From February, Sharyn Alfonsi's report ...

📺 60 Minutes

👁️ 577K • 👍 3K • 💬 424 • ⏱️ 1:46:48 • 1d ago

---

**[What Elon Musk &amp; AI Insiders Actually Expect in 2027](https://www.youtube.com/watch?v=MBoZZmrogEY)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Elon ...

📺 Market Nutshell

👁️ 130K • 👍 507 • 💬 124 • ⏱️ 23:08 • 1d ago

---

**[Claude’s Creator Just Changed How He Uses AI (Full 2027 Setup)](https://www.youtube.com/watch?v=_TGVbDuxd6M)**

Join My NEW Free Skool Community and Claim the Claude 2027 Workflow Cheat: https://www.skool.com/milesdeutscher All ...

📺 AI Edge

👁️ 39K • 👍 445 • 💬 19 • ⏱️ 17:21 • 1d ago

---

**[AI is breaking the internet. Here’s how.](https://www.youtube.com/watch?v=X5LMlzByXRQ)**

Cyberattacks used to be time-intensive and sophisticated. Now with AI tools like ARTEX, hacking is an everyman's game.

📺 CNN

👁️ 736K • 👍 4K • 💬 576 • ⏱️ 8:25 • 11h ago

---

**[Ask Your AI About String Theory Tonight, Then Think](https://www.youtube.com/watch?v=ap7nl0KWScs)**

Everyone has an opinion about AI, and most of them are loud. In Bratislava I tried to separate the noise from what is really ...

📺 Mo Gawdat

👁️ 9K • 👍 119 • 💬 18 • ⏱️ 8:02 • 1d ago

---

---

## HuggingFace Models: 🔥 Trending

**[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)**

*Z.ai*

`text-generation` `754.0B`

⬇️ 14,124 • ❤️ 1,073 • 4d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 83,905 • ❤️ 2,184 • 9d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 52,407 • ❤️ 2,967 • 6d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 567,520 • ❤️ 11,978 • 19d ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 235,891 • ❤️ 5,322 • 13d ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 12,050 • ❤️ 629 • 1d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 22,136 • ❤️ 1,230 • 4d ago

---

**[TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)**

*Telegram Messenger*

`automatic-speech-recognition`

⬇️ 0 • ❤️ 630 • 4d ago

---

**[Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `27.9B`

⬇️ 1,166,392 • ❤️ 598 • 4d ago

---

**[Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)**

*inclusionAI*

`image-text-to-text` `564.5B`

⬇️ 2,934 • ❤️ 450 • 2d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 14 • 💬 1 • ⭐ 10,475 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 30 • 💬 3 • ⭐ 3,958 • 21d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[MinerU2.5: A Decoupled Vision-Language Model for Efficient
  High-Resolution Document Parsing](https://huggingface.co/papers/2509.22186)**

*Junbo Niu, Zheng Liu, Zhuangcheng Gu et al. (61 authors)*

MinerU2.5, a 1.2B-parameter document parsing vision-language model, achieves state-of-the-art recognition accuracy with computational efficiency through a coarse-to-fine parsing strategy.

▲ 184 • 💬 2 • ⭐ 87,041 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.22186) • [💻 code](https://github.com/opendatalab/MinerU) • [🔗 project](https://opendatalab.github.io/MinerU/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 33,766 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 92 • 💬 6 • ⭐ 1,506 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 122 • 💬 10 • ⭐ 14,858 • 27d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 127,541 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[PixRenderer: VAE-Free Streaming Generative Reference Rendering](https://huggingface.co/papers/2612.41443)**

*Guian Fang, Dongyue Lu, Shengju Qian et al. (10 authors)*

🏢 Show Lab

PixRenderer is a VAE-free streaming generative renderer that uses structure conditioning and direct feature-to-pixel decoding to achieve faster, lower-memory, controllable photorealistic rendering without sacrificing quality.

▲ 35 • 💬 2 • ⭐ 243 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.41443) • [💻 code](https://github.com/Enderfga/PixRenderer) • [🔗 project](https://enderfga.cn/PixRenderer/)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 18 • 💬 3 • ⭐ 1,033 • 12d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 84 • 💬 2 • ⭐ 86,094 • 40mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 40.4k • 🔱 3.1k • 16h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.9k • 🔱 992 • 2d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 7.1k • 🔱 1.1k • 1d ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 6.9k • 🔱 1.1k • 25m ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 6.9k • 🔱 872 • 1d ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 6.8k • 🔱 146 • 2h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.6k • 🔱 273 • 7d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 4.4k • 🔱 402 • 17h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.5k • 🔱 417 • 17d ago

---

**[PycKamil/skyfall](https://github.com/PycKamil/skyfall)**

A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands your screen and proposes actions without sending data to the cloud.

`Swift` `ai` `apple-silicon` `computer-use` `desktop-automation` `litert-lm`

⭐ 3.2k • 🔱 251 • 2h ago

---

---

*Generated by PeekDeck - A glance is all you need*
