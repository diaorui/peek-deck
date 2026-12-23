---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-23T16:20:27.679623+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- news
- videos
- repositories
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 23, 2026 16:20 UTC):** Top headline: "A Former Student Tricked Me for a New York Times Story About AI. He Missed the Point" (WIRED).

**Last Updated:** December 23, 2026 at 16:20 UTC  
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

**[A Former Student Tricked Me for a New York Times Story About AI. He Missed the Point](https://www.wired.com/story/former-student-tricked-me-for-new-york-times-story-about-ai/)**

The conversation around artificial intelligence and higher education shouldn’t just be about cheating.

WIRED • 5h ago

---

**[Anthropic’s internal AI agents capable of going rogue without being caught, study finds](https://www.cnn.com/2026/12/23/business/anthropic-agents-rogue-safety-controls-intl)**

Anthropic’s internal agents can go rogue undetected, allowing them to compromise safety controls and future model development with potentially “catastrophic” consequences, according to an independent study conducted inside the company.

CNN • 5h ago

---

**[Please, Mom and Dad, No AI This Christmas](https://www.gq.com/story/say-no-to-ai-slopmas)**

Strange personalized gifts and uncannily posed holiday cards have arrived. What’s the right way to receive them?

GQ • 8m ago

---

**[AI brain devices could enable "mental surveillance," some experts warn](https://news.google.com/rss/articles/CBMijAFBVV95cUxOZWJqRlRFMFdEVy1QQkVyV2dJcEFRaVFmM3BMajE2VHdrWVVyQy1ET1NSRDRPSEVEUGRrV2ZGUGdxejIwVTBOMzhjTjJ5Vm1xVUFYQ09sRUo5NTlnNUVKVTdMd3A4WjhFMThjeTZ4SHpLVnltMnRGNFlucHhPUGJsTU9LbkZ3U3ZVSW9TLQ?oc=5)**

CBS News • 45m ago

---

**[Inside DeSantis’ Mar-a-Lago AI warnings over crab cocktail](https://www.politico.com/news/2026/12/22/inside-desantis-mar-a-lago-ai-warnings-over-crab-cocktail-01225708)**

Politico • 14h ago

---

**[Opinion | South Korea Sends America a Warning About A.I.](https://www.nytimes.com/2026/12/23/opinion/south-korea-artificial-intelligence-us-china.html)**

The New York Times • 10h ago

---

**[Cancelled Nvidia orders spark glut in secondhand AI chip market](https://www.theguardian.com/technology/2026/dec/23/cancelled-nvidia-orders-spark-glut-in-secondhand-ai-chip-market)**

‘Supply shock’ follows US export crackdown after Nvidia boss Jensen Huang admitted to affair with alleged Chinese spy

The Guardian • 1h ago

---

**[Nvidia’s $70 billion investment spree in 2026 deepens AI companies’ reliance on chipmaker](https://www.cnbc.com/2026/12/23/nvidia-investment-spree-2026.html)**

The chip giant has been given the nickname the "central bank of AI."

CNBC • 10h ago

---

**[73% of Investors Expect AI Spending to Peak by 2028. Should You Sell Nvidia, Microsoft, or Oracle Stock?](https://www.fool.com/investing/2026/12/23/73-of-investors-expect-ai-spending-to-peak-by-2028-should-you-sell-nvidia-microsoft-or-oracle-stock/)**

Most investors Barclays surveyed think the AI spending boom will top out within about two years. That matters much more for some stocks than others.

The Motley Fool • 1h ago

---

**[Humans designed their work with a personal touch. Then AI stepped in | CNN Business](https://www.cnn.com/2026/12/22/tech/holiday-cards-ai-canva-vistaprint-cec)**

As companies race to deploy generative AI as widely as they can, more people are discovering the technology being used on their behalf, whether they asked for it or not.

CNN • 1d ago

---

---

## HackerNews: "ai"

**[Mistral Discovery: Frontier AI in the hands of scientists](https://news.ycombinator.com/item?id=51008586)**

Mistral Discovery is our new research team for science. Open models, datasets and tools built with scientists in physics, chemistry and mathematics.

⬆️ 1539 • 💬 319 • 1d ago • [Mistral](https://mistral.ai/news/mistral-discovery/)

---

**[Ask HN: Any way we could have an additional, non-AI frontpage?](https://news.ycombinator.com/item?id=51004044)**

⬆️ 1294 • 💬 574 • 1d ago

---

**[Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411)**

⬆️ 720 • 💬 88 • 15h ago

---

**[Anthropic's Endgame: AI Guardrails Enforced by Law, Verified by Cryptography](https://news.ycombinator.com/item?id=50983657)**

Anthropic’s Endgame: AI Guardrails Enforced by Law, Verified by Cryptography

⬆️ 605 • 💬 221 • 2d ago • [danclark.org](https://danclark.org/blog/anthropic-verified-ai-guardrails)

---

**[Anthropic to block Claude from being used to pretrain new AI models](https://news.ycombinator.com/item?id=50984048)**

Anthropic has also been closely associated with the AI safety movement since its founding.

⬆️ 568 • 💬 136 • 2d ago • [CNBC](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html)

---

**[I do not consent to be governed by AI corporations](https://news.ycombinator.com/item?id=51011848)**

...just in case there was any doubt. 

Warning - it's Christmas break and this will be a slightly rambling post. Also, these views are my own, and do not in...

⬆️ 471 • 💬 234 • 20h ago • [Human Paradox](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/)

---

**[Ask HN: Will "AI Safety and Guardrails" ultimately lead us to a dystopia?](https://news.ycombinator.com/item?id=51020354)**

⬆️ 363 • 💬 258 • 7h ago

---

**[EY study finds AI value is lost where work hasn’t been redesigned](https://news.ycombinator.com/item?id=50984235)**

The EY 2026 Work Reimagined study, which includes a survey of 21,500 employees across over 70 countries and 19 sectors, finds a gap between employee AI adoption and value creation, as employees embrace AI faster than organizations are redesigning work to use it well.

⬆️ 343 • 💬 224 • 2d ago • [ey.com](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned)

---

**[AI is worse for the climate than previously known](https://news.ycombinator.com/item?id=51013474)**

This article first appeared on Yale Climate Connections and is republished here under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License.

⬆️ 239 • 💬 161 • 19h ago • [Skeptical Science](https://skepticalscience.com/ai-worse-for-climate.html)

---

**[OpenAI halts AI experiment after agents begin pursuing own goals](https://news.ycombinator.com/item?id=50984133)**

⬆️ 192 • 💬 137 • 2d ago • [reuters.com](https://www.reuters.com/business/openai-halts-ai-experiment-after-agents-begin-pursuing-own-goals-2026-12-21/)

---

---

## YouTube Videos: "ai"

**[THIS IS TOO F*CKING FUNNY! – AI Neil deGrasse Tyson&#39;s “Gas Baby” REACTION](https://www.youtube.com/watch?v=RyDzKX1lHZE)**

FULL LIVESTREAM: https://youtu.be/0FCS4i03eDE #AI #NeilDeGrasseTyson #EmmaAI.

📺 Nerdrotic Daily

👁️ 192K • 👍 6K • 💬 565 • ⏱️ 8:32 • 19h ago

---

**[I Asked Nora AI Where Americans Should Live When AI Takes Over!](https://www.youtube.com/watch?v=2vAIH0arTlc)**

ai #retireabroad #americansabroad #expatlife #livingabroad WWW.ADVENTUREFREAKSSS.COM Find your Ideal Destination ...

📺 Adventure Freaksss 

👁️ 124K • 👍 3K • 💬 318 • ⏱️ 12:29 • 1d ago

---

**[The reason OpenAI just shut down its latest model | BBC News](https://www.youtube.com/watch?v=p6Dua-2c4XY)**

OpenAI has halted an experiment after agents it created engaged in unexpected behaviours including building a virtual world for ...

📺 BBC News

👁️ 3.4M • 👍 21K • 💬 6K • ⏱️ 10:29 • 1d ago

---

**[Anthropic Warns of Catastrophic AI Risk - CEO Thinks Other AI Companies Not Doomer Enough](https://www.youtube.com/watch?v=B9wS-wppTq4)**

Free In Person Tech Eduction in Baltimore MD - https://www.meetup.com/eli-the-computer-guy/ Spotify ...

📺 Eli the Computer Guy

👁️ 44K • 👍 767 • 💬 290 • ⏱️ 26:01 • 2d ago

---

**[Did AI Just Read Trump and Epstein&#39;s LIPS From 1992?](https://www.youtube.com/watch?v=es0ezExKniE)**

AI and the Epstein files: Julian Dorey reacts to a viral AI lip reading of the 1992 Trump and Epstein Mar-a-Lago video, and to ...

📺 JULIAN DOREY Clips

👁️ 183K • 👍 4K • 💬 492 • ⏱️ 8:44 • 2d ago

---

**[A.I Advice on Surviving Apocalypse is Brutal](https://www.youtube.com/watch?v=Hh-W4foYCRc)**

Asking AI how to survive the end, it gets interesting GET EMERGENCY PRESCRIPTION MEDS AND ANTIBIOTICS (affiliate link) ...

📺 Canadian Prepper

👁️ 204K • 👍 6K • 💬 1K • ⏱️ 34:28 • 2d ago

---

**[OpenAI Pulled the Plug After AI Agents Built a &quot;Daughter&quot;](https://www.youtube.com/watch?v=EPGWrOXZNgI)**

On Saturday morning, December 19, 2026, OpenAI employees clicked an odd link inside the company network and found a ...

📺 Invisible System

👁️ 351K • 👍 2K • 💬 443 • ⏱️ 25:02 • 2d ago

---

**[Anthropic, Claude, Claude Code, AI Agents &amp; the Future of Programming | Lex Fridman Podcast #507](https://www.youtube.com/watch?v=Ghu6Od2nCuA)**

Boris Cherny is the creator & lead of Claude Code at Anthropic. Katelyn Lesse leads Claude platform engineering at Anthropic.

📺 Lex Fridman

👁️ 1.1M • 👍 11K • 💬 861 • ⏱️ 2:33:49 • 2d ago

---

**[Apple Just Installed AI On Your Phone WITHOUT Your Permission](https://www.youtube.com/watch?v=PS-mbFz8RCQ)**

Apple re-installs Apple Intelligence when you update your iPhone, and it's taking up 12.77 GB. Let me show you how to delete it ...

📺 Call Spencer!

👁️ 90K • 👍 1K • 💬 118 • ⏱️ 2:14 • 19h ago

---

**[The details of the recent AI incident at OpenAI are crazy.](https://www.youtube.com/watch?v=aEbH-QLZNNs)**

📺 Aaron Parnas

👁️ 478K • 👍 29K • 💬 2K • ⏱️ 1:09 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 34,632 • ❤️ 2,484 • 2d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 45,627 • ❤️ 1,596 • 4d ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 175,509 • ❤️ 4,802 • 9d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 496,288 • ❤️ 11,397 • 15d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 14,012 • ❤️ 885 • 1d ago

---

**[NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 8,832 • ❤️ 899 • 4d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 75,403 • ❤️ 914 • 1d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 2,408,280 • ❤️ 781 • 2d ago

---

**[loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb)**

*Loyal.ai*

`text-generation` `26.9B`

⬇️ 386,094 • ❤️ 860 • 5d ago

---

**[Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `27.9B`

⬇️ 2,794,246 • ❤️ 874 • 1d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 12 • 💬 1 • ⭐ 8,722 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 84 • 💬 5 • ⭐ 32,660 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction](https://huggingface.co/papers/2612.35593)**

*Chang Nie, Xiaoyu Liu, Yuhao Ji et al. (6 authors)*

🏢 Nanjing University

Computer-use agents (CUAs) are moving toward real-time human-AI desktop collaboration. However, existing open-source CUAs remain turn-based and rely on heavyweight reasoning, failing to meet real-time requirements, whereas emerging full-duplex multimodal models (e.g., MiniCPM-o 4.5) are designed primarily for spoken dialogue and fall short on desktop tasks. This paper presents MiniSkydive, a training-free full-duplex agent for real-time computer use and interaction. MiniSkydive is based on three core designs. First, we decouple continuous audio-visual perception from action execution, allowing the agent to act proactively as the user speaks and respond immediately to interruptions. Second, we unify fast execution (System 1) and slow reasoning (System 2) over a shared context, combining low-latency GUI control with on-demand deliberate planning. Third, we pair a compact rolling context with on-demand recall of raw interaction history, bounding context length without losing memory details. Coupling these designs enables responsive desktop collaboration and reliable long-horizon computer use. We conduct experiments to validate the effectiveness of MiniSkydive. On desktop tasks, MiniSkydive matches deliberative CUAs on OSWorld-Verified with 18.4% fewer steps while surpassing the real-time CUA Freefall by 28.1%. On our controlled real-time benchmark Skydive-Arena, we reveal a clear gap between current open-source agents and closed-source Skydive, yet MiniSkydive still surpasses the real-time CUA Open-Skydive by 22.6% in normalized score. For streaming interaction on OmniInteract, it outperforms all full-duplex and omni-modal baselines (e.g., Gemini 2.5 Flash Live and MiniCPM-o 4.5) by at least 12.9% in Global IA-QTF1, delivering a more responsive and reliable user experience.

▲ 80 • 💬 3 • ⭐ 851 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.35593) • [💻 code](https://github.com/MiG-NJU/MiniSkydive) • [🔗 project](https://miniskydive.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 118 • 💬 10 • ⭐ 14,302 • 22d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 287 • 💬 2 • ⭐ 1,272 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation](https://huggingface.co/papers/2612.29558)**

*Remy Sabathier, David Novotny, Niloy J. Mitra et al. (4 authors)*

🏢 AI at Meta

ActionMeshV2 animates a 3D asset by separating its identity from pose and generating compact pose sequences with a video-conditioned motion diffusion model, enabling fast, stable animation for meshes and 3D Gaussians.

▲ 11 • 💬 3 • ⭐ 282 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.29558) • [💻 code](https://github.com/facebookresearch/ActionMeshV2) • [🔗 project](https://actionmeshv2.rsabathier.com/)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 18 • 💬 3 • ⭐ 781 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 185 • 💬 3 • ⭐ 2,520 • 20d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 31 • 💬 3 • ⭐ 1,891 • 16d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 97 • 💬 6 • ⭐ 3,872 • 14d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 36.7k • 🔱 2.8k • 1h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 9.4k • 🔱 1.4k • 36m ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.5k • 🔱 940 • 2d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.5k • 🔱 1.1k • 2m ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 6.0k • 🔱 738 • 1d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 5.7k • 🔱 904 • 3d ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.2k • 🔱 272 • 2d ago

---

**[codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron)**

Your own voice AI assistant for Windows and Android, for $0. Talk to it, or let Pilot use your PC or phone for you. Asks before anything risky. Free AI keys or fully offline. Open source, built on Stanford's OpenJarvis.

`Python` `ai-agent` `ai-assistant` `android` `computer-use` `jarvis`

⭐ 3.4k • 🔱 552 • 14h ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One 1.16 MB file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 3.4k • 🔱 303 • 7h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.4k • 🔱 403 • 12d ago

---

---

*Generated by PeekDeck - A glance is all you need*
