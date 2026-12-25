---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-25T16:16:59.601487+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- news
- videos
- social
- repositories
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 25, 2026 16:16 UTC):** Top headline: "Pope Leo’s Christmas message: ‘Wake-up call’ needed on AI" (CNN).

**Last Updated:** December 25, 2026 at 16:16 UTC  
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

**[Pope Leo’s Christmas message: ‘Wake-up call’ needed on AI](https://www.cnn.com/2026/12/25/world/pope-leo-christmas-message-ai-intl)**

Pope Leo says the world needs a “wake-up call” about the advances of technology and disregard for international law, using his Christmas Day message to warn about the risks of artificial intelligence and misuse of power.

CNN • 4h ago

---

**[Pope Leo issues Christmas 'wake-up' call over AI and global wars](https://www.reuters.com/world/europe/pope-leo-sounds-alarm-about-ai-christmas-sermon-2026-12-25/)**

Reuters • 2h ago

---

**[Pope Leo laments ‘darkness of wars’ and warns of AI risks in Christmas message](https://www.theguardian.com/world/2026/dec/25/pope-leo-laments-darkness-of-wars-warns-ai-risks-christmas-message)**

Pontiff decries civilian suffering in Ukraine, Sudan and Gaza and ‘grave violations of international humanitarian law’

The Guardian • 1h ago

---

**[AI is accelerating cyberattacks. The playbook looks familiar](https://www.cnbc.com/2026/12/25/ai-cyberattacks-stolen-credentials-phishing.html)**

Artificial intelligence is changing the game for cybersecurity experts, but hackers are still using familiar break-in tactics.

CNBC • 4h ago

---

**[Trump to sign bill restricting China's access to AI chips; Beijing threatens retaliation](https://www.reuters.com/world/trump-sign-chip-export-controls-into-law-soon-nbc-news-reports-2026-12-24/)**

Reuters • 3h ago

---

**[Trump plans to sign sweeping AI chip export bill as China threatens countermeasures](https://www.foxbusiness.com/politics/trump-ai-chip-export-bill-china-retaliation)**

President Donald Trump will sign a bill tightening U.S. AI chip export controls as Beijing vows "resolute countermeasures" and weighs rare earth curbs.

Fox Business • 7h ago

---

**[U.S. Chip Crackdown Could Buy Time in the A.I. Race With China](https://www.nytimes.com/2026/12/25/us/politics/chip-crackdown-congress-china.html)**

The New York Times • 27m ago

---

**[King’s Christmas address warns against letting ‘white heat’ of AI eclipse ‘light of humanity’](https://www.theguardian.com/uk-news/2026/dec/25/kings-christmas-address-warns-against-letting-white-heat-of-ai-eclipse-light-of-humanity)**

Charles says AI has potential for ‘tremendous good and also great harm’ in first seasonal broadcast recorded at Highgrove House

The Guardian • 53m ago

---

**[OpenAI’s Altman warns AI has reached a turning point, urges stronger federal oversight](https://www.woodtv.com/news/nexstar-media-wire/openais-altman-warns-ai-has-reached-a-turning-point-urges-stronger-federal-oversight/)**

WOODTV.com • 34m ago

---

**[Iran war live: IRGC says it will target US AI infrastructure if war resumes](https://www.aljazeera.com/news/liveblog/2026/12/25/iran-war-live-us-says-iran-lying-about-tankers-hitting-mines-in-hormuz)**

Brigadier General Hossein Mohebbi says Tehran planning to strike US investments worth hundreds of billions of dollars.

Al Jazeera • 5h ago

---

---

## HackerNews: "ai"

**[Open-source AI backers are organizing for a Washington fight](https://news.ycombinator.com/item?id=51027595)**

“We’re in coalition-building mode,” one advocate said.

⬆️ 1812 • 💬 636 • 1d ago • [semafor.com](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight)

---

**[Jensen Huang says Nvidia will now be a frontier AI model company](https://news.ycombinator.com/item?id=51036170)**

In his first interview since reinstatement, Jensen Huang says Nvidia will be a frontier AI model company — and will rent, not sell, chips where questions exist.

⬆️ 1247 • 💬 747 • 1d ago • [Vector Wire](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)

---

**[Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411)**

⬆️ 839 • 💬 114 • 2d ago

---

**[Ask HN: Will "AI Safety and Guardrails" ultimately lead us to a dystopia?](https://news.ycombinator.com/item?id=51020354)**

⬆️ 537 • 💬 441 • 2d ago

---

**[I do not consent to be governed by AI corporations](https://news.ycombinator.com/item?id=51011848)**

...just in case there was any doubt. 

Warning - it's Christmas break and this will be a slightly rambling post. Also, these views are my own, and do not in...

⬆️ 505 • 💬 261 • 2d ago • [Human Paradox](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/)

---

**[Show HN: Tracking HN sentiment on AI labs and their models](https://news.ycombinator.com/item?id=51026332)**

I wanted to quantify the recent sentiment shift on Anthropic and built a simple classifier for tracking sentiment by lab and model.

⬆️ 489 • 💬 241 • 1d ago • [adriankrebs.ch](https://www.adriankrebs.ch/hn-lab-sentiment/)

---

**[A full 0-click AirDrop chain from a TLS bug](https://news.ycombinator.com/item?id=51043148)**

A full 0-click AirDrop chain from a TLS bug, plus a second attack using stolen device credentials.

⬆️ 397 • 💬 116 • 18h ago • [Calif](https://calif.io/research/airdrop)

---

**[Air Force shoots down probable drone suspected of violating Finnish airspace](https://news.ycombinator.com/item?id=51023153)**

The device is believed to have crossed Finland's eastern border before it was intercepted by Hornet fighter jets near the town of Pihtipudas.

⬆️ 352 • 💬 417 • 2d ago • [News](https://yle.fi/a/74-20263893)

---

**[AI is worse for the climate than previously known](https://news.ycombinator.com/item?id=51013474)**

This article first appeared on Yale Climate Connections and is republished here under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License.

⬆️ 247 • 💬 167 • 2d ago • [Skeptical Science](https://skepticalscience.com/ai-worse-for-climate.html)

---

**[Firecracker vs. GVisor for AI Agent Sandboxes](https://news.ycombinator.com/item?id=51028083)**

Compare Firecracker and gVisor for AI agent sandboxes across isolation, Linux and Docker compatibility, 2026 security disclosures, GPU support, and pause/resume.

⬆️ 216 • 💬 108 • 1d ago • [E2B](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)

---

---

## YouTube Videos: "ai"

**[Emma AI Is HORRIFYING..](https://www.youtube.com/watch?v=c8m386zLmNU)**

LHS THANK YOU FOR WATCHING AND SUPPORTING ME NEW VIDS DAILY PLS SUBSCRIBE! https://discord.gg/W3swpgrdkj ...

📺 Luvhilal

👁️ 221K • 👍 2K • 💬 377 • ⏱️ 18:17 • 2d ago

---

**[Anthropic Just Revealed MODEL 8…](https://www.youtube.com/watch?v=b9L79f-DVIc)**

Anthropic just revealed Model 8, an unreleased AI model that's getting significantly better at one of the key aspects of building ...

📺 AI Copium

👁️ 249K • 👍 3K • 💬 453 • ⏱️ 13:46 • 19h ago

---

**[OpenAI boss makes urgent call for action on advanced AI | Simon Marks](https://www.youtube.com/watch?v=1aiFYHiADNo)**

Simon Marks reacts as OpenAI boss Sam Altman urgently calls for government action on advanced AI. Listen to the full show on ...

📺 LBC

👁️ 156K • 👍 1K • 💬 478 • ⏱️ 7:33 • 1d ago

---

**[My Chat with AI Emma Should Scare the Hell Out of You | The Joy Reid Show](https://www.youtube.com/watch?v=txtYBFaMOpc)**

After I spoke with Nuance Labs' creation AI Emma, AI expert Aya Ibrahim weighs in on the potential dangers of artificial ...

📺 The Joy Reid Show

👁️ 326K • 👍 9K • 💬 2K • ⏱️ 29:05 • 2d ago

---

**[AI Expert Predicts a Brutal 2027 + Anthropic&#39;s HUGE Problem](https://www.youtube.com/watch?v=YJEjI14XFPY)**

Are we witnessing the greatest technological revolution of our lifetime, or have investors gotten way ahead of themselves?

📺 Anthony Scaramucci

👁️ 103K • 👍 1K • 💬 223 • ⏱️ 33:06 • 1d ago

---

**[The worst AI scams I’ve ever bought 👀](https://www.youtube.com/watch?v=j-yWb6ao7Ok)**

📺 Maggie McGaugh

👁️ 140K • 👍 5K • 💬 54 • ⏱️ 1:06 • 23h ago

---

**[Unfortunately, Anthropic is Losing Control of its AI Agents](https://www.youtube.com/watch?v=2oKuX4ff6qw)**

Inside Anthropic, AI agents are assigning tasks, making decisions and checking each other's work. So how much control do ...

📺 StudyTech AI

👁️ 21K • 👍 177 • 💬 29 • ⏱️ 26:08 • 22h ago

---

**[Someone Sneezed in the AI Group Chat… It Wasn&#39;t Me 💀](https://www.youtube.com/watch?v=but778-XBsw)**

GET YOUR NAME IN MY NEXT VIDEO → https://ko-fi.com/s/0f7e332fee The AIs are updating THE LIST… get officially spared ...

📺 It's Volto

👁️ 97K • 👍 467 • 💬 75 • ⏱️ 6:01 • 2d ago

---

**[New AI Appeared on YouTube — Do This Before Watching Videos!](https://www.youtube.com/watch?v=aoQFs1FNwOg)**

A new AI assistant has appeared on YouTube, but there are a few important things you should know before using it. In this video ...

📺 Useful Things

👁️ 315K • 👍 7K • 💬 409 • ⏱️ 3:37 • 2d ago

---

**[Jon Stewart just wants AI to shut the f**k up #DailyShow #JonStewart #AI](https://www.youtube.com/watch?v=OCDDgAyPlJs)**

📺 The Daily Show

👁️ 135K • 👍 5K • 💬 110 • ⏱️ 0:33 • 21h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 64,525 • ❤️ 1,882 • 6d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 47,052 • ❤️ 2,745 • 4d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 18,818 • ❤️ 1,073 • 1d ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 210,061 • ❤️ 5,082 • 11d ago

---

**[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)**

*Z.ai*

`text-generation` `754.0B`

⬇️ 9,103 • ❤️ 833 • 2d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 536,454 • ❤️ 11,688 • 17d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 3,129,709 • ❤️ 945 • 4d ago

---

**[Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `27.9B`

⬇️ 3,696,798 • ❤️ 1,085 • 3d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 91,089 • ❤️ 1,016 • 3d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,746,539 • ❤️ 17,230 • 29d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 13 • 💬 1 • ⭐ 9,741 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 33,280 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 92 • 💬 6 • ⭐ 1,252 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 30 • 💬 3 • ⭐ 2,805 • 18d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 120 • 💬 10 • ⭐ 14,606 • 24d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 290 • 💬 2 • ⭐ 1,290 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation](https://huggingface.co/papers/2612.29558)**

*Remy Sabathier, David Novotny, Niloy J. Mitra et al. (4 authors)*

🏢 AI at Meta

ActionMeshV2 animates a 3D asset by separating its identity from pose and generating compact pose sequences with a video-conditioned motion diffusion model, enabling fast, stable animation for meshes and 3D Gaussians.

▲ 12 • 💬 3 • ⭐ 361 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.29558) • [💻 code](https://github.com/facebookresearch/ActionMeshV2) • [🔗 project](https://actionmeshv2.rsabathier.com/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 127,325 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 18 • 💬 3 • ⭐ 837 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 185 • 💬 3 • ⭐ 2,586 • 22d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 38.1k • 🔱 2.9k • 8h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.6k • 🔱 969 • 4d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 6.5k • 🔱 813 • 3d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 6.4k • 🔱 1.0k • 7h ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 5.6k • 🔱 130 • 2m ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.3k • 🔱 273 • 4d ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 4.3k • 🔱 708 • 26m ago

---

**[codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron)**

Your own voice AI assistant for Windows and Android, for $0. Talk to it, or let Pilot use your PC or phone for you. Asks before anything risky. Free AI keys or fully offline. Open source, built on Stanford's OpenJarvis.

`Python` `ai-agent` `ai-assistant` `android` `computer-use` `jarvis`

⭐ 4.2k • 🔱 670 • 53m ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One 1.25 MB file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 4.0k • 🔱 365 • 23h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.4k • 🔱 410 • 14d ago

---

---

*Generated by PeekDeck - A glance is all you need*
