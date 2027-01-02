---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2027-01-02T08:09:45.720815+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- repositories
- news
- videos
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Jan 02, 2027 08:09 UTC):** Top headline: "AI mob bosses and the first kill by a robot: 2027’s most troubling tech predictions" (The Guardian).

**Last Updated:** January 02, 2027 at 08:09 UTC  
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

**[AI mob bosses and the first kill by a robot: 2027’s most troubling tech predictions](https://www.theguardian.com/news/2027/jan/02/ai-mob-bosses-first-kill-by-robot-technology-predictions-2027)**

From credit card outages to life losing meaning, experts are forecasting a turbulent year – but it could also bring breakthroughs in medicine and ethical AI

The Guardian • 2h ago

---

**[AI in 2027: Experts predict job losses and robot advances](https://www.euronews.com/2027/01/01/from-job-losses-to-humanoid-robots-seven-things-experts-predict-for-ai-in-2027)**

Could artificial intelligence take over most office tasks, run its own businesses or outperform doctors at diagnosing diseases? Here's what technology leaders, scientists and economists expect in 2027.

Euronews.com • 18h ago

---

**[Opinion | Entering 2027 with AI at our disposal — and at our heels](https://www.bostonglobe.com/2027/01/02/opinion/letters-ai-predictions-2027/)**

Readers share their takes on Gary Marcus's forecast of what he expects to see in artificial intelligence this year.

The Boston Globe • 48m ago

---

**[A.I. Coaxes Us to Turn Off Our Brains. We May Not Be Able to Turn Them Back On.](https://www.nytimes.com/2027/01/01/magazine/ai-brain-learning-thinking-research.html)**

The New York Times • 22h ago

---

**[3 AI resolutions for 2027](https://www.fastcompany.com/91659130/3-ai-resolutions-for-2027)**

Most of us picked up a questionable AI habit in 2026. A workplace psychologist explains how to replace them.

Fast Company • 2h ago

---

**[Ronan Keating says live shows a 'trump card' in AI world](https://www.yahoo.com/entertainment/music/concerts/articles/ronan-keating-says-live-shows-070054088.html)**

The pop star speaks to the BBC as he starts a world tour to venues including Margate's Dreamland.

Yahoo • 1h ago

---

**[China calls for strict controls on AI to curb 'extreme risks' in new draft law](https://www.pbs.org/newshour/world/china-calls-for-strict-controls-on-ai-to-curb-extreme-risks-in-new-draft-law)**

PBS • 16h ago

---

**[China proposes law to curb runaway AI models, raising hope of US safety pact](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)**

Draft legislation would give Beijing powers to shut down AI systems, but stops short of mandatory independent safety testing

The Guardian • 9h ago

---

**[US restricts China's access to AI chips following Nvidia scandal](https://www.reuters.com/legal/government/us-chip-curbs-china-set-become-law-risking-renewed-trade-tensions-2027-01-01/)**

Reuters • 2h ago

---

**[Law Firms Feared an AI Bust. Instead They Got a Boom.](https://www.wsj.com/tech/ai/law-firms-feared-an-ai-bust-instead-they-got-a-boom-1e6cd1cb)**

WSJ • 12h ago

---

---

## HackerNews: "ai"

**[SpaceX used Anthropic AI to train Grok](https://news.ycombinator.com/item?id=51121955)**

⬆️ 571 • 💬 447 • 2d ago • [nytimes.com](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html)

---

**[Sri Lankan 'academy' trains hundreds to flood Britain with AI-generated hate](https://news.ycombinator.com/item?id=51130327)**

⬆️ 531 • 💬 549 • 1d ago • [tamilguardian.com](https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite)

---

**[Ask HN: What career will you switch to when AI replaces developers?](https://news.ycombinator.com/item?id=51146328)**

⬆️ 527 • 💬 1044 • 19h ago

---

**[Ask HN: What tools are you using to avoid AI lock in?](https://news.ycombinator.com/item?id=51147014)**

⬆️ 496 • 💬 445 • 17h ago

---

**[Silicon Valley's obsession with AI looks a lot like religion (2024)](https://news.ycombinator.com/item?id=51147543)**

⬆️ 452 • 💬 398 • 17h ago • [thereader.mitpress.mit.edu](https://thereader.mitpress.mit.edu/silicon-valleys-obsession-with-ai-looks-a-lot-like-religion/)

---

**[The frustrations of Show HN in the AI age](https://news.ycombinator.com/item?id=51147905)**

⬆️ 363 • 💬 220 • 16h ago • [timjansen.id](https://timjansen.id/p/feed/post/21)

---

**[Honest errors or fraud? AI audits of scientific papers raise host of questions](https://news.ycombinator.com/item?id=51139415)**

⬆️ 213 • 💬 178 • 1d ago • [science.org](https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions)

---

**[Detecting speech without AI in just 18 KiB of C](https://news.ycombinator.com/item?id=51152038)**

Modern streaming voice activity detectors (VADs) rely on opaque neural networks and external runtimes, making decisions hard to audit or explain. We present code-vad, a pure-code, fully inspectable 16 kHz streaming conversational VAD achieving state-of-the-art competitive accuracy at under 1% of Silero v5's ONNX weight size--and using that readability to explain how streaming VAD works. In 1,532 lines of standalone C99 with no neural network, runtime, or per-frame heap allocation, the stripped library is 17.9 KiB (18.3 kB)--0.79% of Silero v5's 2.22 MiB ONNX weights (0.05% deployed), 17.1x smaller than TEN VAD's core library (90.3x deployed), and 2.8x smaller than WebRTC VAD--running causally on 10 ms frames at 0.00125 pure-C RTF (801x real-time on one core). All learned state reduces to 857 closed-form Gaussian parameters (772 INT8 + 85 FP32 entries with 51 scales; 1.29 KiB, 0.06% of Silero v5's weights): a 13-class regularized QDA scorer in an 8D Fisher subspace with whitened pitch-motion, 8-harmonic phase-vocoder, and minimum-statistics noise cues in a two-state HMM. On the frozen dev split (vs. untuned baselines, with disclosed dev selection exposure; sealed holdout pending), code-vad reaches 0.0777 FA@5% miss--far below TEN VAD (0.2508) and WebRTC modes 1/2 (0.5624/0.4991 fixed-point FA)--competitive with Silero v5 on FA@5% (0.0887) and ROC-AUC (0.9764 vs. 0.9684), while cutting FA@1% over 2x (0.2407 vs. 0.5127), singing FA@5% 2.7x (0.0812 vs. 0.2210), and onset/offset lags (70/60 vs. 90/100 ms). With 2,244-clip external ablations, we explain streaming VAD via acoustic invariances, fast/slow timescale decoupling, and multi-modal geometry (13 spherical Gaussians recover 72.5% of the LDA-to-QDA gain), causally debug a clean-voice failure (15.3% to 100.0%), and pinpoint where neural models still lead (real-world AUC 0.850 vs. 0.902; babble 0.724 vs. 0.779).

⬆️ 213 • 💬 32 • 11h ago • [arXiv.org](https://arxiv.org/abs/2612.49265)

---

**[Nobody asked for this AI future](https://news.ycombinator.com/item?id=51123733)**

Few people outside the bubble want the world the AI labs are promising, even if everything goes right. Expect 2027 to bring a massive backlash.

⬆️ 201 • 💬 227 • 2d ago • [natesilver.net](https://www.natesilver.net/p/nobody-asked-for-this-ai-future)

---

**[California outlaws free AI tools that won't tag your pictures](https://news.ycombinator.com/item?id=51129875)**

Lawmakers were warned that a screenshot can wipe the tag off a fake, and that a real photo can end up wearing one. They liked the idea anyway.

⬆️ 195 • 💬 103 • 2d ago • [Reclaim The Net: Free Speech, Privacy, Digital Rights](https://reclaimthenet.org/california-outlaws-ai-tools-without-image-tagging)

---

---

## YouTube Videos: "ai"

**[#Decode | क्या AI से इंसानों का अंत होगा? | Sudhir Chaudhary | #Shorts](https://www.youtube.com/watch?v=EfoWhkTxzFo)**

Decode | क्या AI से इंसानों का अंत होगा? | Sudhir Chaudhary | #Shorts @waves_pb @sudhirchaudharyy ...

📺 DD News

👁️ 860K • 👍 15K • 💬 227 • ⏱️ 1:38 • 2d ago

---

**[&#39;Dr Evil territory&#39;: Meta AI chief under fire for using slur to describe humans](https://www.youtube.com/watch?v=wYvoYBKuQ9Y)**

Simon Marks reacts as Meta's AI chief comes under fire for using a slur to describe 'stupid' humans whom AI will supplant.

📺 LBC

👁️ 168K • 👍 3K • 💬 687 • ⏱️ 13:41 • 2d ago

---

**[2026 ZKast #247 - Securing Agentic AI at Scale: Zscaler&#39;s Dhawal Sharma on Zero Trust &amp; AI Security](https://www.youtube.com/watch?v=2J8xUolmqGk)**

From AWS re:Invent in Las Vegas, Zeus Kerravala of ZK Research sits down in the Zscaler suite with Dhawal Sharma to unpack ...

📺 Zeus Kerravala

👁️ 47K • 👍 1 • ⏱️ 20:28 • 2d ago

---

**[Did AI Just Completely Destroy Speedrunning?](https://www.youtube.com/watch?v=_9bNp2d8L4U)**

Click this link https://boot.dev/?promo=KARLJOBSTNY and use my code KARLJOBSTNY to get 35% off your first payment for ...

📺 Karl Jobst

👁️ 930K • 👍 19K • 💬 4K • ⏱️ 40:21 • 2d ago

---

**[Who&#39;s paying $11,250 for this? 💸🤨 #anime #ai #animation](https://www.youtube.com/watch?v=TniJTEn3JhY)**

I was curious why all of a sudden, AI Anime got really good... I think I now hate Kling 4.5, Capitalism, and AI even more now.

📺 turn

👁️ 767K • 👍 15K • 💬 2K • ⏱️ 0:52 • 2d ago

---

**[Seedance 2.6 vs 2.5 vs 2.0: Same Prompt, Three AI Models | Dreamina](https://www.youtube.com/watch?v=0d0dRlUfXuQ)**

Seedance 2.6 launches first on Dreamina, the official platform offering access to the full model. *Try Dreamina:* ...

📺 Alex Nord Ai

👁️ 54K • 💬 64 • ⏱️ 7:42 • 2d ago

---

**[Can ai read my lips?](https://www.youtube.com/watch?v=IxsHcqW95ms)**

📺 Dylan Ayres

👁️ 253K • 👍 5K • 💬 76 • ⏱️ 1:15 • 1d ago

---

**[AI that works with your Wi-Fi completely OFF? 🤯](https://www.youtube.com/watch?v=oU5-nwCP3qw)**

📺 Veyron

👁️ 172K • 💬 17 • ⏱️ 0:42 • 1d ago

---

**[Allah kee madad #shorts #islamic #viral #emotional #prayer #yt #ai #islam #funny #trending](https://www.youtube.com/watch?v=l3xXyFRszdI)**

This video is an AI and reality mix, created for entertainment and to share a positive Islamic message. The witches and snakes ...

📺 Viral islam0569

👁️ 28K • 👍 374 • ⏱️ 0:21 • 7h ago

---

**[Microsoft&#39;s AI chief made 15 predictions for 2027 🤖 #finance #ai #prediction](https://www.youtube.com/watch?v=ekwtuZpurjg)**

Microsoft's AI chief made 15 predictions for 2027. I covered the 5 most dangerous in the video, here are the other 10 1. Top AI ...

📺 Finance talks with Aman

👁️ 96K • 👍 2K • 💬 44 • ⏱️ 1:30 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)**

*Telegram Messenger*

`automatic-speech-recognition`

⬇️ 284,439 • ❤️ 4,328 • 20h ago

---

**[MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)**

*OpenBMB*

`any-to-any` `35.9B`

⬇️ 6,204 • ❤️ 1,119 • 1d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 657,885 • ❤️ 12,899 • 25d ago

---

**[MAGI-2](https://huggingface.co/sand-ai/MAGI-2)**

*Sand AI*

`text-to-video` `482.3B`

⬇️ 3,198 • ❤️ 772 • 17h ago

---

**[neutts-mini-1](https://huggingface.co/neuphonic/neutts-mini-1)**

*Neuphonic*

`text-to-speech` `37.0M`

⬇️ 24,637 • ❤️ 1,121 • 3d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 53,237,403 • ❤️ 5,570 • 4d ago

---

**[Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)**

*Fermion Research*

`text-generation`

⬇️ 22,745 • ❤️ 1,345 • 6h ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 120,281 • ❤️ 2,702 • 14d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,978,334 • ❤️ 18,503 • 1mo ago

---

**[River-1-Base](https://huggingface.co/riverai-org/River-1-Base)**

*River AI*

`text-generation` `2661.5B`

⬇️ 15 • ❤️ 443 • 1d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[MinerU2.5: A Decoupled Vision-Language Model for Efficient
  High-Resolution Document Parsing](https://huggingface.co/papers/2509.22186)**

*Junbo Niu, Zheng Liu, Zhuangcheng Gu et al. (61 authors)*

MinerU2.5, a 1.2B-parameter document parsing vision-language model, achieves state-of-the-art recognition accuracy with computational efficiency through a coarse-to-fine parsing strategy.

▲ 189 • 💬 3 • ⭐ 91,027 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.22186) • [💻 code](https://github.com/opendatalab/MinerU) • [🔗 project](https://opendatalab.github.io/MinerU/)

---

**[SkyCUA: Towards Real-Time Computer-Use Agents](https://huggingface.co/papers/2612.48821)**

*Yuhan Guo, Pengfei Wang, Qiankun Shi et al. (10 authors)*

🏢 Accio

Computer-use agents rely on vision-language models to map screenshots to actions. Generating a reasoning trace before every click delays execution. We introduce SkyCUA, a dual-speed framework that learns direct action prediction while preserving explicit reasoning on a shared frozen backbone. First, learned thinking slots and structured heads let a fast policy predict clicks in one forward pass. Second, we distill a slow teacher's pre-action hidden state into the fast action slot so the fast policy can act without generating a rationale. Third, fast-slow collaboration routes difficult steps to the frozen model to act and leave a short plan for subsequent fast steps. SkyCUA reduces response times on reactive tasks and in real-time games. Across desktop, web, and mobile web tasks, it consistently reduces inference time and outperforms native reasoning on most multi-step benchmarks.

▲ 100 • 💬 4 • ⭐ 846 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.48821) • [💻 code](https://github.com/Accio-org/SkyCUA) • [🔗 project](https://accio-org.github.io/SkyCUA)

---

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 15 • 💬 1 • ⭐ 11,899 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 34 • 💬 4 • ⭐ 4,838 • 26d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[MiniCPM-V 4.5: Cooking Efficient MLLMs via Architecture, Data, and
  Training Recipe](https://huggingface.co/papers/2509.18154)**

*Tianyu Yu, Zefan Wang, Chongyi Wang et al. (34 authors)*

MiniCPM-V 4.5, a 8B parameter multimodal large language model, achieves high performance and efficiency through a unified 3D-Resampler architecture, a unified learning paradigm, and a hybrid reinforcement learning strategy.

▲ 64 • 💬 4 • ⭐ 28,394 • 15mo ago

[🎓 arXiv](https://arxiv.org/abs/2509.18154) • [💻 code](https://github.com/OpenBMB/MiniCPM-V)

---

**[MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction](https://huggingface.co/papers/2604.27393)**

*Junbo Cui, Bokai Xu, Chongyi Wang et al. (36 authors)*

🏢 OpenBMB

MiniCPM-o 4.5 enables real-time full-duplex multimodal interaction through Omni-Flow, a unified streaming framework that aligns inputs and outputs temporally for simultaneous perception and response.

▲ 70 • 💬 4 • ⭐ 28,413 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.27393) • [💻 code](https://github.com/OpenBMB/MiniCPM-o) • [🔗 project](https://huggingface.co/openbmb/MiniCPM-o-4_5)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 85 • 💬 5 • ⭐ 34,565 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 130 • 💬 10 • ⭐ 15,622 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 179 • 💬 6 • ⭐ 128,208 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Marlin: Recurrent KV Memory for Looped Language Models](https://huggingface.co/papers/2612.39723)**

*Konstantinos Sarantinos, Gregory Sarantinos*

🏢 Simeron AI

A parameter-free recurrent key-value memory mechanism aligns hidden states to the input embedding manifold and stores them in virtual prefix slots, enabling pretrained looped Transformers to perform multi-hop reasoning without chain-of-thought.

▲ 2 • 💬 0 • ⭐ 469 • 10d ago

[🎓 arXiv](https://arxiv.org/abs/2612.39723) • [💻 code](https://github.com/simeronAI/marlin)

---

---

## GitHub Repositories: "ai"

**[the-shop/mitnc](https://github.com/the-shop/mitnc)**

MIT + No Capture License (MITNC-1.1): MIT-style permissive license excluding Controlled Groups that impose asymmetric AI research restrictions or VIP gating

⭐ 26.8k • 🔱 787 • 4d ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 10.2k • 🔱 1.1k • 5d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 8.7k • 🔱 1.4k • 1d ago

---

**[future-agi/omega](https://github.com/future-agi/omega)**

Next-generation open-source framework for long-running, self-improving autonomous AI agents and agent teams (Apache-2.0)

`TypeScript` `agent-framework` `ai-agents` `autonomous-agents` `mcp` `multi-agent`

⭐ 8.7k • 🔱 184 • 30m ago

---

**[yetone/alma](https://github.com/yetone/alma)**

AI agent harness and the GUI client for herdr on macOS, Windows, Linux, iPhone and Android

`Go`

⭐ 8.7k • 🔱 1.4k • 8m ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 7.6k • 🔱 970 • 4d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

A 3D modeling, lighting and rendering engine for AI agents. One small file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 5.8k • 🔱 558 • 5h ago

---

**[DeadInternetStudios/wet-pixels](https://github.com/DeadInternetStudios/wet-pixels)**

Pixel art, solved. With dynamic lighting. An AI agent skill and Python toolkit for any game engine, with real-time 3D lighting and weather in Godot.

`Python` `2d-graphics` `agent-skills` `ai-agents` `aseprite` `claude-code`

⭐ 5.6k • 🔱 284 • 11h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.5k • 🔱 427 • 22d ago

---

**[PycKamil/skyfall](https://github.com/PycKamil/skyfall)**

A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands your screen and proposes actions without sending data to the cloud.

`Swift` `ai` `apple-silicon` `computer-use` `desktop-automation` `litert-lm`

⭐ 3.5k • 🔱 283 • 21h ago

---

---

*Generated by PeekDeck - A glance is all you need*
