---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-20T03:54:29.639267+00:00'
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

**Summary (as of Dec 20, 2026 03:54 UTC):** Top headline: "F.A.A. Officials Privately Push for A.I. to Take Over Some Air Traffic Duties" (The New York Times).

**Last Updated:** December 20, 2026 at 03:54 UTC  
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

**[F.A.A. Officials Privately Push for A.I. to Take Over Some Air Traffic Duties](https://www.nytimes.com/2026/12/18/business/air-traffic-controllers-artificial-intelligence.html)**

The New York Times • 1d ago

---

**[FAA whistleblower says AI rollout is leaving air traffic controllers ‘confused and frustrated’](https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/)**

An air traffic controller with the Federal Aviation Administration said the “hasty integration” of an AI tool called the SMART system has left his colleagues “confused and frustrated.”

TechCrunch • 7h ago

---

**['To Put It Bluntly...': FAA Whistleblower Warns Of 'Substantial' Danger From AI Air Traffic System](https://www.huffpost.com/entry/air-traffic-ai-tool-danger_n_6b26b79fe4b0b676eb4ee944)**

An air traffic management specialist warned Congress of serious risks tied to the FAA’s new AI tool — but the agency’s chief reportedly wants even more AI.

HuffPost • 9h ago

---

**[‘Everyone is a target now’: AI-enabled hacks leave cybersecurity firms ‘maxed out’](https://www.theguardian.com/technology/2026/dec/19/ai-enabled-hacks-cybersecurity-firms-maxed-out)**

Organisations face a ‘very rough year’ due to emergence of AI systems that can direct attacks, industry experts say

The Guardian • 10h ago

---

**[His stunning exam results sparked suspicions of AI cheating - then he was found dead](https://www.bbc.com/news/articles/cwgklldrp8lko)**

Study coach Lee Jin-woo's death casts a spotlight on the huge role exams play in determining young Koreans' futures.

BBC • 4h ago

---

**[Second Google engineer resigns publicly amid AI concerns](https://apnews.com/article/google-engineer-resigns-neel-nanda-jeff-klingner-fd1a6e106b8c44c65e6a79ed0a0fbab1)**

AP News • 8h ago

---

**[Leading Google AI researcher resigns, warning of ‘AI Chernobyl’ and calling for slowdown](https://www.theguardian.com/technology/2026/dec/18/google-ai-researcher-resigns-slowdown)**

Exclusive: Neel Nanda believes industry is advancing too fast and risks losing ability to monitor how AI models operate

The Guardian • 1d ago

---

**["AI Chernobyl": Inside the safety brain drain hitting OpenAI, Anthropic and Google](https://www.axios.com/2026/12/19/ai-chernobyl-inside-the-ai-safety-brain-drain)**

Axios • 12h ago

---

**[Young people fear AI is taking their jobs. Mounting evidence suggests they're right](https://www.reuters.com/business/world-at-work/young-people-fear-ai-is-taking-their-jobs-mounting-evidence-suggests-theyre-2026-12-19/)**

Reuters • 18h ago

---

**[Even central bankers are urging people to hold cash as the financial sector faces more cyberattacks](https://fortune.com/2026/12/19/central-banks-cash-financial-sector-ai-cyberattacks-payments-disruption/)**

“The reality is there are probably going to be some more incidents. There are going to be outages, and so people should make sure they’re prepared for that.”

Fortune • 5h ago

---

---

## HackerNews: "ai"

**[Expanding our safeguards on AI research](https://news.ycombinator.com/item?id=50960304)**

Our Responsible Scaling Officer, Sam McCandlish, explains why Anthropic will block pretraining research on our next Opus model and slow how quickly Claude improves at LLM research and development.

⬆️ 764 • 💬 782 • 1d ago • [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research)

---

**[Lies, damned lies, and AI benchmarks](https://news.ycombinator.com/item?id=50948647)**

Don’t use somebody else’s score to choose a model.

⬆️ 544 • 💬 191 • 1d ago • [Hamel’s Blog](https://hamel.dev/blog/posts/benchmarks/)

---

**[Cancel Claude and Keep AI Research Open](https://news.ycombinator.com/item?id=50970379)**

See why we oppose Anthropic’s limits on AI research. Follow the sources, cancel your Claude subscription, and add a self-reported cancellation to the ledger.

⬆️ 237 • 💬 57 • 6h ago • [Dump Claude](https://dumpclaude.com/)

---

**[Ask HN: What is the point of LICENCE in the AI age?](https://news.ycombinator.com/item?id=50954030)**

⬆️ 193 • 💬 268 • 1d ago

---

**[If AI takes all the jobs, what will people do all day?](https://news.ycombinator.com/item?id=50935626)**

⬆️ 181 • 💬 515 • 2d ago • [economist.com](https://www.economist.com/interactive/christmas-specials/2026/12/17/if-ai-takes-all-the-jobs-what-will-people-do-all-day)

---

**[I resigned from Google today. I ran the AI interpretability team for 3 years](https://news.ycombinator.com/item?id=50956920)**

⬆️ 157 • 💬 249 • 1d ago • [twitter.com](https://twitter.com/NeelNanda5/status/2134011578966216936)

---

**[AI companies said the quiet part out loud](https://news.ycombinator.com/item?id=50943084)**

Why AI leaders keep promising an AI supergod, and what their talk of merging into one company reveals about their business model.

⬆️ 142 • 💬 221 • 2d ago • [coryalthoff.com](https://coryalthoff.com/essays/ai-companies-finally-said-the-quiet-part-out-loud)

---

**[Major US retailers pull AI chatbot toys after troubling consumer tests](https://news.ycombinator.com/item?id=50955160)**

⬆️ 121 • 💬 64 • 1d ago • [apnews.com](https://apnews.com/article/toys-artificial-intelligence-chatbots-amazon-walmart-136f07eec327f3bedce3e30873ad2bfc)

---

**[When the U.S. Military Implemented AI, Civilian Deaths Rose](https://news.ycombinator.com/item?id=50949205)**

There is no evidence, as advocates claim, that the introduction of Project Maven’s AI targeting reduced harm or made targeting more accurate.

⬆️ 74 • 💬 43 • 1d ago • [The Intercept](https://theintercept.com/2026/11/18/ai-strikes-project-maven-civilian-deaths/)

---

**[Manifold Open-Sources Chicane to Help Defend Against AI-Powered Attacks](https://news.ycombinator.com/item?id=50967788)**

Chicane uses decoys to slow down AI-powered attacks on websites and APIs. See what agents try to read or change with Manifold’s free, open-source tool.

⬆️ 74 • 💬 8 • 10h ago • [Manifold](https://www.manifold.security/blog/chicane-open-source-web-decoy)

---

---

## YouTube Videos: "ai"

**[BREAKING: TOP GOOGLE SCIENTIST QUITS, WARNS OF AN “AI CHERNOBYL” – w/ Jeremie Harris](https://www.youtube.com/watch?v=v_XvVWNG1Eo)**

Join this channel to get access to perks: https://www.youtube.com/channel/UCTWBp-39z6tvz4-LQB-Z_QA/join ...

📺 Mario Nawfal

👁️ 95K • 👍 2K • 💬 491 • ⏱️ 48:32 • 1d ago

---

**[Anthropic&#39;s New Model 7 Just Broke Science... Scientists Are STUNNED](https://www.youtube.com/watch?v=JpRNaxGyAbY)**

Anthropic's secret new AI, Model 7, spent four weeks reading raw DNA, and possible discoveries are now piling up faster than ...

📺 AI Revolution

👁️ 286K • 👍 3K • 💬 291 • ⏱️ 15:36 • 1d ago

---

**[Surreal AI Art Scenes &amp; Electronic Music | &quot;My Versions&quot; | Chris &amp; Crystal AI Art, 4K](https://www.youtube.com/watch?v=RRnQ725e0T8)**

What if every version of ourselves existed somewhere, waiting to be discovered? In “My Versions,” we take you on a surreal ...

📺 Chris & Crystal AI Art

👁️ 8K • 👍 299 • 💬 59 • ⏱️ 5:05 • 14h ago

---

**[‘AI CHERNOBYL’: Ex-Google engineer issues WARNING](https://www.youtube.com/watch?v=gLWdo3amWio)**

Fox News' Madeleine Rivera provides details as former Google engineer Neel Nanda warns that rapid artificial intelligence ...

📺 Fox News

👁️ 106K • 👍 2K • 💬 803 • ⏱️ 3:49 • 9h ago

---

**[Obviously Lying To The Most Realistic AI](https://www.youtube.com/watch?v=cNFuxiFKhQ4)**

God Of Larp V2 Subscribe! ROAD TO 100K. YA'LL ARE GOATED. The growth is genuinely unbelievable! Ya'll are going ...

📺 Cam Whitt

👁️ 1.2M • 👍 8K • 💬 357 • ⏱️ 7:06 • 2d ago

---

**[AI tool &#39;ARTEX&quot; linked to mass cyber attacks | 9 News Australia](https://www.youtube.com/watch?v=xr8VWG4SlT0)**

Chinese AI tool 'ARTEX' is being linked to the massive surge in cyber attacks on Australian businesses and institutions, but what ...

📺 9 News Australia

👁️ 31K • 👍 371 • 💬 65 • ⏱️ 4:57 • 5h ago

---

**[Why Top AI Engineers Dropped Everything to Watch xQc Vibe Code](https://www.youtube.com/watch?v=M7znDYBC70o)**

NEW YEAR SALE: 40% OFF all courses (System Design, AI Engineering, Backend & more) — ends Jan 4!

📺 The Coding Gopher

👁️ 662K • 👍 9K • 💬 689 • ⏱️ 9:28 • 2d ago

---

**[AI reconstructs shredded Epstein files](https://www.youtube.com/watch?v=XQXvlohnpPk)**

A young Stanford University student shares how he used the latest ChatGPT model, Astra 6.3, to piece together shredded ...

📺 CBS Mornings

👁️ 1.3M • 👍 10K • 💬 2K • ⏱️ 5:03 • 1d ago

---

**[Shocking New AI Video Developments Show Our DARK Future](https://www.youtube.com/watch?v=l7ItUwE9lXA)**

Megyn Kelly is joined by Doug Brunt, author of "The Lost Empire of Emanuel Nobel" and host of "Dedicated," to discuss the ...

📺 Megyn Kelly

👁️ 106K • 👍 1K • 💬 259 • ⏱️ 8:14 • 1d ago

---

**[Ai has gone too far this time…](https://www.youtube.com/watch?v=8aDW-BJerdg)**

📺 Linus Tech Tips

👁️ 931K • 👍 10K • 💬 119 • ⏱️ 0:13 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 110,420 • ❤️ 4,107 • 5d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 15,516 • ❤️ 1,793 • 1d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 423,983 • ❤️ 10,768 • 11d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 4,645 • ❤️ 835 • 1d ago

---

**[NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 4,434 • ❤️ 664 • 1d ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 10,868 • ❤️ 1,228 • 7d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 37,639,329 • ❤️ 4,410 • 10d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 15,230,957 • ❤️ 4,384 • 2d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 0 • ❤️ 549 • 2d ago

---

**[loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb)**

*Loyal.ai*

`text-generation` `26.9B`

⬇️ 219,511 • ❤️ 575 • 1d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 276 • 💬 2 • ⭐ 1,067 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 114 • 💬 9 • ⭐ 13,625 • 19d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 30,487 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 7 • 💬 1 • ⭐ 2,820 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 50,315 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 97 • 💬 6 • ⭐ 3,516 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 17 • 💬 2 • ⭐ 244 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 1 • 💬 0 • ⭐ 1,814 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://huggingface.co/papers/2607.26056)**

*Junhan Sun, Hao Zhao, Guofeng Zhang*

🏢 Zhejiang University

INTACT is an end-to-end JEPA that learns intent-to-action mappings from unlabeled trajectories, enabling fast, search-free policies via distributional action laws with strong transfer and reduced sampling.

▲ 17 • 💬 3 • ⭐ 1,391 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.26056) • [💻 code](https://github.com/zju3dv/INTACT-JEPA) • [🔗 project](https://zju3dv.github.io/INTACT-JEPA/)

---

**[Unlimited SVG Works: Trace On - Projection of Visual Worlds into SVG-Anything](https://huggingface.co/papers/2612.24780)**

*Fanfan Liu, Youyang Yin, Mingxin Huang et al. (11 authors)*

🏢 BAIDU

Unlimited SVG is a 3B Mixture-of-Experts model with 0.5B active parameters that converts complex visual scenes into structured SVG representations through fine-grained visual perception, explicit visual logic, and a quality-guided recursive improvement framework.

▲ 8 • 💬 2 • ⭐ 5,778 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.24780) • [💻 code](https://github.com/baidu/Unlimited-SVG) • [🔗 project](https://unlimited-svg.github.io)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 33.3k • 🔱 2.5k • 5d ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 9.0k • 🔱 1.4k • 8h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.2k • 🔱 880 • 1d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.3k • 🔱 1.1k • 7m ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 4.3k • 🔱 4.8k • 9d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 4.0k • 🔱 603 • 1d ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.8k • 🔱 268 • 7d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 3.6k • 🔱 428 • 4d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.5k • 🔱 447 • 8h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.2k • 🔱 391 • 9d ago

---

---

*Generated by PeekDeck - A glance is all you need*
