---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-18T18:17:00.530684+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- news
- repositories
- social
- videos
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 18, 2026 18:16 UTC):** Top headline: "This Little-Known Company Is Propping Up the A.I. Boom. What if It Collapses?" (The New York Times).

**Last Updated:** December 18, 2026 at 18:17 UTC  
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

**[This Little-Known Company Is Propping Up the A.I. Boom. What if It Collapses?](https://www.nytimes.com/2026/12/18/business/coreweave-ai-debt.html)**

The New York Times • 8h ago

---

**[Micron offers year-end reassurance on AI buildout. But skepticism remains](https://www.cnbc.com/2026/12/18/micron-closes-2026-on-reassuring-note-for-ai-buildout-skeptics-remain.html)**

Micron predicted that year-over-year revenue will almost triple in the current quarter and suggested that there's no slowdown in sight.

CNBC • 6h ago

---

**[Why Micron Stock’s Post-Earnings Tumble Is a Good Sign for AI](https://news.google.com/rss/articles/CBMihwFBVV95cUxPMlRTbTBPaUZramZKZjRJS2ZBVlFWS3A4QVU0OWdkWEZndU5vT0o4N25RcWdDblR4bk1KTTZUWDNWOFNlUFVpNm5CbnhaZEtPZWFCS2kxalpwWFdmSTVLWHJUX2d2bGVUT1ctRUZWdW8tSnR0MHE2MUNPWGZXWFJ5S21xQUxjU28?oc=5)**

Barron's • 1h ago

---

**[Micron's monster quarter came with a nasty surprise for AI investors](https://finance.yahoo.com/markets/stocks/article/microns-monster-quarter-came-with-a-nasty-surprise-for-ai-investors-133516135.html)**

Micron's quarter had one huge red flag.

Yahoo Finance • 31m ago

---

**[Schumer says putting guardrails on AI will top Democrats' agenda in new Congress](https://www.yahoo.com/news/politics/articles/schumer-says-putting-guardrails-ai-173606812.html)**

WASHINGTON, Dec 18 () - Incoming Senate Majority Leader Chuck Schumer said on Friday that putting guardrails on ‌AI must be the "highest priority" for the new Democratic-controlled ‌Congress that will...

Yahoo • 40m ago

---

**[Harvard, Stanford Professors Seek $2.5 Billion Valuation For New AI Lab](https://www.forbes.com/sites/iainmartin/2026/12/18/former-anthropic-researcher-in-talks-to-raise-200-million-for-neolab/)**

Forbes • 6m ago

---

**[10 AI chatbot apps for CarPlay](https://9to5mac.com/2026/12/18/ai-chatbot-apps-for-carplay/)**

Compare 10 AI chatbot apps for CarPlay. Find out when to use Claude Duet and what Claude can already do by voice.

9to5Mac • 10m ago

---

**[Exclusive | Banks Facing AI-Fueled Cyberattacks Suspected From China, State Actors](https://news.google.com/rss/articles/CBMitAFBVV95cUxPSFZXb0UzM28teTBIUzRQUllPVF9QOElEbXhNck5WWkhkcU5Va0oyaXdYTW0teGxKbXQzVmFyeHRnckh6MUxPSkZaVmV0Y3N0d0NKWHBjVW5DdlJmSy1va0RPTXh2SEdLNUVpMXZPV09PS2l5VlZJWUJlQ3R6RFZoMXV3N1MzR01fNnVIc3ZRRUV3Z2c3dWJENlVObmpRdDIwbVJJWEJXWUhUSTMwdkh6Tl9hcFA?oc=5)**

WSJ • 18h ago

---

**[How Hackers Are Stealing Your Deepest Secrets](https://www.nytimes.com/2026/12/16/technology/hackers-ai-cyberattack-ransom.html)**

The New York Times • 2d ago

---

**[Canada issues emergency checklist as it warns of AI-enabled cyberattacks](https://www.cnn.com/2026/12/17/americas/canada-digital-disruption-checklist-ai-cyberattacks-latam-intl)**

Canada is the latest country to urge its citizens to prepare for AI-enabled cyberattacks that could disrupt banking, communications, power, and other national infrastructure.

CNN • 19h ago

---

---

## HackerNews: "ai"

**[AI undermines decades of research on effective problem solving](https://news.ycombinator.com/item?id=50921804)**

Problem-solving research from biology, art, & industrial design contradicts our current AI trajectory

⬆️ 626 • 💬 272 • 2d ago • [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/)

---

**[Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://news.ycombinator.com/item?id=50921426)**

⬆️ 624 • 💬 264 • 2d ago • [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/)

---

**[Are radiologists out of a job? I tested 8 AI models to find out](https://news.ycombinator.com/item?id=50917761)**

Frontier AI catches 90% of limb fractures on X-ray, yet on 70 full Chest and Abdominal CTs even the strongest model wrote only 13 reports without a major clinical error.

⬆️ 577 • 💬 349 • 2d ago • [radaibench.org](https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/)

---

**[Allstate has been attacked almost continuously by AI tools](https://news.ycombinator.com/item?id=50921788)**

⬆️ 554 • 💬 408 • 2d ago • [Allstate](https://www.allstate.com/serviceupdate)

---

**[AI attack tools are making margin calls on tech debt](https://news.ycombinator.com/item?id=50914441)**

⬆️ 522 • 💬 298 • 2d ago • [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/)

---

**[Show HN: I'm 80 and built a wisdom playground with AI](https://news.ycombinator.com/item?id=50927560)**

A playground for life's big questions, with history's wisest minds. Ask anything, free.

⬆️ 498 • 💬 150 • 1d ago • [The Wisdom Table](https://wisdomtable.ai/)

---

**[AI was cheap until we couldn't work without it](https://news.ycombinator.com/item?id=50911359)**

Four years after ChatGPT arrived as a free research preview, OpenAI has introduced a computer assistant that could consume $18 to $20 in purchased credits

⬆️ 407 • 💬 463 • 2d ago • [ThePricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/)

---

**[Lies, Damned Lies, and AI Benchmarks](https://news.ycombinator.com/item?id=50948647)**

Don’t use somebody else’s score to choose a model.

⬆️ 359 • 💬 142 • 9h ago • [Hamel’s Blog](https://hamel.dev/blog/posts/benchmarks/)

---

**[$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://news.ycombinator.com/item?id=50921838)**

Superheat, the company behind the H1C water heater that mines Bitcoin, has unveiled a prototype of its latest creation, the Superheat I2C, which comes with the tagline...

⬆️ 221 • 💬 228 • 2d ago • [TechSpot](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)

---

**[Ask HN: Why is there such glee for AI subsuming humanity?](https://news.ycombinator.com/item?id=50922488)**

⬆️ 169 • 💬 278 • 2d ago

---

---

## YouTube Videos: "ai"

**[No one sees how bad this is about to get](https://www.youtube.com/watch?v=IH68Qi0nZb8)**

Why we're spending 2027 digging into AI OpenAI just released an off-the-shelf model that can do in a few seconds what it used to ...

📺 Max Fisher

👁️ 1.2M • 👍 30K • 💬 3K • ⏱️ 8:10 • 21h ago

---

**[Powerful new OpenAI model raises questions about security](https://www.youtube.com/watch?v=VMKci092Muc)**

Claims online that OpenAI's new GPT 6.3 Astra model can do everything from reading lips, to guessing phone passwords are ...

📺 NBC News

👁️ 60K • 👍 305 • 💬 82 • ⏱️ 3:34 • 16h ago

---

**[Sen Kennedy issues WARNING on China&#39;s access to US AI chips: &#39;Horse is out of the barn&#39;](https://www.youtube.com/watch?v=GMgJUMmmlsw)**

Sen. John Kennedy, R-La., addresses China's access to advanced Nvidia chips through smuggling and remote access. #foxnews ...

📺 Fox News

👁️ 14K • 👍 1K • 💬 145 • ⏱️ 0:35 • 3h ago

---

**[AI Panic Is a Cover-Up for Something Much Worse](https://www.youtube.com/watch?v=2sFXxsxYx3M)**

In this episode of 51/49, James exposes the real reason tech billionaires want you terrified of AI — breaking down how Anthropic ...

📺 51-49 with James Li

👁️ 127K • 👍 8K • 💬 1K • ⏱️ 10:04 • 1d ago

---

**[Big New Announcement with Dario Amodei (EXCLUSIVE)](https://www.youtube.com/watch?v=GZ5yON9Bhpk)**

The HUGE* Conversation with Anthropic CEO Dario Amodei Subscribe for more conversations with the biggest leaders in science ...

📺 Cleo Abram

👁️ 751K • 👍 14K • 💬 2K • ⏱️ 59:57 • 1d ago

---

**[The AI Bots Have TURNED on Us... 😳](https://www.youtube.com/watch?v=Rg7FP3bO66g)**

If you want to help support independent journalism, become a Member: ...

📺 Benny Johnson

👁️ 914K • 👍 29K • 💬 4K • ⏱️ 2:54 • 18h ago

---

**[Google&#39;s New AI Is Too Dangerous To Release](https://www.youtube.com/watch?v=N5IF_eai8fA)**

Subscribe To My Newsletter - https://theaigrid.com Listen on Spotify: https://creators.spotify.com/pod/profile/TheAIGRID/ ...

📺 TheAIGRID

👁️ 67K • 👍 674 • 💬 92 • ⏱️ 33:59 • 1d ago

---

**[This Anti-AI Ad Is SO UPSETTING And Effective](https://www.youtube.com/watch?v=KfXxmunIw0g)**

Dan Pfeiffer and Alex Wagner talk about Trump's messy G20 Summit, the battle over data centers, and a new poll raises questions ...

📺 Pod Save America

👁️ 179K • 👍 3K • 💬 562 • ⏱️ 11:27 • 1d ago

---

**[I Tried to Stop AI From Cloning My Steam Game](https://www.youtube.com/watch?v=LiRwBbZ6STg)**

I tested your ideas for stopping AI from cloning my Steam game: obfuscation, IL2CPP, then everything at once. All three were ...

📺 Evion

👁️ 20K • 👍 133 • 💬 37 • ⏱️ 17:14 • 2d ago

---

**[7 AI Breakthroughs Coming in 2027 (Evolutionary Shift Happening)](https://www.youtube.com/watch?v=8CC2YOduR6g)**

Seven things are coming in 2027 that have NEVER happened in human history. And number one is the reason the other six arrive ...

📺 The AGI Era

👁️ 16K • 💬 20 • ⏱️ 9:40 • 18h ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 90,338 • ❤️ 3,743 • 4d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 403,520 • ❤️ 10,505 • 10d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 6,081 • ❤️ 1,335 • 1h ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 9,944 • ❤️ 1,111 • 6d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 14,535,156 • ❤️ 4,213 • 1d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 36,286,946 • ❤️ 4,274 • 9d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 5,775,642 • ❤️ 2,457 • 2d ago

---

**[Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)**

*UkisAI*

`image-text-to-text` `56.8B`

⬇️ 6,181 • ❤️ 681 • 6h ago

---

**[NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 1,840 • ❤️ 485 • 1h ago

---

**[loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb)**

*Loyal.ai*

`text-generation` `26.9B`

⬇️ 147,378 • ❤️ 465 • 3h ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 111 • 💬 7 • ⭐ 13,309 • 17d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 97 • 💬 6 • ⭐ 3,486 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 15 • 💬 2 • ⭐ 202 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 29,525 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 50,093 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://huggingface.co/papers/2607.26056)**

*Junhan Sun, Hao Zhao, Guofeng Zhang*

🏢 Zhejiang University

INTACT is an end-to-end JEPA that learns intent-to-action mappings from unlabeled trajectories, enabling fast, search-free policies via distributional action laws with strong transfer and reduced sampling.

▲ 16 • 💬 3 • ⭐ 1,346 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.26056) • [💻 code](https://github.com/zju3dv/INTACT-JEPA) • [🔗 project](https://zju3dv.github.io/INTACT-JEPA/)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 1 • 💬 0 • ⭐ 1,711 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Unlimited SVG Works: Trace On - Projection of Visual Worlds into SVG-Anything](https://huggingface.co/papers/2612.24780)**

*Fanfan Liu, Youyang Yin, Mingxin Huang et al. (11 authors)*

🏢 BAIDU

Unlimited SVG is a 3B Mixture-of-Experts model with 0.5B active parameters that converts complex visual scenes into structured SVG representations through fine-grained visual perception, explicit visual logic, and a quality-guided recursive improvement framework.

▲ 8 • 💬 2 • ⭐ 5,649 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.24780) • [💻 code](https://github.com/baidu/Unlimited-SVG) • [🔗 project](https://unlimited-svg.github.io)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 184 • 💬 3 • ⭐ 1,844 • 15d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,670 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 32.2k • 🔱 2.5k • 4d ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 8.9k • 🔱 1.3k • 23h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 7.9k • 🔱 832 • 1d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.2k • 🔱 1.1k • 37m ago

---

**[PopostAI/popost](https://github.com/PopostAI/popost)**

Remake viral videos and image posts with AI agents. Turn links from 10+ platforms, including TikTok, Instagram, and YouTube, into editable projects. 200+ templates and support for 20+ agents including Codex and Claude Code. Free to run locally.

`HTML` `agent-skills` `ai-agents` `ai-video` `carousel-generator` `claude-code`

⭐ 4.5k • 🔱 392 • 1d ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 4.1k • 🔱 4.8k • 7d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 3.5k • 🔱 536 • 12h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.5k • 🔱 257 • 5d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.5k • 🔱 445 • 3h ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 3.3k • 🔱 401 • 2d ago

---

---

*Generated by PeekDeck - A glance is all you need*
