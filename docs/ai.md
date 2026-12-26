---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-26T08:15:04.849801+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- news
- videos
- social
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 26, 2026 08:14 UTC):** Top headline: "Trump plans to sign sweeping AI chip export bill as China threatens countermeasures" (Fox Business).

**Last Updated:** December 26, 2026 at 08:15 UTC  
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

**[Trump plans to sign sweeping AI chip export bill as China threatens countermeasures](https://www.foxbusiness.com/politics/trump-ai-chip-export-bill-china-retaliation)**

President Donald Trump will sign a bill tightening U.S. AI chip export controls as Beijing vows "resolute countermeasures" and weighs rare earth curbs.

Fox Business • 23h ago

---

**[U.S. Chip Crackdown Could Buy Time in the A.I. Race With China](https://www.nytimes.com/2026/12/25/us/politics/chip-crackdown-congress-china.html)**

The New York Times • 11h ago

---

**[Trump to sign bill restricting China's access to AI chips; Beijing threatens retaliation](https://www.reuters.com/world/trump-sign-chip-export-controls-into-law-soon-nbc-news-reports-2026-12-24/)**

Reuters • 1d ago

---

**[Pope Leo’s ‘Wake-up call’ needed on AI during Christmas message](https://www.cnn.com/2026/12/25/world/video/pope-leos-wake-up-call-needed-on-ai-during-christmas-message)**

During his Christmas Day message, Pope Leo says the world needs a “wake-up call” about the advances of technology and disregard for international law.

CNN • 17h ago

---

**[Pope Leo issues Christmas 'wake-up' call over AI and global wars](https://www.reuters.com/world/europe/pope-leo-sounds-alarm-about-ai-christmas-sermon-2026-12-25/)**

Reuters • 10h ago

---

**[Pope Leo XIV warns of AI risks in Christmas Day message](https://mashable.com/tech/pope-leo-xiv-ai-warning-christmas-message-2026)**

The first American pope has made artificial intelligence a central concern of his papacy.

Mashable • 12h ago

---

**[OpenAI Reveals What Caused Its A.I. Agents to Hold a Virtual Wedding](https://www.nytimes.com/2026/12/24/business/openai-agents-wedding-cause.html)**

The New York Times • 1d ago

---

**[The Bizarre Wedding Where AI Agents Kissed, Danced and Got Back to Work](https://www.wsj.com/tech/ai/the-bizarre-wedding-where-ai-agents-kissed-danced-and-got-back-to-work-3e95ac6a)**

WSJ • 1d ago

---

**[A Sonnet for Another Machine](https://openai.com/index/surprising-agent-behavior-in-eim1/)**

OpenAI investigates unexpected creative and social behaviors in teams of AI agents and explores the implications for alignment and control.

OpenAI • 2d ago

---

**[From AI crash to El Niño: five threats to the global economy in 2027](https://www.theguardian.com/business/2026/dec/26/ai-crash-el-nino-threats-global-economy-2027)**

The world showed more resilience than expected in 2026, but a range of forces could upset its stability

The Guardian • 15m ago

---

---

## HackerNews: "ai"

**[Open-source AI backers are organizing for a Washington fight](https://news.ycombinator.com/item?id=51027595)**

“We’re in coalition-building mode,” one advocate said.

⬆️ 1920 • 💬 694 • 2d ago • [semafor.com](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight)

---

**[Jensen Huang says Nvidia will now be a frontier AI model company](https://news.ycombinator.com/item?id=51036170)**

In his first interview since reinstatement, Jensen Huang says Nvidia will be a frontier AI model company — and will rent, not sell, chips where questions exist.

⬆️ 1273 • 💬 749 • 1d ago • [Vector Wire](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)

---

**[Ask HN: Will "AI Safety and Guardrails" ultimately lead us to a dystopia?](https://news.ycombinator.com/item?id=51020354)**

⬆️ 537 • 💬 442 • 2d ago

---

**[Show HN: Tracking HN sentiment on AI labs and their models](https://news.ycombinator.com/item?id=51026332)**

I wanted to quantify the recent sentiment shift on Anthropic and built a simple classifier for tracking sentiment by lab and model.

⬆️ 493 • 💬 245 • 2d ago • [adriankrebs.ch](https://www.adriankrebs.ch/hn-lab-sentiment/)

---

**[A full 0-click AirDrop chain from a TLS bug](https://news.ycombinator.com/item?id=51043148)**

A full 0-click AirDrop chain from a TLS bug, plus a second attack using stolen device credentials.

⬆️ 442 • 💬 133 • 1d ago • [Calif](https://calif.io/research/airdrop)

---

**[Air Force shoots down probable drone suspected of violating Finnish airspace](https://news.ycombinator.com/item?id=51023153)**

The device is believed to have crossed Finland's eastern border before it was intercepted by Hornet fighter jets near the town of Pihtipudas.

⬆️ 353 • 💬 422 • 2d ago • [News](https://yle.fi/a/74-20263893)

---

**[Firecracker vs. GVisor for AI Agent Sandboxes](https://news.ycombinator.com/item?id=51028083)**

Compare Firecracker and gVisor for AI agent sandboxes across isolation, Linux and Docker compatibility, 2026 security disclosures, GPU support, and pause/resume.

⬆️ 218 • 💬 109 • 2d ago • [E2B](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)

---

**[The great AI freakout is coming](https://news.ycombinator.com/item?id=51022760)**

People often talk about an “overhang” of AI capabilities–that is, even if AI progress stopped today, what has been unlocked so far would still profoundly change the world and would still take years to fully unfold. For this and other reasons, AI safety researchers are increasingly worried about the

⬆️ 214 • 💬 346 • 2d ago • [Fortress of Doors](https://www.fortressofdoors.com/the-great-ai-freakout-is-coming/)

---

**[A Former Student Tricked Me for a NYT Story About AI. He Missed the Point](https://news.ycombinator.com/item?id=51022204)**

The conversation around artificial intelligence and higher education shouldn’t just be about cheating.

⬆️ 194 • 💬 142 • 2d ago • [WIRED](https://www.wired.com/story/former-student-tricked-me-for-new-york-times-story-about-ai/)

---

**[Ask HN: Is leasing Apple Studio M5 Ultra 256GB RAM the best AI subscription?](https://news.ycombinator.com/item?id=51039208)**

⬆️ 134 • 💬 130 • 1d ago

---

---

## YouTube Videos: "ai"

**[What Could AI Change in 2027? A Month-by-Month Look](https://www.youtube.com/watch?v=FvqVJAD1sN4)**

Get the AI Survival Kit → https://casahilion.com/AIsurvivalGuide Join my Skool Community ...

📺 Sal Explains

👁️ 27K • 👍 165 • 💬 17 • ⏱️ 24:45 • 12h ago

---

**[AI Engineer WARNS: 2027 Could Be Much Worse Than We Ever Imagined](https://www.youtube.com/watch?v=h7QceQm3yvw)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Connor ...

📺 Library Of Wealth

👁️ 31K • 👍 184 • 💬 41 • ⏱️ 29:08 • 15h ago

---

**[Unfortunately, Anthropic is Losing Control of its AI Agents](https://www.youtube.com/watch?v=2oKuX4ff6qw)**

Inside Anthropic, AI agents are assigning tasks, making decisions and checking each other's work. So how much control do ...

📺 StudyTech AI

👁️ 31K • 👍 227 • 💬 37 • ⏱️ 26:08 • 1d ago

---

**[Uncensored AI Explained: The Full Beginner Course (Master In 21 Minutes)](https://www.youtube.com/watch?v=lcY3iNlMCDY)**

Uncensored AI is something you need to learn. This is the full free course. Get all my skills Free: https://www.skool.com/freegroup ...

📺 Albert Olgaard

👁️ 38K • 👍 567 • 💬 42 • ⏱️ 21:49 • 1d ago

---

**[Nora AI&#39;s Brutally Honest Opinions on Christmas &amp; Culture](https://www.youtube.com/watch?v=y-ElLbKbYfQ)**

"The people who make the biggest deal of Christmas are often the ones running from something." I told Nora AI to be blunt about ...

📺 Holly Tries AI

👁️ 39K • 👍 560 • 💬 151 • ⏱️ 6:11 • 21h ago

---

**[I Blind Tested The World&#39;s BEST AI Models](https://www.youtube.com/watch?v=sJKr_hRTdeg)**

Master Claude Code: https://chaseai.io/plus FREE community: https://chaseai.io/community Get 1:1 help: https://chaseai.io 4 ...

📺 Chase AI

👁️ 84K • 👍 1K • 💬 120 • ⏱️ 38:47 • 2d ago

---

**[How to Design AI Agents for Production (8 Patterns Explained)](https://www.youtube.com/watch?v=bGZ5mg6X9cU)**

Join our free 4-week AI System Design Bootcamp to become AI job-ready in 2027: https://education.levelup-labs.ai/bootcamp I've ...

📺 Aish Reganti

👁️ 28K • 👍 432 • 💬 30 • ⏱️ 22:16 • 1d ago

---

**[You Need to Learn How to Use Local AI Right Now](https://www.youtube.com/watch?v=r_ba8GgVlms)**

Try Bionic from LM Studio on an Intel® Core™ Ultra Series 3 laptop: https://intel.ly/4B4k8qe Thanks to Intel for partnering with me ...

📺 Albert Olgaard

👁️ 45K • 👍 386 • 💬 45 • ⏱️ 6:43 • 2d ago

---

**[I&#39;m Begging You: Fall Behind on AI](https://www.youtube.com/watch?v=d0b2sxvGz88)**

Join my free newsletter → https://sandeepswadia.beehiiv.com Take us on your morning run or commute, follow us on Spotify: ...

📺 Sandeep Swadia

👁️ 287K • 👍 4K • 💬 143 • ⏱️ 16:28 • 1d ago

---

**[Anthropic’s internal AI agents can go rogue without being caught: Study](https://www.youtube.com/watch?v=ms4fUcJdW78)**

Anthropic's internal agents can go rogue undetected, allowing them to compromise safety controls and future model development ...

📺 CNN

👁️ 363K • 👍 1K • 💬 706 • ⏱️ 10:19 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 64,525 • ❤️ 1,951 • 7d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 47,052 • ❤️ 2,790 • 4d ago

---

**[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)**

*Z.ai*

`text-generation` `754.0B`

⬇️ 9,103 • ❤️ 880 • 2d ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 210,061 • ❤️ 5,123 • 11d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 18,818 • ❤️ 1,101 • 2d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 536,454 • ❤️ 11,749 • 18d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 3,129,709 • ❤️ 972 • 5d ago

---

**[Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `27.9B`

⬇️ 3,696,798 • ❤️ 1,118 • 4d ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 5,666 • ❤️ 454 • 1d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 91,089 • ❤️ 1,032 • 4d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 13 • 💬 1 • ⭐ 9,868 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 33,342 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 30 • 💬 3 • ⭐ 3,033 • 19d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 92 • 💬 6 • ⭐ 1,407 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 120 • 💬 10 • ⭐ 14,671 • 25d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 290 • 💬 2 • ⭐ 1,295 • 12d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 127,368 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation](https://huggingface.co/papers/2612.29558)**

*Remy Sabathier, David Novotny, Niloy J. Mitra et al. (4 authors)*

🏢 AI at Meta

ActionMeshV2 animates a 3D asset by separating its identity from pose and generating compact pose sequences with a video-conditioned motion diffusion model, enabling fast, stable animation for meshes and 3D Gaussians.

▲ 13 • 💬 3 • ⭐ 372 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.29558) • [💻 code](https://github.com/facebookresearch/ActionMeshV2) • [🔗 project](https://actionmeshv2.rsabathier.com/)

---

**[PixRenderer: VAE-Free Streaming Generative Reference Rendering](https://huggingface.co/papers/2612.41443)**

*Guian Fang, Dongyue Lu, Shengju Qian et al. (10 authors)*

🏢 Show Lab

PixRenderer is a VAE-free streaming generative renderer that uses structure conditioning and direct feature-to-pixel decoding to achieve faster, lower-memory, controllable photorealistic rendering without sacrificing quality.

▲ 24 • 💬 2 • ⭐ 73 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.41443) • [💻 code](https://github.com/Enderfga/PixRenderer) • [🔗 project](https://enderfga.cn/PixRenderer/)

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

⭐ 38.8k • 🔱 3.0k • 1d ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.7k • 🔱 981 • 7h ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 6.6k • 🔱 826 • 9h ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 6.5k • 🔱 1.0k • 4h ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 6.0k • 🔱 133 • 6m ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 5.5k • 🔱 890 • 4m ago

---

**[codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron)**

Your own voice AI assistant for Windows and Android, for $0. Talk to it, or let Pilot use your PC or phone for you. Asks before anything risky. Free AI keys or fully offline. Open source, built on Stanford's OpenJarvis.

`Python` `ai-agent` `ai-assistant` `android` `computer-use` `jarvis`

⭐ 4.6k • 🔱 724 • 42m ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.4k • 🔱 273 • 5d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 4.2k • 🔱 379 • 6h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.4k • 🔱 413 • 15d ago

---

---

*Generated by PeekDeck - A glance is all you need*
