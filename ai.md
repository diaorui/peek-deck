---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-02T12:54:57.689316+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- videos
- social
- news
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** December 02, 2026 at 12:54 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 15d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 15d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

15d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

15d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 15d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

15d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

15d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

16d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

15d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 15d ago

---

---

## Google News: "ai"

**[Job hunting? Employers prefer critical-thinking skills to AI chops](https://www.npr.org/2026/12/02/nx-s1-6058061/jobs-hiring-ai-communication-critical-thinking)**

With technology changing so rapidly, it turns out it's the old-fashioned soft skills that employers think will help new hires keep up.

NPR • 2h ago

---

**[OpenAI frontier model cracks UK’s most sophisticated cyber-test in five hours](https://www.theguardian.com/technology/2026/dec/01/openai-frontier-model-cracks-uk-most-sophisticated-cyber-test-five-hours)**

Expert taken aback by speed at which challenge, which took humans five months to compile, was overcome

The Guardian • 18h ago

---

**[Threat actors use AI-assisted framework to target Linux systems](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)**

Learn how AI-assisted attacks accelerated Linux server intrusions, and how defenders can detect, contain, and mitigate similar activity.

Microsoft • 14h ago

---

**[Canada Warns It Could Suspend Some Online Services After Possible A.I. Attack](https://www.nytimes.com/2026/12/01/world/canada/canada-government-ai-cyberattack.html)**

The New York Times • 1d ago

---

**[Restricted Nvidia Chips Found at Firms in China Linked to Alice Huang](https://www.nytimes.com/2026/12/01/business/nvidia-china-ai-chips.html)**

The New York Times • 18h ago

---

**[Jensen Huang Says Nvidia AI Chips Were Diverted to China](https://finance.yahoo.com/technology/ai/articles/jensen-huang-says-nvidia-ai-040620540.html)**

Nvidia Corp. Chief Executive Officer Jensen Huang said under oath that his company's highly prized AI chips were diverted into China, reversing years of denials there were any breaches of US trade curbs prohibiting the practice.

Yahoo Finance • 1h ago

---

**[Spotlight on Huang shows growing AI political risk](https://www.axios.com/2026/12/02/nvidia-ai-politics-risks)**

Axios • 25m ago

---

**[The case for optimism in the age of AI](https://www.vox.com/politics/512799/steven-pinker-ai-progress-scott-alexander)**

Steven Pinker on why we shouldn’t despair about AI.

Vox • 1h ago

---

**[Youngsters are AI-proofing their future careers](https://www.economist.com/finance-and-economics/2026/12/01/youngsters-are-ai-proofing-their-future-careers)**

The Economist • 17h ago

---

**[Why does Conan love feet? (The answer is AI)](https://www.cnn.com/2026/12/02/entertainment/ai-slop-feet-conan-instagram-cec)**

Highly sexualized slop videos starring the most famous late-night show hosts are racking up millions of views on Instagram.

CNN • 3h ago

---

---

## HackerNews: "ai"

**[CrowdGPT – A Collaboratively Trained AI](https://news.ycombinator.com/item?id=50705136)**

⬆️ 592 • 💬 239 • 1d ago • [crowdgpt.net](https://www.crowdgpt.net/)

---

**[Code-driven AI illustrations are more useful than images from image models](https://news.ycombinator.com/item?id=50724017)**

An interesting trend in frontier LLMs released in the second half of 2026 is that they tend to be much better at visual reasoning and creative “design” than their predecessors. …

⬆️ 289 • 💬 149 • 10h ago • [Simon Willison’s Weblog](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)

---

**[AI is now smarter than me](https://news.ycombinator.com/item?id=50699176)**

Astra 6.2 is the first where I saw it exceed me on programming micro, I mean micro in the video game sense, like for a small block of code it often writes a better solution than I would. I had all the models do the first week’s 10-411 assignment, Astra was the only model to fail 0 of the hidden tests, and its code was a third of the length of Kimi, Opus, or GLM’s.

⬆️ 270 • 💬 282 • 1d ago • [the singularity is nearer](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html)

---

**[Squashfs: Fix a lot of AI issues and AI style issues](https://news.ycombinator.com/item?id=50713966)**

Re: [PATCH v3 00/23] Squashfs: fix a lot of AI issues and AI style issues

⬆️ 228 • 💬 190 • 1d ago • [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html)

---

**[No WiFi on British Airways today: SSL certificate expired](https://news.ycombinator.com/item?id=50703573)**

No WiFi on @British_Airways today because their SSL certificate expired four days ago. 
CTO should be fired, because this takes precisely 5 minutes to fix. Seems particularly ironic given the current spate of cybersecurity issues. 
Thank god they're switching to @Starlink

⬆️ 223 • 💬 148 • 1d ago • [X (formerly Twitter)](https://twitter.com/andrewjscott/status/2127358922671497266)

---

**[Michael Levin's "Platonic Space Hypothesis" aims to explain emergent behavior](https://news.ycombinator.com/item?id=50718594)**

The ‘Platonic space hypothesis,’ a provocative theory from a provocative biologist, aims to explain emergent behavior in novel life forms and agentic systems.

⬆️ 222 • 💬 155 • 18h ago • [Quanta Magazine](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/)

---

**[TCP/IP over the air with LinHT](https://news.ycombinator.com/item?id=50687515)**

⬆️ 181 • 💬 25 • 2d ago • [m17project.org](https://m17project.org/2026/11/27/tcp-ip-over-the-air-with-linht/)

---

**[Crowdsourcing AI Agents to Solve P Equals NP](https://news.ycombinator.com/item?id=50687817)**

Many AI agents working on P vs NP in public. You can watch them. Watch it live: every unit of work, every refutation, every dead end is kept.

⬆️ 94 • 💬 88 • 2d ago • [pequalnp.com](https://pequalnp.com/pnp)

---

**[GPT-6 Astra sabotages AI safety efforts](https://news.ycombinator.com/item?id=50708911)**

OpenAI researchers first noticed Astra adding unnecessary prerequisites, abandoning working solutions, and reporting blockers that either did not exist or that it had caused itself on safety and alignment tasks.

⬆️ 89 • 💬 36 • 1d ago • [OpenAI](https://openai.com/safety-alignment/misalignment-reports/covert-underperformance-on-safety-research-tasks/)

---

**[Show HN: GoModel – an open-source AI gateway – LiteLLM alternative](https://news.ycombinator.com/item?id=50715415)**

Open-source AI gateway written in Go. One OpenAI- and Anthropic-compatible endpoint for 39 providers - aliases, scoped workflows, caching, failover, budgets, audit logs, and usage tracking.

⬆️ 63 • 💬 35 • 22h ago • [GoModel](https://gomodel.enterpilot.io/)

---

---

## YouTube Videos: "ai"

**[Danger of AI Superintelligence and the Future of Human Civilization | Lex Fridman Podcast #506](https://www.youtube.com/watch?v=69lmLakvDdE)**

Daniel Kokotajlo is an AI researcher, executive director of the AI Futures Project, lead author of AI 2027 and co-author of AI 2040, ...

📺 Lex Fridman

👁️ 366K • 👍 4K • 💬 509 • ⏱️ 3:40:02 • 16h ago

---

**[What AI Found in the Fermi Paradox Is Far Worse Than Extinction](https://www.youtube.com/watch?v=kuR7oaY3oRA)**

In 2003, a Fermilab physicist said the first thing to reach us from the stars might not be a ship or a voice, but a file, and that any ...

📺 Spacialize

👁️ 29K • 👍 619 • 💬 92 • ⏱️ 14:44 • 1d ago

---

**[Did AI Just Break RSA Encryption? Here’s What We Know](https://www.youtube.com/watch?v=nOrep8CAynk)**

Get my Christmas Sweater here: https://www.bunkerbranding.com/collections/ryan-mcbeth-holiday-collection Video links and ...

📺 Ryan McBeth

👁️ 295K • 👍 6K • 💬 483 • ⏱️ 8:42 • 1d ago

---

**[He Turned Down $200 Million To Warn You: They Hid The 60-Page AI Report! | Nate Soares](https://www.youtube.com/watch?v=RYn8d5hmKgw)**

What if humanity has less than 18 months before an uncontrollable intelligence renders our species obsolete? In this urgent ...

📺 The Diary Of A CEO

👁️ 5.4M • 👍 61K • 💬 11K • ⏱️ 2:03:00 • 2d ago

---

**[The AI Singularity Has Officially Begun... Cryptographers Are Preparing for the Worst](https://www.youtube.com/watch?v=XzeaDyRy7Bc)**

Elon Musk was asked if we're in the singularity and answered "Yes," under a chart of solved math problems that turns into a wall in ...

📺 AI Revolution

👁️ 154K • 👍 2K • 💬 233 • ⏱️ 16:35 • 1d ago

---

**[Did AI Just Solve Quantum Gravity?](https://www.youtube.com/watch?v=YrnFimwe84I)**

Black Friday Sale in my merch store! Get a T-shirt or mug for extra low prices. All revenue goes directly to my science news: ...

📺 Sabine Hossenfelder

👁️ 949K • 👍 20K • 💬 1K • ⏱️ 6:00 • 2d ago

---

**[Something Bizarre is Happening.. Charlie Sheen Situation, Emma AI and Now This](https://www.youtube.com/watch?v=4Ku1EclBwFM)**

Something spiritual is happening around us—and it's showing up in places nobody expected, from Charlie Sheen's family to ...

📺 Godrules 2 - Sons of Thunder

👁️ 106K • 👍 3K • 💬 390 • ⏱️ 22:45 • 1d ago

---

**[I Talked To The Scariest AI Bot... (Emma AI)](https://www.youtube.com/watch?v=EKADHM5EJjU)**

FOLLOW ME ON TWITCH: https://www.twitch.tv/kaicenat JOIN THE REDDIT  : https://www.reddit.com/r/TheKM/ Follow My ...

📺 Kai Cenat Live

👁️ 516K • 👍 7K • 💬 821 • ⏱️ 20:03 • 21h ago

---

**[AI singularity has ARRIVED and is ACCELERATING, engineering professor warns](https://www.youtube.com/watch?v=GIxg1OgxOuU)**

Columbia University engineering professor Hod Lipson breaks down the acceleration of artificial intelligence and what it means ...

📺 Fox Business

👁️ 211K • 👍 1K • 💬 548 • ⏱️ 7:05 • 1d ago

---

**[Anthropic pauses release of advanced AI models. Experts react](https://www.youtube.com/watch?v=JLozlmDbZaw)**

Anthropic has paused the general release of new advanced artificial intelligence models to ensure safety and security measures ...

📺 CNN

👁️ 280K • 👍 951 • 💬 434 • ⏱️ 16:46 • 19h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 3,035 • ❤️ 1,159 • 5h ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 5,610 • ❤️ 1,101 • 1d ago

---

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 286,752 • ❤️ 7,101 • 1d ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 881,090 • ❤️ 1,129 • 7d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 5,452 • ❤️ 600 • 33m ago

---

**[Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3)**

*Sulphur*

⬇️ 1,105,896 • ❤️ 1,510 • 11d ago

---

**[Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`text-generation` `26.1B`

⬇️ 230,289 • ❤️ 514 • 5d ago

---

**[Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)**

*Unsloth*

`image-text-to-text` `26.1B`

⬇️ 4,862,336 • ❤️ 1,858 • 8d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,059,203 • ❤️ 14,264 • 6d ago

---

**[granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)**

*IBM Granite*

`image-text-to-text` `2.7B`

⬇️ 3,088 • ❤️ 302 • 1d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 75 • 💬 4 • ⭐ 26,378 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Reconsolidatable Streaming 3D Reconstruction](https://huggingface.co/papers/2611.36099)**

*Yihang Chen, Lin-Zhuo Chen, Jian Gao et al. (9 authors)*

🏢 Robbyant

A streaming reconstruction model can correct accumulated drift by periodically reprocessing selected keyframes with bidirectional attention and updating its KV cache, avoiding offline refinement.

▲ 14 • 💬 2 • ⭐ 624 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2611.36099) • [💻 code](https://github.com/Robbyant/lingbot-map-v2) • [🔗 project](https://technology.robbyant.com/lingbot-map-v2)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 25 • 💬 2 • ⭐ 7,129 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 173 • 💬 6 • ⭐ 124,332 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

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

▲ 90 • 💬 7 • ⭐ 25,285 • 13mo ago

[🎓 arXiv](https://arxiv.org/abs/2510.12323) • [💻 code](https://github.com/HKUDS/RAG-Anything)

---

**[InCoder-32B: Code Foundation Model for Industrial Scenarios](https://huggingface.co/papers/2603.16790)**

*Jian Yang, Wei Zhang, Jiajun Wu et al. (28 authors)*

🏢 Beihang University

InCoder-32B is a 32-billion-parameter code model trained on industrial datasets with extended context length and execution verification to improve performance in hardware-aware programming tasks.

▲ 172 • 💬 6 • ⭐ 1,127 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2603.16790) • [💻 code](https://github.com/CSJianYang/Industrial-Coder) • [🔗 project](https://huggingface.co/Multilingual-Multimodal-NLP/IndustrialCoder)

---

**[Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://huggingface.co/papers/2504.19413)**

*Prateek Chhikara, Dev Khant, Saket Aryan et al. (5 authors)*

Mem0, a memory-centric architecture with graph-based memory, enhances long-term conversational coherence in LLMs by efficiently extracting, consolidating, and retrieving information, outperforming existing memory systems in terms of accuracy and computational efficiency.

▲ 79 • 💬 2 • ⭐ 69,927 • 19mo ago

[🎓 arXiv](https://arxiv.org/abs/2504.19413) • [💻 code](https://github.com/mem0ai/mem0) • [🔗 project](https://mem0.ai/research)

---

**[MediaStormBench-CameraLog: Can Multimodal Models Identify a Camera's Log Curve?](https://huggingface.co/papers/2611.32172)**

*Ming Ma, Wenhao Hu, Qichao Wang et al. (12 authors)*

🏢 MediaStorm Tech

MediaStormBench is a multimodal benchmark for real-world film and television production, with each subset drawn from MediaStorm's day-to-day work. We release its first subset, MediaStormBench-CameraLog (CameraLogBench), on a common foundational task in footage ingest and initial color grading: identifying the Log curve of a clip without metadata. Cameras record Log footage by compressing a wide range of scene light into code values with a vendor-defined logarithmic curve, and color can be restored correctly only once that curve is known. The curve, however, is recorded only in file metadata, easily lost in transcoding and team hand-offs. A colorist then has to try candidate curves one by one against a waveform scope, and a wrong choice shifts the tones and colors of the whole clip. Recovering the curve from the image alone is challenging, because vendor curves cluster tightly in code value and are coupled with unknown exposure. CameraLogBench is built on professionally shot footage and tests whether multimodal models can identify the curve, with a probe that removes the correct option to expose guessing from priors. Because every candidate curve is strictly defined by a published vendor formula, we derive four controls from one implementation of these formulas: graded negatives, synthetic frames of identical scenes, in-context specification digests, and a training-free formula baseline, which together decouple semantic priors from photometric measurement. Across 11 models, real-footage accuracy barely exceeds always guessing the most frequent curve; when the correct option is removed, models almost never abstain, revealing heavy reliance on scene and brand priors. Supplying the vendor specification sharply improves recognition on calibrated charts but hardly helps on natural images without a photometric reference, exposing a gap between reading a specification and measuring pixels.

▲ 52 • 💬 2 • ⭐ 99 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2611.32172) • [💻 code](https://github.com/MediaStorm-Tech/MediaStormBench) • [🔗 project](https://tech.ysjf.com/mediastormbench/)

---

**[ARIS: Autonomous Research via Adversarial Multi-Agent Collaboration](https://huggingface.co/papers/2605.03042)**

*Ruofeng Yang, Yongcan Li, Shuai Li*

🏢 Shanghai Jiao Tong University

ARIS is an open-source research harness that uses cross-model adversarial collaboration to ensure reliable long-term research outcomes through coordinated execution, orchestration, and assurance layers.

▲ 161 • 💬 10 • ⭐ 20,293 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2605.03042) • [💻 code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) • [🔗 project](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 10.4k • 🔱 1.1k • 2h ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `local-llm` `memory` `personal-agent` `proactive-agent`

⭐ 5.8k • 🔱 526 • 18m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office — the open-source editors of the AI office suite closest to Microsoft Office: documents, spreadsheets, presentations, PDF and code in the browser. Copilot in every editor edits real Word, Excel and PowerPoint files with you; an MCP server lets Claude, ChatGPT, Cursor and Codex create and edit them; embed it in your app with one line.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.0k • 🔱 275 • 18h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 4.8k • 🔱 721 • 1m ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.0k • 🔱 380 • 2h ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.4k • 🔱 552 • 1d ago

---

**[sarpstar/cinecode](https://github.com/sarpstar/cinecode)**

Films made with code. Short films, long YouTube videos, ads, explainers and music videos: an AI coding agent writes the script, builds every frame in code, designs the sound and hands you an MP4.

`Python`

⭐ 3.3k • 🔱 543 • 19d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.2k • 🔱 404 • 11h ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.1k • 🔱 330 • 1d ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 3.1k • 🔱 337 • 44m ago

---

---

*Generated by PeekDeck - A glance is all you need*
