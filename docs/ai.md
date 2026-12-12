---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-12T05:16:49.292156+00:00'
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

**Summary (as of Dec 12, 2026 05:16 UTC):** Top headline: "Chinese-speaking hackers used AI to breach 80 different US government websites in hours, researchers say" (CNN).

**Last Updated:** December 12, 2026 at 05:16 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 24d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 25d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

25d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

25d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 25d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

24d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

25d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

25d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

25d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 24d ago

---

---

## Google News: "ai"

**[Chinese-speaking hackers used AI to breach 80 different US government websites in hours, researchers say](https://www.cnn.com/2026/12/11/politics/chinese-speaking-hackers-ai-breach-80-us-government-websites)**

Chinese-speaking hackers used an AI tool to compromise more than 80 different US government websites in a matter of hours this week, according to new research, underscoring the frantic pace at which AI-assisted hacks are stretching government defenses.

CNN • 6h ago

---

**[The AI Avalanche Continues to Sweep Over Math](https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/)**

Since the start of December, AI models have resolved major open questions in analysis, topology, algebraic geometry, and number theory.

Quanta Magazine • 12h ago

---

**[Pasadena police will use AI to audit body-cam footage after officer-on-officer 'horseplay' shooting](https://www.latimes.com/california/story/2026-12-11/pasadena-police-will-use-ai-to-audit-body-cam-footage-after-officer-on-officer-horseplay-shooting)**

After an officer-on-officer shooting last year, Pasadena police will begin using AI to review body cam footage that warrants further review, the department said.

Los Angeles Times • 1h ago

---

**[Beyond Fest Declares “We’d Rather Fold” Than Spotlight AI-Generated Films: “Creative Theft”](https://deadline.com/2026/12/beyond-fest-rather-fold-than-spotlight-ai-generated-films-1237248885/)**

As filmmaking titans like David Fincher, Steven Soderbergh and Martin Scorsese normalize AI, Beyond Fest is taking a stand for human-made art.

Deadline • 1h ago

---

**[Trump orders federal cybersecurity review as AI-fueled attacks hit states](https://apnews.com/article/trump-cybersecurity-presidential-memorandum-ai-29551f3dce15430cab197919bfaa04f6)**

AP News • 7h ago

---

**[After cutting staff, Ed Department will use AI to screen civil rights cases](https://www.npr.org/2026/12/11/nx-s1-6058153/education-civil-rights-artificial-intelligence)**

The U.S. Education Department is outsourcing tasks previously done by federal lawyers to contractors, including one that will use AI to screen complaints about discrimination at school.

NPR • 19h ago

---

**[Congress gives Trump power over Copyright Office, stoking AI fears](https://www.seattletimes.com/nation-world/nation-politics/congress-gives-trump-power-over-copyright-office-stoking-ai-fears/)**

Congress handed President Donald Trump control over the U.S. Copyright Office, despite fears among Democrats that he would use the power to grant artificial intelligence companies unfettered access to intellectual property.

The Seattle Times • 41m ago

---

**[Opinion | Who Will Win The A.I. Race? Thomas L. Friedman Just Returned From China With a Warning.](https://www.nytimes.com/2026/12/11/opinion/ai-china-us-rivalry.html)**

The New York Times • 19h ago

---

**[OpenAI Misses Product Revenue Goal by 42%, Report Says](https://www.bloomberg.com/news/articles/2026-12-11/openai-misses-product-revenue-goal-by-42-wsj-says)**

Bloomberg • 5h ago

---

**[You Can See Elon Musk's AI Data Center Pollution From Space](https://time.com/article/2026/12/11/spacex-ai-data-center-pollution-study/)**

A new study from MIT takes aim at a SpaceXSI data center behemoth

Time Magazine • 11h ago

---

---

## HackerNews: "ai"

**[Is your son an open source AI hacker?](https://news.ycombinator.com/item?id=50848787)**

A fictional satirical homage to Adequacy.org’s 2001 article, reimagined for the open-weight AI era.

⬆️ 1109 • 💬 195 • 1d ago • [Trust Me Bro Certificate Authority](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html)

---

**[US govt and frontier AI labs plotting to kill off open-weight AI models?](https://news.ycombinator.com/item?id=50847856)**

Just came off a call. The situation is serious.

There are rumors that right now, in exactly this moment, the government and frontier AI labs are plotting to kill off open-weight AI models.

They likely do this for three main reasons:

1) More and more users are adopting powerful open-weight models…

⬆️ 939 • 💬 482 • 1d ago • [X (formerly Twitter)](https://twitter.com/franzbruckhoff/status/2130839147124519241)

---

**[OpenFace – A permanent archive for open-source AI models](https://news.ycombinator.com/item?id=50850418)**

Censorship-resistant archival for open-source AI models and datasets. Deterministic BitTorrent v2 swarms, BEP-19 HTTP WebSeeds, zero-copy HF cache seeding, and drop-in HF_ENDPOINT compatibility.

⬆️ 939 • 💬 180 • 20h ago • [OpenFace](https://openface.co/)

---

**[Why are we taking AI executives seriously?](https://news.ycombinator.com/item?id=50822944)**

⬆️ 847 • 💬 791 • 2d ago

---

**[After Oakland installed classroom air purifiers, kids missed less school](https://news.ycombinator.com/item?id=50828982)**

⬆️ 742 • 💬 371 • 2d ago • [oaklandside.org](https://oaklandside.org/2026/12/04/after-oakland-installed-classroom-air-purifiers-kids-missed-less-school/)

---

**[A bill to provide for federal oversight of frontier AI [pdf]](https://news.ycombinator.com/item?id=50833479)**

⬆️ 445 • 💬 348 • 2d ago • [sarajacobs.house.gov](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf)

---

**[How much water and electricity does AI use?](https://news.ycombinator.com/item?id=50828791)**

New research estimates the energy, water and emissions used to answer ChatGPT and Codex queries. Explore the findings, methodology and limits.

⬆️ 263 • 💬 283 • 2d ago • [OpenAI](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)

---

**[How to make real pixel art games with AI](https://news.ycombinator.com/item?id=50849320)**

Lots of people love pixel art games, but when they make one with AI tools, it never looks quite right. It looks a little sloppy, and that usually comes down to a few core ideas of pixel art itself. This guide is a complete introduction to them: the grid, color, light, depth, motion and more. What each one is, how the industry does it well, which open-source libraries to learn from, and how to talk to your agent to get it right.

⬆️ 241 • 💬 165 • 22h ago • [Mopan](https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai)

---

**[Two House bills target open-weight AI with KYC checks and weight-release bans](https://news.ycombinator.com/item?id=50842509)**

WAKE THE FUCK UP: the US House is moving TWO BIPARTISAN BILLS right now to CRUSH open-weight AI on both fronts, with up to $10M/DAY fines on US weights plus $10,000 USER FINES for downloading Qwen or DeepSeek off Hugging Face without ID!

When I suggested 25 days ago to back up open-weight models l…

⬆️ 212 • 💬 196 • 1d ago • [X (formerly Twitter)](https://twitter.com/superalesha/status/2130956967006908910)

---

**[Artex: AI autonomous penetration testing system](https://news.ycombinator.com/item?id=50846892)**

ARTEX: AI autonomous penetration testing system. Self-hosted, model-agnostic, evidence-backed findings. Community continuation of Autumn-27/ARTEX, AGPL-3.0. - BaaRai/ARTEX

⬆️ 201 • 💬 77 • 1d ago • [GitHub](https://github.com/BaaRai/ARTEX)

---

---

## YouTube Videos: "ai"

**[We are close to the point of no return: AI expert](https://www.youtube.com/watch?v=RK16wu6RoLk)**

In a recent interview, Anthropic CEO Dario Amodei said he doesn't think tech leaders like Facebook's Mark Zuckerberg and ...

📺 CNN

👁️ 273K • 👍 2K • 💬 723 • ⏱️ 9:04 • 6h ago

---

**[AI News: 5 Things That Blew My Mind This Week](https://www.youtube.com/watch?v=4jnAd8OTUCg)**

Hire your own team of agents with Hyperagent for free here: ...

📺 Matt Wolfe

👁️ 49K • 👍 1K • 💬 110 • ⏱️ 28:25 • 9h ago

---

**[This AI Safety Expert Makes a Prediction No One Saw Coming | Roman Yampolskiy](https://www.youtube.com/watch?v=QJu1oiOAlzw)**

What if the plan to just unplug AI if it ever turns dangerous was never going to work? Roman Yampolskiy is an AI safety researcher ...

📺 Decoded Genius

👁️ 434K • 👍 4K • 💬 1K • ⏱️ 46:07 • 2d ago

---

**[&#39;AI SINGULARITY IS HERE&#39;: expert warns](https://www.youtube.com/watch?v=6PyNPx6YiXc)**

Futurist and XPRIZE founder Peter Diamandis joins 'Making Money' to discuss how AI is ushering in a new age of intelligence.

📺 Fox Business

👁️ 57K • 👍 334 • 💬 120 • ⏱️ 6:57 • 1d ago

---

**[OpenAI Just Caught Its AI Thinking About Upgrading Itself (In Private Notes)](https://www.youtube.com/watch?v=ljRHSHlk9zA)**

OpenAI caught an internal AI model reasoning about how its training would shape the smarter versions after it. It asked itself "What ...

📺 AI Revolution

👁️ 69K • 👍 980 • 💬 152 • ⏱️ 16:11 • 1d ago

---

**[&#39;Safety needs to catch up&#39;: Microsoft president urges action on AI risks](https://www.youtube.com/watch?v=7jFHaFSqKZQ)**

Microsoft President Brad Smith issued a warning that artificial intelligence is "slipping beyond our control." Smith called on ...

📺 PBS NewsHour

👁️ 13K • 👍 147 • ⏱️ 10:32 • 5h ago

---

**[AI Just Started Talking In a Language Humans Can’t Understand](https://www.youtube.com/watch?v=VTDYoA8lCxI)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Listen on Spotify: ...

📺 TheAIGRID

👁️ 130K • 👍 1K • 💬 310 • ⏱️ 30:40 • 1d ago

---

**[ai cyber war has begun, it&#39;s going to get worse before it gets better](https://www.youtube.com/watch?v=XuJfRprw1ak)**

More than 25 Australian organizations were hit in about 10 days. Woolworths, Australia Post, and millions of customer records.

📺 Alex Kal

👁️ 230K • 👍 4K • 💬 565 • ⏱️ 23:02 • 21h ago

---

**[Huge AI News: GPT-6.3 Astra Is Here, Nano Banana 3, Gemini Minis and More!](https://www.youtube.com/watch?v=PxsFI_KjvTk)**

Get started with Switch for free: https://devtoolsacademy.link/PJL This video is sponsored by Switch AI. Switch connects your ...

📺 Paul J Lipsky

👁️ 114K • 👍 1K • 💬 154 • ⏱️ 30:53 • 9h ago

---

**[Why AI Will Take Down Major Banks - Geoffrey Hinton](https://www.youtube.com/watch?v=B-HMzJ-ixyg)**

Geoffrey Hinton is a computer scientist and Nobel laureate. He joins the podcast to discuss the risks posed by advancing artificial ...

📺 Future of Life Institute

👁️ 267K • 👍 2K • 💬 619 • ⏱️ 14:06 • 16h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 244,580 • ❤️ 8,638 • 3d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 24,144,575 • ❤️ 3,478 • 2d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 2,793,716 • ❤️ 1,798 • 3d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 7,178,563 • ❤️ 3,083 • 6h ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 3,749 • ❤️ 843 • 2d ago

---

**[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)**

*Cohere Labs*

`automatic-speech-recognition` `2.1B`

⬇️ 18,559 • ❤️ 879 • 15h ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 36,815 • ❤️ 3,176 • 10d ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 5,992 • ❤️ 1,165 • 23h ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 116,145 • ❤️ 628 • 2d ago

---

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 43,114 • ❤️ 3,064 • 8d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 49 • 💬 2 • ⭐ 2,667 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 120 • 💬 7 • ⭐ 10,466 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 194 • 💬 3 • ⭐ 1,403 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 24 • 💬 3 • ⭐ 953 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 82 • 💬 5 • ⭐ 28,031 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 15 • 💬 2 • ⭐ 2,045 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,094 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Code as Pixels: Language Model Programs for Better Image Diffusion](https://huggingface.co/papers/2612.17346)**

*Hongyang Du, Yunfei Xie, Cheng Wan et al. (10 authors)*

🏢 USC Physical Superintelligence (PSI) Lab

A training-free framework uses language model programs to edit pixels at an intermediate diffusion step, enabling precise text-to-image generation and drift-free multi-turn editing without fine-tuning.

▲ 31 • 💬 2 • ⭐ 229 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.17346) • [💻 code](https://github.com/Hongyang-Du/code_as_pixels) • [🔗 project](https://hongyang-du.github.io/code_as_pixels/)

---

**[WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On](https://huggingface.co/papers/2612.13700)**

*Mengting Chen, Zuan Gao, Taihang Hu et al. (14 authors)*

🏢 alibaba

WearAct is a streaming, high-quality, interactive virtual try-on framework that combines multi-task training with event-guided streaming reinforcement learning to model user-garment interactions and is evaluated by a new benchmark.

▲ 45 • 💬 2 • ⭐ 314 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.13700) • [💻 code](https://github.com/TaobaoTmall-AlgorithmProducts/WearAct) • [🔗 project](https://taobaotmall-algorithmproducts.github.io/wearact/)

---

**[TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://huggingface.co/papers/2610.22732)**

*Aaron J. Li, Weijia Xu, Chandan Singh et al. (11 authors)*

🏢 Microsoft Research

TokenEconomizer reduces recurring token costs of coding agents across sequential real-world tasks by pruning irrelevant tools, injecting micro-skills, and interrupting failure loops.

▲ 21 • 💬 2 • ⭐ 8,849 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.22732) • [💻 code](https://github.com/microsoft/TokenEconomizer) • [🔗 project](https://tokeneconomizer.github.io/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 18.6k • 🔱 1.5k • 15m ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 7.1k • 🔱 1.0k • 5h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 6.7k • 🔱 1.0k • 55m ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 5.2k • 🔱 511 • 1d ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on GitHub Actions. They report broken flows, translation, layout and accessibility bugs.

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 4.4k • 🔱 508 • 15h ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.4k • 🔱 425 • 2d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.3k • 🔱 419 • 19h ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 2.5k • 🔱 4.5k • 1d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 2.5k • 🔱 306 • 1d ago

---

**[sol1560/Captae](https://github.com/sol1560/Captae)**

Local media downloader and library for macOS, Windows and Linux, with a browser extension and an MCP server for AI assistants

`Rust` `browser-extension` `downloader` `mcp` `media-library` `rust`

⭐ 2.4k • 🔱 287 • 9d ago

---

---

*Generated by PeekDeck - A glance is all you need*
