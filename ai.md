---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-18T06:17:23.643724+00:00'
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

**Summary (as of Dec 18, 2026 06:17 UTC):** Top headline: "Exclusive | Banks Facing AI-Fueled Cyberattacks Suspected From China, State Actors" (WSJ).

**Last Updated:** December 18, 2026 at 06:17 UTC  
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

**[Exclusive | Banks Facing AI-Fueled Cyberattacks Suspected From China, State Actors](https://news.google.com/rss/articles/CBMitAFBVV95cUxPSFZXb0UzM28teTBIUzRQUllPVF9QOElEbXhNck5WWkhkcU5Va0oyaXdYTW0teGxKbXQzVmFyeHRnckh6MUxPSkZaVmV0Y3N0d0NKWHBjVW5DdlJmSy1va0RPTXh2SEdLNUVpMXZPV09PS2l5VlZJWUJlQ3R6RFZoMXV3N1MzR01fNnVIc3ZRRUV3Z2c3dWJENlVObmpRdDIwbVJJWEJXWUhUSTMwdkh6Tl9hcFA?oc=5)**

WSJ • 6h ago

---

**[Peterson: The financial system’s biggest cyber risk is the Fed’s $5 trillion-a-day Venmo on steroids](https://www.cnbc.com/2026/12/17/fedwire-outage-bank-payments-cyber-risk-ai.html)**

Recent cyberattacks on financial firms raise questions about the most important financial institution of all. Are the systems at the Federal Reserve safe?

CNBC • 18h ago

---

**[Singapore Banks Suffer $44 Billion Rout as AI Lending Fears Grow](https://www.bloomberg.com/news/articles/2026-12-18/singapore-banks-suffer-44-billion-rout-as-ai-lending-fears-grow)**

Bloomberg.com • 55m ago

---

**[A new AI model solved an enduring Epstein mystery, and maybe killed a century-old home privacy tool](https://www.cbsnews.com/news/ai-chatgpt-reconstructs-shredded-epstein-files/)**

The latest ChatGPT model was able to transform some 109 pages of shredded Epstein files into 182 reconstructed panels.

CBS News • 8h ago

---

**[Six takeaways from Howard Lutnick’s Senate hearing on Nvidia AI chips](https://www.theguardian.com/us-news/2026/dec/17/howard-lutnick-senate-hearing-nvidia)**

Senators took commerce secretary to task over China’s access to Nvidia chips and Trump’s investment in company

The Guardian • 6h ago

---

**[Commerce Secretary Lutnick shifts blame over Nvidia AI chip sales in combative Senate hearing](https://apnews.com/article/nvidia-lutnick-ai-trump-commerce-chips-china-84cbf14c570a3165ab23866abc760a57)**

AP News • 9h ago

---

**[EXCLUSIVE Huawei targets over 2 million AI chips in 2027 but memory shortage threatens goal, sources say](https://www.reuters.com/world/china/huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal-2026-12-18/)**

Reuters • 23m ago

---

**[Can AI Break the Locks Protecting Your Data?](https://www.aljazeera.com/video/newsfeed/2026/12/18/can-ai-break-the-locks-protecting-your-data)**

AI labs say they've found weaknesses in some of the cryptography that protects the internet.

Al Jazeera • 13m ago

---

**[How managers can coach their teams as AI changes the job](https://www.cnbc.com/2026/12/18/manager-coaching-teams-ai-adoption.html)**

Managers need to coach employees through AI adoption, make time for training, and rethink how they measure productivity, according to experts.

CNBC • 1h ago

---

**[Sophie Rain Made $120 Million on OnlyFans. Will AI Take Her Job?](https://www.nytimes.com/2026/12/17/arts/sophie-rain-onlyfans-ai-sex-bots.html)**

The New York Times • 20h ago

---

---

## HackerNews: "ai"

**[AI undermines decades of research on effective problem solving](https://news.ycombinator.com/item?id=50921804)**

Problem-solving research from biology, art, & industrial design contradicts our current AI trajectory

⬆️ 620 • 💬 262 • 1d ago • [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/)

---

**[Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://news.ycombinator.com/item?id=50921426)**

⬆️ 620 • 💬 261 • 1d ago • [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/)

---

**[Are radiologists out of a job? I tested 8 AI models to find out](https://news.ycombinator.com/item?id=50917761)**

Frontier AI catches 90% of limb fractures on X-ray, yet on 70 full Chest and Abdominal CTs even the strongest model wrote only 13 reports without a major clinical error.

⬆️ 576 • 💬 348 • 1d ago • [radaibench.org](https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/)

---

**[Allstate has been attacked almost continuously by AI tools](https://news.ycombinator.com/item?id=50921788)**

⬆️ 550 • 💬 406 • 1d ago • [Allstate](https://www.allstate.com/serviceupdate)

---

**[AI attack tools are making margin calls on tech debt](https://news.ycombinator.com/item?id=50914441)**

⬆️ 518 • 💬 296 • 2d ago • [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/)

---

**[Show HN: I'm 80 and built a wisdom playground with AI](https://news.ycombinator.com/item?id=50927560)**

A playground for life's big questions, with history's wisest minds. Ask anything, free.

⬆️ 487 • 💬 146 • 1d ago • [The Wisdom Table](https://wisdomtable.ai/)

---

**[AI was cheap until we couldn't work without it](https://news.ycombinator.com/item?id=50911359)**

Four years after ChatGPT arrived as a free research preview, OpenAI has introduced a computer assistant that could consume $18 to $20 in purchased credits

⬆️ 404 • 💬 457 • 2d ago • [ThePricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/)

---

**[$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://news.ycombinator.com/item?id=50921838)**

Superheat, the company behind the H1C water heater that mines Bitcoin, has unveiled a prototype of its latest creation, the Superheat I2C, which comes with the tagline...

⬆️ 219 • 💬 227 • 1d ago • [TechSpot](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)

---

**[Ask HN: Why is there such glee for AI subsuming humanity?](https://news.ycombinator.com/item?id=50922488)**

⬆️ 168 • 💬 278 • 1d ago

---

**[AI companies said the quiet part out loud](https://news.ycombinator.com/item?id=50943084)**

Why AI leaders keep promising an AI supergod, and what their talk of merging into one company reveals about their business model.

⬆️ 131 • 💬 178 • 8h ago • [coryalthoff.com](https://coryalthoff.com/essays/ai-companies-finally-said-the-quiet-part-out-loud)

---

---

## YouTube Videos: "ai"

**[No one sees how bad this is about to get](https://www.youtube.com/watch?v=IH68Qi0nZb8)**

Why we're spending 2027 digging into AI OpenAI just released an off-the-shelf model that can do in a few seconds what it used to ...

📺 Max Fisher

👁️ 547K • 👍 17K • 💬 2K • ⏱️ 8:10 • 9h ago

---

**[Big New Announcement with Dario Amodei (EXCLUSIVE)](https://www.youtube.com/watch?v=GZ5yON9Bhpk)**

The HUGE* Conversation with Anthropic CEO Dario Amodei Subscribe for more conversations with the biggest leaders in science ...

📺 Cleo Abram

👁️ 474K • 👍 10K • 💬 1K • ⏱️ 59:57 • 13h ago

---

**[AI Panic Is a Cover-Up for Something Much Worse](https://www.youtube.com/watch?v=2sFXxsxYx3M)**

In this episode of 51/49, James exposes the real reason tech billionaires want you terrified of AI — breaking down how Anthropic ...

📺 51-49 with James Li

👁️ 117K • 👍 7K • 💬 1K • ⏱️ 10:04 • 1d ago

---

**[This 10ft AI Robot Just Convinced Everyone It&#39;s Too Late](https://www.youtube.com/watch?v=t79mFckpJSQ)**

Bianca Censori recently unveiled a 10ft AI robot in New York as part of her BIO POP 02 exhibit titled Bianca Is My Baby Doll (The ...

📺 The Truth IS

👁️ 234K • 👍 5K • 💬 1K • ⏱️ 11:38 • 1d ago

---

**[Google&#39;s New AI Is Too Dangerous To Release](https://www.youtube.com/watch?v=N5IF_eai8fA)**

Subscribe To My Newsletter - https://theaigrid.com Listen on Spotify: https://creators.spotify.com/pod/profile/TheAIGRID/ ...

📺 TheAIGRID

👁️ 51K • 👍 540 • 💬 77 • ⏱️ 33:59 • 15h ago

---

**[AI Expert WARNS: AI Won&#39;t Just Replace Humans; It&#39;s Actually Much Worse](https://www.youtube.com/watch?v=5O--zMOUKx4)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Dr.

📺 Neural Nutshell

👁️ 232K • 👍 2K • 💬 608 • ⏱️ 24:30 • 2d ago

---

**[Destiny LOSES IT Watching This AI Interview](https://www.youtube.com/watch?v=bVVBnPwIDiM)**

Original video:https://www.youtube.com/watch?v=owfR2IAV-dk Support Destiny: ▻ Destiny's Official Site: ...

📺 Tiny Rewind

👁️ 46K • 👍 408 • 💬 137 • ⏱️ 48:18 • 2d ago

---

**[A New AI (Muse) Has Been Added to WhatsApp – Turn It Off!](https://www.youtube.com/watch?v=qsjBc63Qr2k)**

WhatsApp has added a new AI called Muse. But what information can it access, and what does this mean for your privacy? In this ...

📺 Useful Things

👁️ 196K • 👍 1K • 💬 90 • ⏱️ 3:16 • 2d ago

---

**[REPORT: AI WORKERS BUYING GUNS AND STOCKPILING FOOD, FEARS OF 2027 ‘BLACK SKY’ EVENT w/ Jason Hanson](https://www.youtube.com/watch?v=AQ5sqypJnTU)**

Join this channel to get access to perks: https://www.youtube.com/channel/UCTWBp-39z6tvz4-LQB-Z_åçQA/join ...

📺 Mario Nawfal

👁️ 88K • 👍 2K • 💬 544 • ⏱️ 22:08 • 1d ago

---

**[US scrambles to investigate AI-powered cyberattacks](https://www.youtube.com/watch?v=4ZZneVS66LI)**

Chinese-speaking hackers used an AI tool to compromise more than 80 different US government websites in a matter of hours this ...

📺 CNN

👁️ 474K • 👍 2K • 💬 731 • ⏱️ 14:39 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 66,827 • ❤️ 3,664 • 3d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 378,565 • ❤️ 10,485 • 9d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

⬇️ 0 • ❤️ 983 • 8h ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 9,008 • ❤️ 1,103 • 5d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 5,480,647 • ❤️ 2,474 • 1d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 13,846,172 • ❤️ 4,235 • 22h ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 34,959,868 • ❤️ 4,290 • 8d ago

---

**[Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)**

*UkisAI*

`image-text-to-text` `56.8B`

⬇️ 5,602 • ❤️ 699 • 6d ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 431,816 • ❤️ 1,266 • 8d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 9,175 • ❤️ 1,365 • 8d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 124 • 💬 7 • ⭐ 13,092 • 17d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 95 • 💬 6 • ⭐ 3,465 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 15 • 💬 2 • ⭐ 132 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 50,021 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://huggingface.co/papers/2607.26056)**

*Junhan Sun, Hao Zhao, Guofeng Zhang*

🏢 Zhejiang University

INTACT is an end-to-end JEPA that learns intent-to-action mappings from unlabeled trajectories, enabling fast, search-free policies via distributional action laws with strong transfer and reduced sampling.

▲ 16 • 💬 3 • ⭐ 1,293 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.26056) • [💻 code](https://github.com/zju3dv/INTACT-JEPA) • [🔗 project](https://zju3dv.github.io/INTACT-JEPA/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 29,251 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 1 • 💬 0 • ⭐ 1,690 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Unlimited SVG Works: Trace On - Projection of Visual Worlds into SVG-Anything](https://huggingface.co/papers/2612.24780)**

*Fanfan Liu, Youyang Yin, Mingxin Huang et al. (11 authors)*

🏢 BAIDU

Unlimited SVG is a 3B Mixture-of-Experts model with 0.5B active parameters that converts complex visual scenes into structured SVG representations through fine-grained visual perception, explicit visual logic, and a quality-guided recursive improvement framework.

▲ 8 • 💬 2 • ⭐ 5,584 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.24780) • [💻 code](https://github.com/baidu/Unlimited-SVG) • [🔗 project](https://unlimited-svg.github.io)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 190 • 💬 3 • ⭐ 1,830 • 15d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 29 • 💬 3 • ⭐ 1,451 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 31.6k • 🔱 2.4k • 3d ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 8.9k • 🔱 1.3k • 11h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 7.6k • 🔱 795 • 15h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.2k • 🔱 1.1k • 48s ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 4.0k • 🔱 4.8k • 7d ago

---

**[PopostAI/popost](https://github.com/PopostAI/popost)**

Remake viral videos and image posts with AI agents. Turn links from 10+ platforms, including TikTok, Instagram, and YouTube, into editable projects. 200+ templates and support for 20+ agents including Codex and Claude Code. Free to run locally.

`HTML` `agent-skills` `ai-agents` `ai-video` `carousel-generator` `claude-code`

⭐ 3.8k • 🔱 357 • 1d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.5k • 🔱 442 • 12h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.5k • 🔱 256 • 5d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 3.3k • 🔱 506 • 53m ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 3.3k • 🔱 400 • 2d ago

---

---

*Generated by PeekDeck - A glance is all you need*
