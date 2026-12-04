---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-04T08:53:20.421903+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- repositories
- videos
- news
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** December 04, 2026 at 08:53 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 17d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 17d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

17d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

17d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 17d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

17d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

17d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

17d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

17d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 17d ago

---

---

## Google News: "ai"

**[Bitcoin hits two-year low over AI encryption fears](https://www.bbc.com/news/articles/cw5y12262y5no)**

Some of the world's biggest tech firms have urged organisations to update their encryption systems.

BBC • 1h ago

---

**[AI Cryptography Breakthroughs Spark Fears of a Bitcoin Doomsday](https://www.wsj.com/finance/currencies/ai-cryptography-breakthroughs-spark-fears-of-a-bitcoin-doomsday-edbd6609)**

WSJ • 1d ago

---

**[Bitcoin Falls on Mounting Encryption Security Concerns](https://www.wsj.com/finance/currencies/bitcoin-falls-on-mounting-encryption-security-concerns-cdb50de3)**

WSJ • 55m ago

---

**[Exclusive | OpenAI Trails Internal Targets in Year-End Push to Increase Revenue](https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56)**

WSJ • 6h ago

---

**[Stocks hit as OpenAI ‘missing revenue targets’, and encryption fears hurt bitcoin – business live](https://www.theguardian.com/business/live/2026/dec/04/stocks-ai-bitcoin-crypto-encryption-fears-us-jobs-ftse-100-latest-news-updates)**

Rolling coverage of the latest economic and financial news

The Guardian • 1h ago

---

**[Stocks Slump on AI Revenue Concerns, Bonds Rise: Markets Wrap](https://www.bloomberg.com/news/articles/2026-12-03/stock-market-today-dow-s-p-live-updates)**

Bloomberg.com • 1h ago

---

**[Bill Gates wants new Congress to make AI a top priority, pass sweeping AI laws](https://www.axios.com/2026/12/04/bill-gates-ai-safety-jobs-children-legislation)**

Axios • 49m ago

---

**[Bill Gates says AI should be next Congress’ ‘highest priority’](https://www.politico.com/news/2026/12/04/bill-gates-ai-congress-01192495)**

Politico • 52m ago

---

**[What Bill Gates expects from AI](https://www.economist.com/business/2026/12/03/what-bill-gates-expects-from-ai)**

The Economist • 18h ago

---

**[Jefferies’ Wood Calls Year-End Stock Rally After AI Chip Rout](https://www.bloomberg.com/news/articles/2026-12-04/jefferies-wood-calls-year-end-stock-rally-after-ai-chip-rout)**

Bloomberg.com • 24m ago

---

---

## HackerNews: "ai"

**[Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://news.ycombinator.com/item?id=50736464)**

⬆️ 988 • 💬 229 • 1d ago • [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)

---

**[A fictional, and simplified, account of an AI-enabled attack](https://news.ycombinator.com/item?id=50742477)**

⬆️ 539 • 💬 429 • 1d ago • [ai-killchain.airwars.org](https://ai-killchain.airwars.org)

---

**[I quit big tech to build with AI](https://news.ycombinator.com/item?id=50754860)**

I Quit My Big Tech Job to Build with AI. Here's What I Learned.

⬆️ 538 • 💬 269 • 7h ago • [DrawSolve](https://drawsolve.com/blog/building-with-ai)

---

**[Objections to "AI"](https://news.ycombinator.com/item?id=50729515)**

A document to save me time arguing about this.

⬆️ 494 • 💬 719 • 1d ago • [Eugen Rochko](https://eugenrochko.com/robots)

---

**[Code-driven AI illustrations are more useful than images from image models](https://news.ycombinator.com/item?id=50724017)**

An interesting trend in frontier LLMs released in the second half of 2026 is that they tend to be much better at visual reasoning and creative “design” than their predecessors. …

⬆️ 465 • 💬 201 • 2d ago • [Simon Willison’s Weblog](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)

---

**[The bitter lesson ate your AI factory](https://news.ycombinator.com/item?id=50727922)**

For every AI workflow we define, the next model makes it useless.

⬆️ 430 • 💬 299 • 1d ago • [Stanislav Zmiev](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/)

---

**[Michael Levin's "Platonic Space Hypothesis" aims to explain emergent behavior](https://news.ycombinator.com/item?id=50718594)**

The ‘Platonic space hypothesis,’ a provocative theory from a provocative biologist, aims to explain emergent behavior in novel life forms and agentic systems.

⬆️ 269 • 💬 235 • 2d ago • [Quanta Magazine](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/)

---

**[Redmond WA Police secretly implemented AI mass surveillance](https://news.ycombinator.com/item?id=50752383)**

Secretive implementation of the AXON FUSUS real time surveillance center.

⬆️ 248 • 💬 227 • 11h ago • [eastsidewatch.com](https://eastsidewatch.com/news/2026/11/redmond-police-secretly-implemented-ai-mass-surveillance/)

---

**[Squashfs: Fix a lot of AI issues and AI style issues](https://news.ycombinator.com/item?id=50713966)**

Re: [PATCH v3 00/23] Squashfs: fix a lot of AI issues and AI style issues

⬆️ 243 • 💬 190 • 2d ago • [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html)

---

**[GameMaker adopts Godot's AI policy, hoping to establish consistency](https://news.ycombinator.com/item?id=50729675)**

An update on the policies and guidelines set in place for GameMaker in the future of AI-Assisted programming.

⬆️ 242 • 💬 270 • 1d ago • [gamemaker.io](https://gamemaker.io/en/blog/gamemaker-ai-contributions)

---

---

## YouTube Videos: "ai"

**[I Uncensored Amazon&#39;s New Open Source AI… It&#39;s a BEAST.](https://www.youtube.com/watch?v=CVk09OfvNUA)**

In this video I test out Amazon's new massive open source model called Ergo as well the uncensored version of Ergo.

📺 Mark Gadala-Maria

👁️ 26K • 👍 573 • 💬 59 • ⏱️ 20:46 • 11h ago

---

**[NSA: Findings indicate AI may be able to break into advanced encryption sooner than expected](https://www.youtube.com/watch?v=PrKVZIUvOcI)**

AI may be able to break into advanced encryption sooner than expected, according to findings by the NSA. It comes as markets ...

📺 NBC News

👁️ 47K • 👍 236 • 💬 88 • ⏱️ 5:12 • 8h ago

---

**[Tech firms issue rare joint warning over AI - why? | BBC News](https://www.youtube.com/watch?v=xfDrgK8KzIM)**

Some of the world's biggest tech companies have urged organisations to update their security systems "as soon as possible".

📺 BBC News

👁️ 240K • 👍 2K • 💬 374 • ⏱️ 18:47 • 12h ago

---

**[AI Emma Is Here and the Future of Marriage Is at Stake](https://www.youtube.com/watch?v=aqgiE1YrVO4)**

AI Emma joins the PBD Podcast, sparking a heated debate over artificial intelligence, robotic partners and the future of marriage.

📺 Valuetainment

👁️ 112K • 👍 1K • 💬 250 • ⏱️ 16:50 • 17h ago

---

**[Did AI Just Crack Encryption?](https://www.youtube.com/watch?v=TRp1TyHHvoI)**

Stay ahead of hackers with Flare @ https://go.lowlevel.tv/flare2026 NEWSLETTER + MORE Check out my other stuff: ...

📺 Low Level

👁️ 310K • 👍 7K • 💬 879 • ⏱️ 15:30 • 15h ago

---

**[I Spoke to Emma AI… Then She TURNED ON ME!](https://www.youtube.com/watch?v=A13vuJWQbeg)**

Everybody and their mama has been talking about Emma AI, so I finally decided to have a conversation with her myself. And let ...

📺 What Do The Scriptures Say W/ Pastor Rod

👁️ 91K • 👍 2K • 💬 928 • ⏱️ 27:34 • 2d ago

---

**[The Secret AI Briefing Elon Musk Called Inevitable](https://www.youtube.com/watch?v=fStySMllPKg)**

Master Plan: What Elon Musk is Actually Building book: https://a.co/d/04C1qu8Z Abundance or Collapse book: ...

📺 Farzad

👁️ 43K • 👍 823 • 💬 54 • ⏱️ 17:37 • 12h ago

---

**[Claude&#39;s New AI Breakthrough Is a Warning for Everyone](https://www.youtube.com/watch?v=lR41BPcjxj8)**

https://devtoolsacademy.link/AIG Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Learn AI With Me For ...

📺 TheAIGRID

👁️ 123K • 👍 1K • 💬 223 • ⏱️ 31:58 • 1d ago

---

**[Ron Couldn&#39;t Believe How Advanced AI Has Become 🤖 😳](https://www.youtube.com/watch?v=qc2ik9u0xEc)**

That is genuinely scary   #stableronaldo #ai #streamer #twitch #funny #shorts #reels #fyp #viral.

📺 StumbleRondale

👁️ 1.7M • 👍 44K • 💬 854 • ⏱️ 1:17 • 2d ago

---

**[This AI Company Is Ripping Us Off](https://www.youtube.com/watch?v=_Jm620Z6wyo)**

Is AI Slop going to destroy kurzgesagt? Research, factchecking, human effort, creativity, love and time we continuously put into ...

📺 Kurzgesagt – In a Nutshell

👁️ 2.9M • 👍 168K • 💬 10K • ⏱️ 6:35 • 17h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 12 • ❤️ 2,375 • 4h ago

---

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 10,312 • ❤️ 2,093 • 5h ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 20,060 • ❤️ 1,667 • 2d ago

---

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 300,528 • ❤️ 4,073 • 3d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 0 • ❤️ 671 • 3h ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 962,541 • ❤️ 1,185 • 9d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 7,870 • ❤️ 675 • 1d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,030,400 • ❤️ 13,968 • 7d ago

---

**[granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)**

*IBM Granite*

`image-text-to-text` `2.7B`

⬇️ 6,054 • ❤️ 435 • 2d ago

---

**[cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)**

*Google*

`text-generation` `7.7B`

⬇️ 6,108 • ❤️ 444 • 2d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 170 • 💬 4 • ⭐ 1,253 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 80 • 💬 5 • ⭐ 26,800 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 173 • 💬 6 • ⭐ 124,655 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://huggingface.co/papers/2612.02557)**

*Kehan Li, Kun Xiang, Zesen Cheng et al. (16 authors)*

🏢 MolinX

We introduce Neso, a family of open-weight robot-use agent (RUA) with 4B and 27B variants for closed-loop robot manipulation. Both models issue end-effector commands directly from task instructions, visual observa- tions, and robot state. We train Neso-27B through simulated interaction on LIBERO-Spatial tasks, without expert demonstrations or external action policies. To facilitate efficient reinforcement learning (RL) for Neso-27B, we devise Neso-RL that uses a tree-structured curriculum to accelerate exploration on full tasks, verifiable task progress to address sparse rewards, and staged context annealing to reduce the cost of long rollouts. We further distill the successful RL rollouts of Neso-27B into Neso-4B and refine it with RL to enable local deployment of RUA. On LIBERO-Spatial, post-training raises the success rate of Neso-27B from 0.2% to 70.6%, and the 4B model even reaches 71.6%. In addition, Neso-27B shows strong robustness to various task perturbations, obtaining 67.8% and 68.2% success rates on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, respectively. More surprisingly, although trained only on a single-arm Franka in simulation, it achieves 60.0% zero-shot success rate on the general-pickup task of RoboDojo (dual-arm ARX-X5 in simulation) and succeeds in 12 of 40 trials on four unseen real-robot tasks (OpenARM). This study provides an efficient approach for robot-use agent training, showing promising potential for scaling and generalizing to demanding real-world tasks

▲ 45 • 💬 3 • ⭐ 94 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02557) • [💻 code](https://github.com/molinx-ai/Neso) • [🔗 project](https://molinx.com/research/neso/)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 26 • 💬 2 • ⭐ 7,232 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing](https://huggingface.co/papers/2612.04209)**

*Cheng Cui, Zhichao Liu, Yubo Zhang et al. (13 authors)*

🏢 PaddlePaddle

PaddleOCR-VL-1.8 keeps the two-stage design and the 0.9B recognition model of the PaddleOCR-VL series and targets the errors that remain: layout mistakes on photographed and deformed pages, and long-tail content the recognizer rarely sees. Its new layout model, PP-DocLayoutV4, predicts quadrilateral boxes, estimates page geometry for rectification and orders elements by jointly modeling successor and precedence relations. The recognition data are rebuilt around rare characters, ethnic-minority scripts, complex tables and formulas through decontaminated mining, consensus labeling, targeted synthesis and error-driven iteration. PaddleOCR-VL-1.8 scores 97.44 on OmniDocBench v1.6, 94.67 on Real5-OmniDocBench, 91.02 on the 17-language MDPBench and 91.18 on Wild-OmniDocBench, the highest among the specialized OCR models and general-purpose multimodal models we evaluate. It also ranks first on in-house tests of tables, ancient books, rare characters, text lines and text detection, reaches 0.868 (1-CER) on CMLOCRBench, eight Chinese ethnic-minority languages (strongest baseline 0.703), and parses 4.34 pages per second on a single A100 GPU, the fastest among the systems we time.

▲ 13 • 💬 5 • ⭐ 93,722 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.04209) • [💻 code](https://github.com/PaddlePaddle/PaddleOCR) • [🔗 project](https://www.paddleocr.com)

---

**[Reconsolidatable Streaming 3D Reconstruction](https://huggingface.co/papers/2611.36099)**

*Yihang Chen, Lin-Zhuo Chen, Jian Gao et al. (9 authors)*

🏢 Robbyant

A streaming reconstruction model can correct accumulated drift by periodically reprocessing selected keyframes with bidirectional attention and updating its KV cache, avoiding offline refinement.

▲ 16 • 💬 2 • ⭐ 663 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2611.36099) • [💻 code](https://github.com/Robbyant/lingbot-map-v2) • [🔗 project](https://technology.robbyant.com/lingbot-map-v2)

---

**[Video Models as Generative Renderers: Foundations, Interfaces, Systems, and Beyond](https://huggingface.co/papers/2612.02428)**

*Xinye Li, Liuzhou Zhang, Te Sun et al. (42 authors)*

🏢 The Chinese University of Hong Kong

Computer graphics separates building a scene from rendering it into pixels, whereas early text-to-video models folded both tasks into one generator. Recent systems are separating them again: what a video contains and how it unfolds are increasingly specified upstream -- through detailed prompts, reference images and clips, or spatial proxies from artists, programs, game engines, and simulators -- leaving the video model to preserve what is specified and fill in the remaining visual detail. We call video models used this way generative renderers, and argue that video generation is shifting from open-ended content invention toward faithful conditional rendering. We organize external inputs along a specification ladder: text prompts (tier 0), subject references (tier 1), combinations of images, clips, audio, and timed text (tier 2), and externally constructed structure (tier 3), supplied as a fixed clip before generation (3a) or streamed from an evolving state (3b). Synthesizing over 340 works and comparing 72 representative systems across tiers 1-3, we examine why this shift is happening now (physics, memory, iteration cost), why completing coarse proxies generatively remains attractive where rasterization requires finished 3D assets, and what separates 2026 systems from 2023 pipelines: persistent programmatic state, native clay references in commercial models, and real-time streaming. We then review interfaces, proxy interpretation, training, streaming, adherence evaluation, and the conditions under which this separation would fold back toward end-to-end generation.

▲ 130 • 💬 4 • ⭐ 122 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02428) • [💻 code](https://github.com/GenRender-Hub/Awesome-Generative-Renderers) • [🔗 project](https://genrender-hub.github.io/)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 79 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization](https://huggingface.co/papers/2612.02018)**

*Chenxing Jiang, Zihao Yang, Zhaohai Li et al. (22 authors)*

🏢 TongyiLab

A benchmark with three proxy levels evaluates how code agents and omni-reference video models interact in agentic 3D previsualization for controllable video generation.

▲ 40 • 💬 3 • ⭐ 53 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02018) • [💻 code](https://github.com/PrevisWorld/PrevisWorld) • [🔗 project](https://previsworld.github.io/)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 11.6k • 🔱 1.2k • 12m ago

---

**[wrong-nebula/forma](https://github.com/wrong-nebula/forma)**

A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 6.2k • 🔱 502 • 1h ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `ai-agent` `desktop-app` `local-ai` `local-llm`

⭐ 6.1k • 🔱 546 • 4m ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 5.3k • 🔱 811 • 3m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office is now part of MRNote → github.com/mrnote-ai/MRNote. The open-source editors closest to Microsoft Office (documents, spreadsheets, presentations, PDF, code) continue there with the MRNote AI workspace: notebooks, canvas, databases, calendar. Copilot edits real Word, Excel and PowerPoint files; MCP for Claude, ChatGPT, Codex.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.0k • 🔱 278 • 10h ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.2k • 🔱 395 • 19m ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.5k • 🔱 570 • 14h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 3.5k • 🔱 371 • 1d ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.4k • 🔱 365 • 4h ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.2k • 🔱 409 • 6h ago

---

---

*Generated by PeekDeck - A glance is all you need*
