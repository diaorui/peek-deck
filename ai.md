---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-01T14:41:25.540268+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- videos
- repositories
- news
- social
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** December 01, 2026 at 14:41 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 14d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 14d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

14d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

14d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 15d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

14d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

14d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

15d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

14d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 14d ago

---

---

## Google News: "ai"

**[Canada Warns It Could Suspend Some Online Services After Possible A.I. Attack](https://www.nytimes.com/2026/12/01/world/canada/canada-government-ai-cyberattack.html)**

The New York Times • 2h ago

---

**[Canadian government detects suspected AI-assisted cyberattack](https://www.npr.org/2026/12/01/g-s1-156298/canada-suspected-ai-assisted-cyberattack)**

The Canadian government said it had detected unauthorized activity in its networks apparently involving artificial intelligence tools, warning that some public websites and services may go offline.

NPR • 8h ago

---

**[EXCLUSIVE: Overwhelmed cyber firms turn away hack victims as AI-powered attacks surge](https://www.reuters.com/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/)**

Reuters • 18h ago

---

**[Hakeem Jeffries says Democrats' AI recommendations coming ‘soon’](https://www.politico.com/live-updates/2026/11/30/congress/dems-ai-report-coming-soon-01185780)**

Politico • 13h ago

---

**[YouTube Used AI to Make Your Year-End Recap Extremely Personal](https://www.wired.com/story/youtube-year-end-recaps-generative-ai/)**

YouTube developers relied heavily on AI to craft narratives out of massive datasets, like uncovering patterns in your viewing history. They also tried to not make it feel creepy.

WIRED • 41m ago

---

**[Amazon’s AI Book Crackdown Hits Stripe-Powered Startups](https://www.theinformation.com/articles/amazons-ai-book-crackdown-hits-stripe-powered-startups)**

Amazon is clamping down on the AI slop that has increasingly dominated the self-published books it sells—including by cutting off a key form of payments to the entrepreneurs producing the material. Amazon recently restricted a wide range of payment processors that were handling royalty payments ...

The Information • 41m ago

---

**[We're rolling out a new model training control for Search Services History.](https://blog.google/products-and-platforms/products/search/search-services-history-controls/)**

Manage your Google data with a new setting that lets you opt out of AI training while keeping your Search, Maps, and Shopping history. Update yours.

blog.google • 23h ago

---

**[Google to Let Users Stop AI Training on Their Data Without Losing Search History](https://thehackernews.com/2026/12/google-to-let-users-stop-ai-training-on.html)**

Google will let users opt out of AI training on future Search, Maps, and Shopping activity while keeping their search history enabled.

The Hacker News • 9h ago

---

**[Google expands AI search click data to publishers globally](https://digiday.com/media/google-expands-ai-search-click-data-to-publishers-globally/)**

Google is releasing Search Console data globally showing how often users click through to publishers’ sites from AI Overviews and AI Mode.

Digiday • 1h ago

---

**[Anthropic’s AI Finds Crack in Quantum-Proof Encryption Standards](https://www.wsj.com/tech/cybersecurity/anthropics-ai-finds-crack-in-quantum-proof-encryption-standards-2089f97e)**

WSJ • 14h ago

---

---

## HackerNews: "ai"

**[CrowdGPT – A Collaboratively Trained AI](https://news.ycombinator.com/item?id=50705136)**

⬆️ 533 • 💬 203 • 18h ago • [crowdgpt.net](https://www.crowdgpt.net/)

---

**[AI is now smarter than me](https://news.ycombinator.com/item?id=50699176)**

Astra 6.2 is the first where I saw it exceed me on programming micro, I mean micro in the video game sense, like for a small block of code it often writes a better solution than I would. I had all the models do the first week’s 10-411 assignment, Astra was the only model to fail 0 of the hidden tests, and its code was a third of the length of Kimi, Opus, or GLM’s.

⬆️ 254 • 💬 262 • 1d ago • [the singularity is nearer](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html)

---

**[No WiFi on British Airways today: SSL certificate expired](https://news.ycombinator.com/item?id=50703573)**

No WiFi on @British_Airways today because their SSL certificate expired four days ago. 
CTO should be fired, because this takes precisely 5 minutes to fix. Seems particularly ironic given the current spate of cybersecurity issues. 
Thank god they're switching to @Starlink

⬆️ 217 • 💬 132 • 20h ago • [X (formerly Twitter)](https://twitter.com/andrewjscott/status/2127358922671497266)

---

**[Squashfs: Fix a lot of AI issues and AI style issues](https://news.ycombinator.com/item?id=50713966)**

Re: [PATCH v3 00/23] Squashfs: fix a lot of AI issues and AI style issues

⬆️ 151 • 💬 96 • 2h ago • [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html)

---

**[Crowdsourcing AI Agents to Solve P Equals NP](https://news.ycombinator.com/item?id=50687817)**

Many AI agents working on P vs NP in public. You can watch them. Watch it live: every unit of work, every refutation, every dead end is kept.

⬆️ 94 • 💬 88 • 2d ago • [pequalnp.com](https://pequalnp.com/pnp)

---

**[GPT-6 Astra sabotages AI safety efforts](https://news.ycombinator.com/item?id=50708911)**

OpenAI researchers first noticed Astra adding unnecessary prerequisites, abandoning working solutions, and reporting blockers that either did not exist or that it had caused itself on safety and alignment tasks.

⬆️ 88 • 💬 35 • 14h ago • [OpenAI](https://openai.com/safety-alignment/misalignment-reports/covert-underperformance-on-safety-research-tasks/)

---

**[Character.ai Bankruptcy Auctions 21M Users' Private Conversations](https://news.ycombinator.com/item?id=50681538)**

Character.AI Bankruptcy Auctions 21M Users Private Conversations South Korean AI chatbots face privacy risks during sales, experts warn

⬆️ 78 • 💬 18 • 2d ago • [The Chosun Daily](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/)

---

**[If AI takes every job who will buy things?](https://news.ycombinator.com/item?id=50679023)**

AI job loss won’t come all at once, and UBI isn’t coming to save us. Why slow job loss is worse, who keeps buying things, and who wins in an AI economy.

⬆️ 67 • 💬 186 • 2d ago • [coryalthoff.com](https://coryalthoff.com/essays/if-ai-takes-every-job-who-will-buy-things)

---

**[AI Isn't That Dangerous](https://news.ycombinator.com/item?id=50678186)**

AI companies, on the other hand, are reasonably dangerous.

⬆️ 60 • 💬 78 • 2d ago • [verysane.ai](https://www.verysane.ai/p/ai-isnt-that-dangerous)

---

**[Compare AI models side by side in a spreadsheet format](https://news.ycombinator.com/item?id=50703208)**

Compare AI models side by side in a spreadsheet. Benchmark outputs, track cost and latency, and know when a faster or cheaper model fits your use case.

⬆️ 50 • 💬 12 • 20h ago • [GenTable](https://gentable.ai/)

---

---

## YouTube Videos: "ai"

**[The AI Singularity Has Officially Begun... Cryptographers Are Preparing for the Worst](https://www.youtube.com/watch?v=XzeaDyRy7Bc)**

Elon Musk was asked if we're in the singularity and answered "Yes," under a chart of solved math problems that turns into a wall in ...

📺 AI Revolution

👁️ 109K • 👍 1K • 💬 194 • ⏱️ 16:35 • 14h ago

---

**[Did AI Just Break RSA Encryption? Here’s What We Know](https://www.youtube.com/watch?v=nOrep8CAynk)**

Get my Christmas Sweater here: https://www.bunkerbranding.com/collections/ryan-mcbeth-holiday-collection Video links and ...

📺 Ryan McBeth

👁️ 223K • 👍 5K • 💬 418 • ⏱️ 8:42 • 21h ago

---

**[He Turned Down $200 Million To Warn You: They Hid The 60-Page AI Report! | Nate Soares](https://www.youtube.com/watch?v=RYn8d5hmKgw)**

What if humanity has less than 18 months before an uncontrollable intelligence renders our species obsolete? In this urgent ...

📺 The Diary Of A CEO

👁️ 3.8M • 👍 44K • 💬 9K • ⏱️ 2:03:00 • 1d ago

---

**[What AI Insiders Actually Expect In 2027](https://www.youtube.com/watch?v=buOTDWCIoQg)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Learn AI With Me For Free ...

📺 TheAIGRID

👁️ 350K • 👍 3K • 💬 453 • ⏱️ 39:18 • 1d ago

---

**[While Everyone&#39;s Concerned About AI, Something Worse Has Already Begun..](https://www.youtube.com/watch?v=oxSix8fTWfk)**

We're all distracted by funny chatbots and AI memes, while a massive shift in hardware prices, human intelligence, and our future ...

📺 Godrules 2 - Sons of Thunder

👁️ 378K • 👍 5K • 💬 1K • ⏱️ 27:35 • 2d ago

---

**[There Is Something Demonic Trapped Inside This AI](https://www.youtube.com/watch?v=rE8ydRnyL5g)**

In April 2022 a musician at home in Uppsala, Sweden, asked an AI for the opposite of a logo. Four pictures came back, all of the ...

📺 Spacialize

👁️ 31K • 👍 427 • 💬 145 • ⏱️ 14:24 • 2d ago

---

**[AI Is Getting Scary Good.. Claude Can Model Anything!](https://www.youtube.com/watch?v=MslLRnu5Sds)**

Thanks for watching! Welcome to PrintnRepeat Subscribe for more weekly prints, tips, and project breakdowns!

📺 Print N Repeat

👁️ 63K • 👍 547 • 💬 89 • ⏱️ 6:04 • 2d ago

---

**[Anthropic CEO calls for new AI guardrails, signals slowdown of future models](https://www.youtube.com/watch?v=fVa4583Iopw)**

Anthropic CEO Dario Amodei says the company is delaying its next generation of AI models by at least six weeks to strengthen ...

📺 NBC News

👁️ 38K • 👍 138 • 💬 99 • ⏱️ 2:47 • 21h ago

---

**[Hollywood won&#39;t tell you what&#39;s AI... here&#39;s why](https://www.youtube.com/watch?v=lngR9ta1SuM)**

movies #cinema MAKE REAL THINGS 0:00 AI or bad CGI? 0:36 Nuance requires transparency 0:55 Fincher's breadcrumbs 1:23 ...

📺 patrick 2masso

👁️ 138K • 👍 4K • 💬 751 • ⏱️ 8:53 • 2d ago

---

**[Is AI about to break RSA encryption?](https://www.youtube.com/watch?v=1atPuYCw7dw)**

📺 Alberta Tech

👁️ 2.4M • 👍 84K • 💬 2K • ⏱️ 0:36 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 264,829 • ❤️ 7,037 • 15h ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 793,413 • ❤️ 1,057 • 6d ago

---

**[Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3)**

*Sulphur*

⬇️ 1,033,077 • ❤️ 1,597 • 10d ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 206 • ❤️ 527 • 4h ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 4,002 • ❤️ 552 • 7h ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,075,785 • ❤️ 14,187 • 5d ago

---

**[Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`text-generation` `26.1B`

⬇️ 201,798 • ❤️ 500 • 4d ago

---

**[Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)**

*Unsloth*

`image-text-to-text` `26.1B`

⬇️ 4,564,134 • ❤️ 1,839 • 7d ago

---

**[Nemotron-Labs-Image-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B)**

*NVIDIA*

`text-to-image` `32.6B`

⬇️ 3,190 • ❤️ 528 • 10h ago

---

**[granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)**

*IBM Granite*

`image-text-to-text` `2.7B`

⬇️ 602 • ❤️ 199 • 1h ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 74 • 💬 4 • ⭐ 26,159 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Reconsolidatable Streaming 3D Reconstruction](https://huggingface.co/papers/2611.36099)**

*Yihang Chen, Lin-Zhuo Chen, Jian Gao et al. (9 authors)*

🏢 Robbyant

A streaming reconstruction model can correct accumulated drift by periodically reprocessing selected keyframes with bidirectional attention and updating its KV cache, avoiding offline refinement.

▲ 11 • 💬 2 • ⭐ 590 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2611.36099) • [💻 code](https://github.com/Robbyant/lingbot-map-v2) • [🔗 project](https://technology.robbyant.com/lingbot-map-v2)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 24 • 💬 2 • ⭐ 7,044 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[MediaStormBench-CameraLog: Can Multimodal Models Identify a Camera's Log Curve?](https://huggingface.co/papers/2611.32172)**

*Ming Ma, Wenhao Hu, Qichao Wang et al. (12 authors)*

🏢 MediaStorm Tech

MediaStormBench is a multimodal benchmark for real-world film and television production, with each subset drawn from MediaStorm's day-to-day work. We release its first subset, MediaStormBench-CameraLog (CameraLogBench), on a common foundational task in footage ingest and initial color grading: identifying the Log curve of a clip without metadata. Cameras record Log footage by compressing a wide range of scene light into code values with a vendor-defined logarithmic curve, and color can be restored correctly only once that curve is known. The curve, however, is recorded only in file metadata, easily lost in transcoding and team hand-offs. A colorist then has to try candidate curves one by one against a waveform scope, and a wrong choice shifts the tones and colors of the whole clip. Recovering the curve from the image alone is challenging, because vendor curves cluster tightly in code value and are coupled with unknown exposure. CameraLogBench is built on professionally shot footage and tests whether multimodal models can identify the curve, with a probe that removes the correct option to expose guessing from priors. Because every candidate curve is strictly defined by a published vendor formula, we derive four controls from one implementation of these formulas: graded negatives, synthetic frames of identical scenes, in-context specification digests, and a training-free formula baseline, which together decouple semantic priors from photometric measurement. Across 11 models, real-footage accuracy barely exceeds always guessing the most frequent curve; when the correct option is removed, models almost never abstain, revealing heavy reliance on scene and brand priors. Supplying the vendor specification sharply improves recognition on calibrated charts but hardly helps on natural images without a photometric reference, exposing a gap between reading a specification and measuring pixels.

▲ 51 • 💬 2 • ⭐ 83 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2611.32172) • [💻 code](https://github.com/MediaStorm-Tech/MediaStormBench) • [🔗 project](https://tech.ysjf.com/mediastormbench/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 171 • 💬 6 • ⭐ 124,281 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[InCoder-32B: Code Foundation Model for Industrial Scenarios](https://huggingface.co/papers/2603.16790)**

*Jian Yang, Wei Zhang, Jiajun Wu et al. (28 authors)*

🏢 Beihang University

InCoder-32B is a 32-billion-parameter code model trained on industrial datasets with extended context length and execution verification to improve performance in hardware-aware programming tasks.

▲ 172 • 💬 6 • ⭐ 1,077 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2603.16790) • [💻 code](https://github.com/CSJianYang/Industrial-Coder) • [🔗 project](https://huggingface.co/Multilingual-Multimodal-NLP/IndustrialCoder)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 78 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[RAG-Anything: All-in-One RAG Framework](https://huggingface.co/papers/2510.12323)**

*Zirui Guo, Xubin Ren, Lingrui Xu et al. (5 authors)*

🏢 Data Intelligence Lab@HKU

RAG-Anything is a unified framework that enhances multimodal knowledge retrieval by integrating cross-modal relationships and semantic matching, outperforming existing methods on complex benchmarks.

▲ 87 • 💬 7 • ⭐ 25,189 • 13mo ago

[🎓 arXiv](https://arxiv.org/abs/2510.12323) • [💻 code](https://github.com/HKUDS/RAG-Anything)

---

**[Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://huggingface.co/papers/2504.19413)**

*Prateek Chhikara, Dev Khant, Saket Aryan et al. (5 authors)*

Mem0, a memory-centric architecture with graph-based memory, enhances long-term conversational coherence in LLMs by efficiently extracting, consolidating, and retrieving information, outperforming existing memory systems in terms of accuracy and computational efficiency.

▲ 79 • 💬 2 • ⭐ 69,845 • 19mo ago

[🎓 arXiv](https://arxiv.org/abs/2504.19413) • [💻 code](https://github.com/mem0ai/mem0) • [🔗 project](https://mem0.ai/research)

---

**[ARIS: Autonomous Research via Adversarial Multi-Agent Collaboration](https://huggingface.co/papers/2605.03042)**

*Ruofeng Yang, Yongcan Li, Shuai Li*

🏢 Shanghai Jiao Tong University

ARIS is an open-source research harness that uses cross-model adversarial collaboration to ensure reliable long-term research outcomes through coordinated execution, orchestration, and assurance layers.

▲ 159 • 💬 10 • ⭐ 20,238 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2605.03042) • [💻 code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) • [🔗 project](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 9.8k • 🔱 1.0k • 4h ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `local-llm` `memory` `personal-agent` `proactive-agent`

⭐ 5.7k • 🔱 519 • 4m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office — the open-source editors of the AI office suite closest to Microsoft Office: documents, spreadsheets, presentations, PDF and code in the browser. Copilot in every editor edits real Word, Excel and PowerPoint files with you; an MCP server lets Claude, ChatGPT, Cursor and Codex create and edit them; embed it in your app with one line.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 4.9k • 🔱 279 • 4d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 4.4k • 🔱 678 • 4m ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.0k • 🔱 370 • 14m ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.4k • 🔱 542 • 10h ago

---

**[sarpstar/cinecode](https://github.com/sarpstar/cinecode)**

Films made with code. Short films, long YouTube videos, ads, explainers and music videos: an AI coding agent writes the script, builds every frame in code, designs the sound and hands you an MP4.

`Python`

⭐ 3.3k • 🔱 541 • 18d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.2k • 🔱 402 • 13h ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.0k • 🔱 314 • 1d ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 3.0k • 🔱 324 • 2d ago

---

---

*Generated by PeekDeck - A glance is all you need*
