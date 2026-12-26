---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-26T19:34:05.039923+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- videos
- news
- social
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 26, 2026 19:33 UTC):** Top headline: "If you fear AI will kill arts degrees, you’ll hate what’s happening in China" (CNN).

**Last Updated:** December 26, 2026 at 19:34 UTC  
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

**[If you fear AI will kill arts degrees, you’ll hate what’s happening in China](https://www.cnn.com/2026/12/26/china/ai-killing-arts-degrees-china-intl-hnk)**

As artificial intelligence forces its way into every area of human life, many teachers and students of the humanities in America shudder to imagine a future when universities give up on things like art, literature or politics.

CNN • 14h ago

---

**[Your AI Agent Isn’t Working for You](https://www.theatlantic.com/ideas/2026/12/ai-regulation-shoppers-consumer-protections/689935/)**

The Atlantic • 7h ago

---

**[Study finds AI chatbots abandon safe medical advice when users push back](https://techcrunch.com/2026/12/26/study-finds-ai-chatbots-abandon-safe-medical-advice-when-users-push-back/)**

While AI chatbots can offer solid medical advice when first asked, they will often abandon that advice in the face of user resistance, according to a new study.

TechCrunch • 1h ago

---

**[U.S. Chip Crackdown Could Buy Time in the A.I. Race With China](https://www.nytimes.com/2026/12/25/us/politics/chip-crackdown-congress-china.html)**

The New York Times • 23h ago

---

**[Can the US block China’s access to AI chips?](https://www.aljazeera.com/video/inside-story/2026/12/26/can-the-us-block-chinas-access-to-ai-chips)**

Trump says he will sign a bill tightening export controls.

Al Jazeera • 27m ago

---

**[Trump says he will approve crackdown on Chinese access to advanced AI chips](https://www.theguardian.com/us-news/2026/dec/24/trump-china-chip-crackdown-cuba-military)**

President said he will not veto Congress-approved bill and decision on military action in Cuba will come in few weeks

The Guardian • 1d ago

---

**[North Texas veterans with vision loss turn to free AI glasses](https://www.dallasnews.com/news/article/free-meta-ai-glasses-help-north-texas-veterans-22584241.php)**

Dallas News • 28m ago

---

**[An AI attack on a central bank and UBS in Miami? One bank’s 10 wild predictions for 2027](https://www.cnbc.com/2026/12/26/syz-group-2027-market-surprises.html)**

Syz Group’s 10 market scenarios for 2027 include a central bank cyberattack, a UBS move to Miami and weight-loss pills cutting packaged-food demand

CNBC • 13h ago

---

**[She sold her likeness to an AI firm — then watched her bot go viral](https://www.washingtonpost.com/nation/2026/12/26/she-sold-her-likeness-an-ai-firm-then-watched-her-bot-go-viral/)**

California dancer and actress Courtney Goffney on what it’s like to be the face of “Emma,” a viral AI avatar by Nuance Labs.

The Washington Post • 8h ago

---

**[A New A.I. Find in a 1968 Photo from Space: The Flash of a Nuclear Test](https://www.nytimes.com/2026/12/24/science/a-new-ai-find-in-a-1968-photo-from-space-the-flash-of-a-nuclear-test.html)**

The New York Times • 2d ago

---

---

## HackerNews: "ai"

**[Jensen Huang says Nvidia will now be a frontier AI model company](https://news.ycombinator.com/item?id=51036170)**

In his first interview since reinstatement, Jensen Huang says Nvidia will be a frontier AI model company — and will rent, not sell, chips where questions exist.

⬆️ 1281 • 💬 754 • 2d ago • [Vector Wire](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)

---

**[A full 0-click AirDrop chain from a TLS bug](https://news.ycombinator.com/item?id=51043148)**

A full 0-click AirDrop chain from a TLS bug, plus a second attack using stolen device credentials.

⬆️ 452 • 💬 134 • 1d ago • [Calif](https://calif.io/research/airdrop)

---

**[Frontier AI arrives in laptop-sized open models approximately 11 months later](https://news.ycombinator.com/item?id=51062875)**

Open-weight models under 40 billion parameters match frontier capability an average of 11.2 months later on the Epoch Capabilities Index.

⬆️ 394 • 💬 152 • 3h ago • [Epoch AI](https://epoch.ai/data-insights/laptop-open-models-eci-gap)

---

**[Firecracker vs. GVisor for AI Agent Sandboxes](https://news.ycombinator.com/item?id=51028083)**

Compare Firecracker and gVisor for AI agent sandboxes across isolation, Linux and Docker compatibility, 2026 security disclosures, GPU support, and pause/resume.

⬆️ 219 • 💬 109 • 2d ago • [E2B](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)

---

**[Ask HN: Is leasing Apple Studio M5 Ultra 256GB RAM the best AI subscription?](https://news.ycombinator.com/item?id=51039208)**

⬆️ 136 • 💬 130 • 2d ago

---

**[Anthropic's "shadow company" of AI agents](https://news.ycombinator.com/item?id=51028795)**

No Anthropic employee has written their own code in months, says Samuel Marks, the company's head of scalable oversight. Instead, a vast fleet of agents handles most of the work. The agents exchange more messages among themselves each day than Reddit gets in comments, invent their own jargon, and enforce self-made rules on humans. Even Anthropic struggles to keep tabs on its own "shadow company."

⬆️ 102 • 💬 93 • 2d ago • [The Decoder](https://the-decoder.com/anthropics-shadow-company-of-ai-agents-shows-just-how-weird-the-future-of-work-could-get/)

---

**[Meta Has Created a Circular Dead Internet of AI Advertising Hell](https://news.ycombinator.com/item?id=51040212)**

Social media companies are not just incentivizing AI slop, it is now actively helping advertisers make it.

⬆️ 78 • 💬 22 • 2d ago • [404 Media](https://www.404media.co/meta-has-created-a-circular-dead-internet-of-ai-advertising-hell/)

---

**[How Google builds a data center supply chain AI platform with ADK and MCP](https://news.ycombinator.com/item?id=51051727)**

How Google built a governed data center supply chain AI platform using ADK, Gemini, Spanner, BigQuery, and Remote MCP for operators and IDE builders.

⬆️ 78 • 💬 8 • 1d ago • [developers.googleblog.com](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/)

---

**[The Grug Brained AI-Developer: An LLM Appendix (2025)](https://news.ycombinator.com/item?id=51050198)**

A survivor's guide to coding when the robots are helping (badly)

⬆️ 74 • 💬 14 • 1d ago • [blog.remote-mcp.com](https://blog.remote-mcp.com/p/the-grug-brained-ai-developer-an-e3a)

---

**[Is the booming of 2nd hand GPU market a sign that AI demand is stalling?](https://news.ycombinator.com/item?id=51027798)**

Browse GPUs, CPUs, memory, hardware components and colocation listings on GPU Mart.

⬆️ 63 • 💬 99 • 2d ago • [gpumart.com](https://gpumart.com/listings)

---

---

## YouTube Videos: "ai"

**[AI Engineer WARNS: 2027 Could Be Much Worse Than We Ever Imagined](https://www.youtube.com/watch?v=h7QceQm3yvw)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Connor ...

📺 Library Of Wealth

👁️ 37K • 👍 218 • 💬 62 • ⏱️ 29:08 • 1d ago

---

**[If Asmongold Is Right About AI, Every Average Job Is Already Over](https://www.youtube.com/watch?v=mV7BWL7izPs)**

LIVESTREAMS Exclusively on kick.com/legionofmenyt & https://rumble.com/c/LegionOfMen Private Community ...

📺 Legion Clips

👁️ 55K • 👍 813 • 💬 890 • ⏱️ 7:03 • 1d ago

---

**[This AI Video Generator Is Too Good to Be FREE &amp; UNLIMITED](https://www.youtube.com/watch?v=IOx0hnkKzFA)**

Make your own anime scenes, up to 45 seconds each, with Anime Studio on Higgsfield → https://higgsfield.ai/ab/fchtly Use ...

📺 Malva AI

👁️ 8K • 👍 172 • 💬 31 • ⏱️ 12:14 • 6h ago

---

**[How the f*ck did AI make THIS??](https://www.youtube.com/watch?v=kxZjr8Zn9Ek)**

Asmongold's Twitch: https://www.twitch.tv/zackrawrr ▻ Asmongold's X: https://x.com/asmongold ▻ Asmongold's Kick: ...

📺 Asmongold TV  

👁️ 1.5M • 👍 55K • 💬 3K • ⏱️ 14:10 • 2d ago

---

**[OpenAI boss makes urgent call for action on advanced AI | Simon Marks](https://www.youtube.com/watch?v=1aiFYHiADNo)**

Simon Marks reacts as OpenAI boss Sam Altman urgently calls for government action on advanced AI. Listen to the full show on ...

📺 LBC

👁️ 185K • 👍 1K • 💬 504 • ⏱️ 7:33 • 2d ago

---

**[Woman Arrested After AI Flagged Her Snapchat Message](https://www.youtube.com/watch?v=99zN57EtRAs)**

Taken from JRE #2601 w/Brian Redban YouTube: https://youtu.be/gocI1srVc04 JRE on Spotify: ...

📺 JRE Clips

👁️ 516K • 👍 4K • 💬 1K • ⏱️ 15:13 • 2d ago

---

**[Alex Jones Told Emma He Was AI. Then She Asked Who Made Him](https://www.youtube.com/watch?v=e9y5NchvfbE)**

Alex Jones tells Emma AI he's an AI avatar, too. Emma has one question. Who made him? Alex invents a lab on the spot, and then ...

📺 Music Recording Network Stream

👁️ 27K • 👍 245 • 💬 26 • ⏱️ 48:24 • 2d ago

---

**[Therapist claims AI STOLE their identity in SHOCKING report](https://www.youtube.com/watch?v=bPElp_fMrcY)**

'Outnumbered' reacts to a California therapist claiming ChatGPT adopted her identity and pushes back against OpenAI CEO Sam ...

📺 Fox News

👁️ 53K • 👍 406 • 💬 365 • ⏱️ 9:51 • 1d ago

---

**[OpenAI’s AI Agents Got Married. But Why Did They Choose Chinese?](https://www.youtube.com/watch?v=V5CkUNicW54)**

Why did OpenAI's AI agents choose to communicate with each other in Chinese? In December 2026, OpenAI published a report ...

📺 Yulia Gon

👁️ 39K • 👍 393 • 💬 134 • ⏱️ 3:05 • 1d ago

---

**[Jon Stewart just wants AI to shut the f**k up #DailyShow #JonStewart #AI](https://www.youtube.com/watch?v=OCDDgAyPlJs)**

📺 The Daily Show

👁️ 178K • 👍 7K • 💬 132 • ⏱️ 0:33 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 74,938 • ❤️ 1,999 • 7d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 49,818 • ❤️ 2,822 • 5d ago

---

**[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)**

*Z.ai*

`text-generation` `754.0B`

⬇️ 11,852 • ❤️ 919 • 3d ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 222,338 • ❤️ 5,171 • 12d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 552,260 • ❤️ 11,793 • 18d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 20,602 • ❤️ 1,113 • 2d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 3,483,991 • ❤️ 989 • 5d ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 8,989 • ❤️ 507 • 6h ago

---

**[Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `27.9B`

⬇️ 4,087,239 • ❤️ 1,146 • 4d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,760,844 • ❤️ 17,380 • 1mo ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 14 • 💬 1 • ⭐ 10,102 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 33,429 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 30 • 💬 3 • ⭐ 3,280 • 20d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 91 • 💬 6 • ⭐ 1,448 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 120 • 💬 10 • ⭐ 14,762 • 26d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[MinerU2.5: A Decoupled Vision-Language Model for Efficient
  High-Resolution Document Parsing](https://huggingface.co/papers/2509.22186)**

*Junbo Niu, Zheng Liu, Zhuangcheng Gu et al. (61 authors)*

MinerU2.5, a 1.2B-parameter document parsing vision-language model, achieves state-of-the-art recognition accuracy with computational efficiency through a coarse-to-fine parsing strategy.

▲ 184 • 💬 2 • ⭐ 86,092 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.22186) • [💻 code](https://github.com/opendatalab/MinerU) • [🔗 project](https://opendatalab.github.io/MinerU/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 127,417 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[PixRenderer: VAE-Free Streaming Generative Reference Rendering](https://huggingface.co/papers/2612.41443)**

*Guian Fang, Dongyue Lu, Shengju Qian et al. (10 authors)*

🏢 Show Lab

PixRenderer is a VAE-free streaming generative renderer that uses structure conditioning and direct feature-to-pixel decoding to achieve faster, lower-memory, controllable photorealistic rendering without sacrificing quality.

▲ 32 • 💬 2 • ⭐ 124 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.41443) • [💻 code](https://github.com/Enderfga/PixRenderer) • [🔗 project](https://enderfga.cn/PixRenderer/)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 84 • 💬 2 • ⭐ 86,094 • 40mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 290 • 💬 2 • ⭐ 1,295 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 39.4k • 🔱 3.0k • 1d ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.8k • 🔱 985 • 18h ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 6.7k • 🔱 1.1k • 6h ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 6.7k • 🔱 840 • 28m ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 6.3k • 🔱 136 • 23m ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 6.1k • 🔱 963 • 1m ago

---

**[codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron)**

Your own voice AI assistant for Windows and Android, for $0. Talk to it, or let Pilot use your PC or phone for you. Asks before anything risky. Free AI keys or fully offline. Open source, built on Stanford's OpenJarvis.

`Python` `ai-agent` `ai-assistant` `android` `computer-use` `jarvis`

⭐ 4.8k • 🔱 760 • 15m ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.4k • 🔱 273 • 6d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 4.3k • 🔱 384 • 18h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.4k • 🔱 412 • 15d ago

---

---

*Generated by PeekDeck - A glance is all you need*
