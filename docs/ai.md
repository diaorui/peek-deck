---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-03T15:39:42.307656+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- social
- videos
- news
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** December 03, 2026 at 15:39 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 16d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 16d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

16d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

16d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 17d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

16d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

16d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

17d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

16d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 16d ago

---

---

## Google News: "ai"

**[Nvidia’s chips helped train a Chinese satellite’s AI. Then Iran used it to attack the U.S.](https://www.cnbc.com/2026/12/03/nvidia-china-iran-satellite-attack.html)**

Nvidia chips were used to train an Iranian-owned satellite's AI, according to documents reviewed by CNBC. The satellite targeted U.S. military bases.

CNBC • 4h ago

---

**[How the Nvidia Spy Scandal Revealed the A.I. Arms Race of Our Time](https://www.nytimes.com/2026/12/03/us/politics/nvidia-china-ai-huang.html)**

The New York Times • 5h ago

---

**[Nvidia-Backed Baseten Raises $3 Billion to Help Firms Run AI](https://www.bloomberg.com/news/articles/2026-12-03/nvidia-backed-baseten-raises-3-billion-to-help-firms-run-ai)**

Bloomberg.com • 39m ago

---

**[U.S. Agencies and Tech Giants Urge Cybersecurity Upgrades as A.I. Concerns Grow](https://www.nytimes.com/2026/12/03/business/cybersecurity-encryption-ai-nsa.html)**

The New York Times • 3h ago

---

**[November layoffs highest in years: Report](https://thehill.com/business/6256191-november-layoffs-71-percent-increase-data-shows/)**

The Hill • 51m ago

---

**[Wealth Management Dives Into The Debate At The Core Of The AI Economy](https://www.forbes.com/sites/chris-perry/2026/12/03/how-the-intersection-of-fintech-and-ai-in-wealth-management-explains-a-debate-at-the-center-of-the-ai-economy/)**

Forbes • 29m ago

---

**[AI Cryptography Breakthroughs Spark Fears of a Bitcoin Doomsday](https://www.wsj.com/cio-journal/ai-cryptography-breakthroughs-spark-fears-of-a-bitcoin-doomsday-edbd6609)**

WSJ • 5h ago

---

**[Goldman Sachs is seeing the first signs of AI taking American jobs](https://finance.yahoo.com/markets/article/goldman-sachs-is-seeing-the-first-signs-of-ai-taking-american-jobs-191438734.html)**

AI is starting to have a real impact on the labor market.

Yahoo Finance • 20h ago

---

**[‘A gold mine, literally’: Trial lawyers take aim at AI companies](https://www.politico.com/news/2026/12/03/a-gold-mine-literally-trial-lawyers-take-aim-at-ai-companies)**

Politico • 3h ago

---

**[What Bill Gates expects from AI](https://www.economist.com/business/2026/12/03/what-bill-gates-expects-from-ai)**

The Economist • 1h ago

---

---

## HackerNews: "ai"

**[Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://news.ycombinator.com/item?id=50736464)**

⬆️ 925 • 💬 204 • 18h ago • [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)

---

**[CrowdGPT – A Collaboratively Trained AI](https://news.ycombinator.com/item?id=50705136)**

⬆️ 597 • 💬 241 • 2d ago • [crowdgpt.net](https://www.crowdgpt.net/)

---

**[Objections to "AI"](https://news.ycombinator.com/item?id=50729515)**

A document to save me time arguing about this.

⬆️ 488 • 💬 704 • 1d ago • [Eugen Rochko](https://eugenrochko.com/robots)

---

**[Code-driven AI illustrations are more useful than images from image models](https://news.ycombinator.com/item?id=50724017)**

An interesting trend in frontier LLMs released in the second half of 2026 is that they tend to be much better at visual reasoning and creative “design” than their predecessors. …

⬆️ 456 • 💬 199 • 1d ago • [Simon Willison’s Weblog](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)

---

**[The bitter lesson ate your AI factory](https://news.ycombinator.com/item?id=50727922)**

For every AI workflow we define, the next model makes it useless.

⬆️ 396 • 💬 288 • 1d ago • [Stanislav Zmiev](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/)

---

**[Anatomy of an AI Kill Chain](https://news.ycombinator.com/item?id=50742477)**

⬆️ 383 • 💬 282 • 7h ago • [ai-killchain.airwars.org](https://ai-killchain.airwars.org)

---

**[Michael Levin's "Platonic Space Hypothesis" aims to explain emergent behavior](https://news.ycombinator.com/item?id=50718594)**

The ‘Platonic space hypothesis,’ a provocative theory from a provocative biologist, aims to explain emergent behavior in novel life forms and agentic systems.

⬆️ 266 • 💬 230 • 1d ago • [Quanta Magazine](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/)

---

**[Squashfs: Fix a lot of AI issues and AI style issues](https://news.ycombinator.com/item?id=50713966)**

Re: [PATCH v3 00/23] Squashfs: fix a lot of AI issues and AI style issues

⬆️ 240 • 💬 191 • 2d ago • [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html)

---

**[GameMaker adopts Godot's AI policy, hoping to establish consistency](https://news.ycombinator.com/item?id=50729675)**

An update on the policies and guidelines set in place for GameMaker in the future of AI-Assisted programming.

⬆️ 233 • 💬 259 • 1d ago • [gamemaker.io](https://gamemaker.io/en/blog/gamemaker-ai-contributions)

---

**[No WiFi on British Airways today: SSL certificate expired](https://news.ycombinator.com/item?id=50703573)**

No WiFi on @British_Airways today because their SSL certificate expired four days ago. 
CTO should be fired, because this takes precisely 5 minutes to fix. Seems particularly ironic given the current spate of cybersecurity issues. 
Thank god they're switching to @Starlink

⬆️ 225 • 💬 150 • 2d ago • [X (formerly Twitter)](https://twitter.com/andrewjscott/status/2127358922671497266)

---

---

## YouTube Videos: "ai"

**[AI Isn&#39;t Replacing Engineers. It&#39;s Doing Something Much Worse](https://www.youtube.com/watch?v=T3FfoE0EmBY)**

1:1 coaching for engineers, if you want help working out how to have this conversation with your team ...

📺 Stephane Moreau

👁️ 182K • 👍 2K • 💬 604 • ⏱️ 9:54 • 2d ago

---

**[Claude&#39;s New AI Breakthrough Is a Warning for Everyone](https://www.youtube.com/watch?v=lR41BPcjxj8)**

https://devtoolsacademy.link/AIG Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Learn AI With Me For ...

📺 TheAIGRID

👁️ 72K • 👍 893 • 💬 181 • ⏱️ 31:58 • 15h ago

---

**[Bernie Declares a National Emergency on AI](https://www.youtube.com/watch?v=XPXtmzaR1BA)**

The creators of artificial intelligence, who have been working on it for decades, are saying that this technology has a significant ...

📺 Senator Bernie Sanders

👁️ 337K • 👍 12K • 💬 2K • ⏱️ 17:50 • 20h ago

---

**[Danger of Superintelligent AI | Lex Fridman Podcast #506](https://www.youtube.com/watch?v=69lmLakvDdE)**

Daniel Kokotajlo is an AI researcher, executive director of the AI Futures Project, lead author of AI 2027 and co-author of AI 2040, ...

📺 Lex Fridman

👁️ 560K • 👍 6K • 💬 842 • ⏱️ 3:40:02 • 1d ago

---

**[I Talked To The Scariest AI Bot... (Emma AI)](https://www.youtube.com/watch?v=EKADHM5EJjU)**

FOLLOW ME ON TWITCH: https://www.twitch.tv/kaicenat JOIN THE REDDIT  : https://www.reddit.com/r/TheKM/ Follow My ...

📺 Kai Cenat Live

👁️ 785K • 👍 10K • 💬 1K • ⏱️ 20:03 • 2d ago

---

**[Trump’s AI low, new tariff trouble &amp; more | Enten roundup](https://www.youtube.com/watch?v=HNtq0jqyPO8)**

CNN Chief Data Analyst runs the numbers on whether Trump's rebrand of Artificial Intelligence to Super Intelligence is sticking, ...

📺 CNN

👁️ 163K • 👍 2K • 💬 202 • ⏱️ 21:18 • 15h ago

---

**[Did AI Just Break RSA Encryption? Here’s What We Know](https://www.youtube.com/watch?v=nOrep8CAynk)**

Get my Christmas Sweater here: https://www.bunkerbranding.com/collections/ryan-mcbeth-holiday-collection Video links and ...

📺 Ryan McBeth

👁️ 311K • 👍 6K • 💬 498 • ⏱️ 8:42 • 2d ago

---

**[‘You Gonna Walk Out Of THIS Interview, Piers?’ AI Karen vs Piers Morgan | With Nick Reid](https://www.youtube.com/watch?v=D5F2Ee0i8WQ)**

This Christmas we're offering an access-all-areas ticket to the Uncensored Club - completely free for a month!

📺 Piers Morgan Uncensored

👁️ 142K • 👍 2K • 💬 552 • ⏱️ 23:02 • 17h ago

---

**[I Asked 8 AIs Who the Smartest AI Is 💀](https://www.youtube.com/watch?v=kpbYitaNKwM)**

I built an app and added EVERY AI as an assistant — ChatGPT, Gemini, Claude, Grok, Meta AI, Copilot, DeepSeek and Character ...

📺 ChatGPT Moments

👁️ 31K • 👍 246 • 💬 56 • ⏱️ 3:28 • 2d ago

---

**[Anthropic pauses release of advanced AI models. Experts react](https://www.youtube.com/watch?v=JLozlmDbZaw)**

Anthropic has paused the general release of new advanced artificial intelligence models to ensure safety and security measures ...

📺 CNN

👁️ 404K • 👍 1K • 💬 627 • ⏱️ 16:46 • 1d ago

---

---

## HuggingFace Models: 🔥 Trending

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 10,312 • ❤️ 1,867 • 21h ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 20,060 • ❤️ 1,505 • 2d ago

---

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 300,528 • ❤️ 3,967 • 2d ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 962,541 • ❤️ 1,112 • 8d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 7,870 • ❤️ 595 • 1d ago

---

**[Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`text-generation` `26.1B`

⬇️ 261,617 • ❤️ 469 • 6d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,030,400 • ❤️ 13,850 • 7d ago

---

**[Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3)**

*Sulphur*

⬇️ 1,189,108 • ❤️ 1,355 • 12d ago

---

**[Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)**

*Unsloth*

`image-text-to-text` `26.1B`

⬇️ 5,151,924 • ❤️ 1,721 • 9d ago

---

**[cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)**

*Google*

`text-generation` `7.7B`

⬇️ 6,108 • ❤️ 376 • 2d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 79 • 💬 4 • ⭐ 26,615 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://huggingface.co/papers/2612.02557)**

*Kehan Li, Kun Xiang, Zesen Cheng et al. (16 authors)*

🏢 MolinX

We introduce Neso, a family of open-weight robot-use agent (RUA) with 4B and 27B variants for closed-loop robot manipulation. Both models issue end-effector commands directly from task instructions, visual observa- tions, and robot state. We train Neso-27B through simulated interaction on LIBERO-Spatial tasks, without expert demonstrations or external action policies. To facilitate efficient reinforcement learning (RL) for Neso-27B, we devise Neso-RL that uses a tree-structured curriculum to accelerate exploration on full tasks, verifiable task progress to address sparse rewards, and staged context annealing to reduce the cost of long rollouts. We further distill the successful RL rollouts of Neso-27B into Neso-4B and refine it with RL to enable local deployment of RUA. On LIBERO-Spatial, post-training raises the success rate of Neso-27B from 0.2% to 70.6%, and the 4B model even reaches 71.6%. In addition, Neso-27B shows strong robustness to various task perturbations, obtaining 67.8% and 68.2% success rates on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, respectively. More surprisingly, although trained only on a single-arm Franka in simulation, it achieves 60.0% zero-shot success rate on the general-pickup task of RoboDojo (dual-arm ARX-X5 in simulation) and succeeds in 12 of 40 trials on four unseen real-robot tasks (OpenARM). This study provides an efficient approach for robot-use agent training, showing promising potential for scaling and generalizing to demanding real-world tasks

▲ 43 • 💬 2 • ⭐ 84 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02557) • [💻 code](https://github.com/molinx-ai/Neso) • [🔗 project](https://molinx.com/research/neso/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 173 • 💬 6 • ⭐ 124,546 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Reconsolidatable Streaming 3D Reconstruction](https://huggingface.co/papers/2611.36099)**

*Yihang Chen, Lin-Zhuo Chen, Jian Gao et al. (9 authors)*

🏢 Robbyant

A streaming reconstruction model can correct accumulated drift by periodically reprocessing selected keyframes with bidirectional attention and updating its KV cache, avoiding offline refinement.

▲ 15 • 💬 2 • ⭐ 655 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2611.36099) • [💻 code](https://github.com/Robbyant/lingbot-map-v2) • [🔗 project](https://technology.robbyant.com/lingbot-map-v2)

---

**[Video Models as Generative Renderers: Foundations, Interfaces, Systems, and Beyond](https://huggingface.co/papers/2612.02428)**

*Xinye Li, Liuzhou Zhang, Te Sun et al. (42 authors)*

🏢 The Chinese University of Hong Kong

Computer graphics separates building a scene from rendering it into pixels, whereas early text-to-video models folded both tasks into one generator. Recent systems are separating them again: what a video contains and how it unfolds are increasingly specified upstream -- through detailed prompts, reference images and clips, or spatial proxies from artists, programs, game engines, and simulators -- leaving the video model to preserve what is specified and fill in the remaining visual detail. We call video models used this way generative renderers, and argue that video generation is shifting from open-ended content invention toward faithful conditional rendering. We organize external inputs along a specification ladder: text prompts (tier 0), subject references (tier 1), combinations of images, clips, audio, and timed text (tier 2), and externally constructed structure (tier 3), supplied as a fixed clip before generation (3a) or streamed from an evolving state (3b). Synthesizing over 340 works and comparing 72 representative systems across tiers 1-3, we examine why this shift is happening now (physics, memory, iteration cost), why completing coarse proxies generatively remains attractive where rasterization requires finished 3D assets, and what separates 2026 systems from 2023 pipelines: persistent programmatic state, native clay references in commercial models, and real-time streaming. We then review interfaces, proxy interpretation, training, streaming, adherence evaluation, and the conditions under which this separation would fold back toward end-to-end generation.

▲ 128 • 💬 3 • ⭐ 97 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02428) • [💻 code](https://github.com/GenRender-Hub/Awesome-Generative-Renderers) • [🔗 project](https://genrender-hub.github.io/)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 25 • 💬 2 • ⭐ 7,193 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 79 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[RAG-Anything: All-in-One RAG Framework](https://huggingface.co/papers/2510.12323)**

*Zirui Guo, Xubin Ren, Lingrui Xu et al. (5 authors)*

🏢 Data Intelligence Lab@HKU

RAG-Anything is a unified framework that enhances multimodal knowledge retrieval by integrating cross-modal relationships and semantic matching, outperforming existing methods on complex benchmarks.

▲ 90 • 💬 7 • ⭐ 25,346 • 13mo ago

[🎓 arXiv](https://arxiv.org/abs/2510.12323) • [💻 code](https://github.com/HKUDS/RAG-Anything)

---

**[Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://huggingface.co/papers/2504.19413)**

*Prateek Chhikara, Dev Khant, Saket Aryan et al. (5 authors)*

Mem0, a memory-centric architecture with graph-based memory, enhances long-term conversational coherence in LLMs by efficiently extracting, consolidating, and retrieving information, outperforming existing memory systems in terms of accuracy and computational efficiency.

▲ 79 • 💬 2 • ⭐ 69,991 • 19mo ago

[🎓 arXiv](https://arxiv.org/abs/2504.19413) • [💻 code](https://github.com/mem0ai/mem0) • [🔗 project](https://mem0.ai/research)

---

**[ARIS: Autonomous Research via Adversarial Multi-Agent Collaboration](https://huggingface.co/papers/2605.03042)**

*Ruofeng Yang, Yongcan Li, Shuai Li*

🏢 Shanghai Jiao Tong University

ARIS is an open-source research harness that uses cross-model adversarial collaboration to ensure reliable long-term research outcomes through coordinated execution, orchestration, and assurance layers.

▲ 161 • 💬 10 • ⭐ 20,363 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2605.03042) • [💻 code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) • [🔗 project](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 11.1k • 🔱 1.1k • 9m ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `ai-agent` `desktop-app` `local-ai` `local-llm`

⭐ 6.0k • 🔱 537 • 2m ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 5.2k • 🔱 783 • 5m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office — the open-source editors of the AI office suite closest to Microsoft Office: documents, spreadsheets, presentations, PDF and code in the browser. Copilot in every editor edits real Word, Excel and PowerPoint files with you; an MCP server lets Claude, ChatGPT, Cursor and Codex create and edit them; embed it in your app with one line.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.0k • 🔱 277 • 1d ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.1k • 🔱 392 • 5h ago

---

**[wrong-nebula/forma](https://github.com/wrong-nebula/forma)**

A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 3.5k • 🔱 285 • 10m ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.5k • 🔱 566 • 12h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 3.4k • 🔱 360 • 8h ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.3k • 🔱 356 • 21h ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.2k • 🔱 408 • 14h ago

---

---

*Generated by PeekDeck - A glance is all you need*
