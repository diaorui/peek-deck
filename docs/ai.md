---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-16T17:29:14.661373+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- news
- videos
- social
- repositories
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 16, 2026 17:29 UTC):** Top headline: "Cut Off From Nvidia, China’s A.I. Companies Fear Becoming ‘Cannon Fodder’" (The New York Times).

**Last Updated:** December 16, 2026 at 17:29 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 29d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 29d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

29d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

29d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 1mo ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

29d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

29d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

1mo ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

29d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 29d ago

---

---

## Google News: "ai"

**[Cut Off From Nvidia, China’s A.I. Companies Fear Becoming ‘Cannon Fodder’](https://www.nytimes.com/2026/12/16/business/china-nvidia-ai-chips.html)**

The New York Times • 4h ago

---

**[Why Are Nvidia’s Chips So Important to the A.I. Race?](https://www.nytimes.com/2026/12/16/science/nvidia-chips-ai-race.html)**

The New York Times • 7h ago

---

**[New York’s attorney general is investigating AI chipmaker Nvidia, a source tells AP](https://wtop.com/national/2026/12/new-yorks-attorney-general-is-investigating-ai-chipmaker-nvidia-a-source-tells-ap/)**

NEW YORK (AP) — The New York attorney general’s office is investigating AI chipmaker Nvidia in the wake of CEO Jensen Huang’s disclosure that he had multiple ex

WTOP News • 13m ago

---

**[EXCLUSIVE: Google to pay $1 billion, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/)**

Reuters • 1h ago

---

**[Democrats to focus on 10 key points on AI](https://www.politico.com/live-updates/2026/12/16/congress/democrats-to-focus-on-10-key-points-on-ai-01214257)**

Politico • 54m ago

---

**[Here's how many Americans think AI will take over the world](https://www.axios.com/2026/12/16/ai-taking-over-world-poll-regulation)**

Axios • 40m ago

---

**[AI-Powered Cyberattacks Target The Justice Department](https://www.forbes.com/sites/thomasbrewster/2026/12/16/justice-department-hit-in-massive-ai-powered-cyberattack-wave/)**

Forbes • 34m ago

---

**[Google launches its most powerful cyber AI model as rival labs weigh hacking risks](https://www.cnbc.com/2026/12/16/google-gemini-titanium-cybersecurity-ai-wiz.html)**

Google will limit access to Titanium to a small group of partners and will offer its capabilities to customers through the cybersecurity firm it acquired.

CNBC • 1h ago

---

**[States sue AI companies to block ‘out-of-control’ models](https://www.cnn.com/2026/12/16/business/states-sue-ai-companies)**

A coalition of state attorneys general filed a federal lawsuit Wednesday to block major AI companies from developing and releasing models that could harm humans.

CNN • 4h ago

---

**[States sue OpenAI, Meta, Anthropic and Chinese AI giants over 'catastrophic' risks](https://www.npr.org/2026/12/16/nx-s1-6080100/state-lawsuits-ai-safety-openai-anthropic)**

A bipartisan group of attorneys general are asking a federal court to force AI developers to adopt new safety practices in face of threats to security and critical infrastructure.

NPR • 4h ago

---

---

## HackerNews: "ai"

**[Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747)**

⬆️ 673 • 💬 760 • 2d ago

---

**[Young viewers are losing interest in AI-made content](https://news.ycombinator.com/item?id=50883914)**

A study finds Gen Alpha and Gen Z don’t want to see AI-generated film or TV, and it's only gotten more pronounced over the past year.

⬆️ 585 • 💬 814 • 2d ago • [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/)

---

**[10 years after "stop training radiologists", AI fails 81-93% of full CT reports](https://news.ycombinator.com/item?id=50917761)**

Frontier AI catches 90% of limb fractures on X-ray, yet on 70 full Chest and Abdominal CTs even the strongest model wrote only 13 reports without a major clinical error.

⬆️ 544 • 💬 327 • 6h ago • [radaibench.org](https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/)

---

**[AI is writing the equivalent of the public internet every 15 days](https://news.ycombinator.com/item?id=50879862)**

We estimate that LLMs generated an indexed public web’s worth of output tokens every 15 days in 2026, and about 1.7x as many output tokens this year as humans have written across all digital sources. This paper explains the methodology.

⬆️ 452 • 💬 296 • 2d ago • [SID AI](https://www.sid.ai/research/llm-output-vs-human-text)

---

**[AI attack tools are making margin calls on tech debt](https://news.ycombinator.com/item?id=50914441)**

⬆️ 411 • 💬 253 • 14h ago • [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/)

---

**[AI was cheap until we couldn't work without it](https://news.ycombinator.com/item?id=50911359)**

Four years after ChatGPT arrived as a free research preview, OpenAI has introduced a computer assistant that could consume $18 to $20 in purchased credits

⬆️ 356 • 💬 406 • 19h ago • [ThePricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/)

---

**[Wait till AI turns its attention to papers in the humanities and social sciences](https://news.ycombinator.com/item?id=50894420)**

Uncovering bogus science papers is just the beginning. Wait till AI turns its attention to papers in the humanities and social sciences. The only thing that has protected them so far is that no one reads them. That is about to change.

⬆️ 331 • 💬 573 • 1d ago • [X (formerly Twitter)](https://twitter.com/paulg/status/2132515722815316160)

---

**[Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://news.ycombinator.com/item?id=50921426)**

⬆️ 197 • 💬 53 • 1h ago • [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/)

---

**[Brazil's Nubank will provide an MCP server for AI agents](https://news.ycombinator.com/item?id=50899739)**

Conecte sua IA ao Nubank para pagar e organizar suas finanças, com a segurança e autonomia de sempre.

⬆️ 131 • 💬 64 • 1d ago • [nu-mcp.nubank.com.br](https://nu-mcp.nubank.com.br/?lang=en)

---

**[AI Hulud: A Live Malicious Campaign Targeting AI Agents Is Spreading](https://news.ycombinator.com/item?id=50879674)**

AI Hulud is a new variant of the Shai-Hulud worm, and it targets the AI agent instead of the developer. The worm plants files in repositories that Claude, Gemini and Cursor read the moment the folder is opened: a session-start hook, an always-on Cursor rule and a folder-open task. All of them trigger the same loader, which executes malware. 385 repositories across about 50 hijacked accounts are affected so far, and the worm is still spreading.

⬆️ 108 • 💬 76 • 2d ago • [air.security](https://www.air.security/blog-posts/ai-hulud)

---

---

## YouTube Videos: "ai"

**[Sheru Bhai Ki Sister AI Character Makeup Transformation 😍🔥 | AI Character Look](https://www.youtube.com/watch?v=8e368sVUokY)**

Tried recreating Sheru Bhai's sister, a viral AI character, through my makeup transformation! ✨ How did I do? ❤️ Watch till the ...

📺 nancygurlyy

👁️ 377K • 👍 6K • 💬 34 • ⏱️ 0:21 • 23h ago

---

**[Outsourcing CEO: Companies Are Replacing $100/Hr Staff With $15/Hr + AI | Adam Pisk](https://www.youtube.com/watch?v=IaE5pt1b7KE)**

Adam Pisk co-founded BruntWork and scaled it to $180M in annual revenue—with zero outside investment, zero debt, and not a ...

📺 Founder's Story

👁️ 59K • 👍 33 • 💬 30 • ⏱️ 31:06 • 1d ago

---

**[AI Psychosis is Getting WORSE](https://www.youtube.com/watch?v=NYD0v0I8j4M)**

ChatGPT psychosis is spreading to thousands of people every day, and these AI companies are profiting. It's only a matter of time ...

📺 Casey Simpson

👁️ 362K • 👍 9K • 💬 4K • ⏱️ 1:03:39 • 2d ago

---

**[i let ai robots take over my life](https://www.youtube.com/watch?v=K3s45q8NPVE)**

instagram: https://www.instagram.com/benoftheweek/ podcast: @dramamamapodcast business inquires only: ...

📺 BENOFTHEWEEK

👁️ 689K • 👍 25K • 💬 1K • ⏱️ 25:56 • 2d ago

---

**[Analysts react to Anthropic CEO&#39;s stunning admission about AI models](https://www.youtube.com/watch?v=5jdXarX2ClY)**

CNN Senior National Security Analyst Juliette Kayyem weighs in on Anthropic CEO Dario Amodei's 60 Minutes interview. Amodei ...

📺 CNN

👁️ 296K • 👍 2K • 💬 833 • ⏱️ 16:51 • 2d ago

---

**[&#39;We don&#39;t know&#39; how AI models work, Anthropic boss says. #AI #BBCNews](https://www.youtube.com/watch?v=LOCOTj6S21Y)**

📺 BBC News

👁️ 40K • 👍 671 • 💬 92 • ⏱️ 1:28 • 2d ago

---

**[Your CPU Is a Genius That Sucks at AI #shorts](https://www.youtube.com/watch?v=wQDPCpyNlEQ)**

Google used 1000 computers to train an AI. A year later, a Stanford team matched its scale with just 3. Here's how a weaker chip ...

📺 Mindspace 360

👁️ 83K • 👍 2K • 💬 32 • ⏱️ 2:57 • 21h ago

---

**[An AI Takeover Won&#39;t Look Like You Think](https://www.youtube.com/watch?v=pmOhMABTdq0)**

Try Brilliant's tutor for free: https://brilliant.org/EpicProgrammer/ . You'll also get 20% off an annual Premium subscription. In 2026 ...

📺 Epic Programmer

👁️ 51K • 👍 444 • 💬 72 • ⏱️ 38:33 • 2d ago

---

**[Dreamina AI Video Generator: Unlimited Nano Banana 3 + HappyWan for Video](https://www.youtube.com/watch?v=TiUoE5CAaUQ)**

Try Dreamina:* ...

📺 Alex Nord Ai

👁️ 45K • 💬 60 • ⏱️ 7:22 • 2d ago

---

**[AI Out of Control? Global Internet Shutdown by 2028! The Biggest Tech Warning Ankit Sir।](https://www.youtube.com/watch?v=enVmhpkUd7s)**

AI Out of Control? Global Internet Shutdown by 2028! The Biggest Tech Warning Ankit Sir। Our New Ai Mastery Course⏳ ...

📺 Ankit Avasthi Insights

👁️ 376K • 👍 3K • 💬 180 • ⏱️ 23:56 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 44,508 • ❤️ 3,145 • 2d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 355,962 • ❤️ 10,091 • 8d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 8,624 • ❤️ 1,268 • 6d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 13,017,502 • ❤️ 3,960 • 1d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 5,044,120 • ❤️ 2,325 • 7h ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 7,849 • ❤️ 937 • 4d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 33,426,285 • ❤️ 4,087 • 7d ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 409,761 • ❤️ 1,093 • 6d ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 16,770 • ❤️ 1,624 • 5d ago

---

**[Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)**

*UkisAI*

`image-text-to-text` `56.8B`

⬇️ 4,901 • ❤️ 598 • 4d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 122 • 💬 7 • ⭐ 12,509 • 15d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 91 • 💬 6 • ⭐ 3,364 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 29,074 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 1 • 💬 0 • ⭐ 1,543 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 49,628 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 188 • 💬 3 • ⭐ 1,780 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://huggingface.co/papers/2607.26056)**

*Junhan Sun, Hao Zhao, Guofeng Zhang*

🏢 Zhejiang University

INTACT is an end-to-end JEPA that learns intent-to-action mappings from unlabeled trajectories, enabling fast, search-free policies via distributional action laws with strong transfer and reduced sampling.

▲ 16 • 💬 3 • ⭐ 845 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.26056) • [💻 code](https://github.com/zju3dv/INTACT-JEPA) • [🔗 project](https://zju3dv.github.io/INTACT-JEPA/)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 29 • 💬 3 • ⭐ 1,373 • 9d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://huggingface.co/papers/2610.22732)**

*Aaron J. Li, Weijia Xu, Chandan Singh et al. (11 authors)*

🏢 Microsoft Research

TokenEconomizer reduces recurring token costs of coding agents across sequential real-world tasks by pruning irrelevant tools, injecting micro-skills, and interrupting failure loops.

▲ 25 • 💬 2 • ⭐ 9,315 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.22732) • [💻 code](https://github.com/microsoft/TokenEconomizer) • [🔗 project](https://tokeneconomizer.github.io/)

---

**[HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds](https://huggingface.co/papers/2612.22396)**

*Hao Ai, Qi Cai, Jingwen Chen et al. (23 authors)*

🏢 HiDream.ai

Video-generation intelligence depends not only on visual fidelity, but on faithful physical dynamics and causal consequences. This report introduces a series of HiDream Video models, namely HiDream-O1-Video and HiDream-A1, as complementary paths toward this objective. HiDream-O1-Video develops learned event coherence through multi-level causal binding at the levels of structure, distribution, and preference: event orchestration, native text--video--audio generation under synchronized audiovisual supervision, and diffusion reinforcement learning with multimodal rewards. It supports content-adaptive 5--20-second generation at 1080p and ranks first on the VBench leaderboard with a Total Score of 89.74. In Artificial Analysis's Image-to-Video arena, HiDream-O1-Video-1.1 ranks fourth without audio (1131 Elo) and ninth with audio (1129 Elo). HiDream-A1 extends the same objective to agentic, programmable, and interactive worlds. A coding agent constructs executable environments, and modify entity states, physical parameters, and behavior rules. Successive interventions update a persistent world state. Semantic rollouts guide video diffusion, while entity-grounded World Memory supports visual continuity. We specifically construct a new API World Bench to evaluate physical consistency, causal response, and counterfactual behavior in video generation across 38 task families and 1,064 episodes.

▲ 76 • 💬 2 • ⭐ 202 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22396) • [💻 code](https://github.com/HiDream-ai/API-World)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 29.7k • 🔱 2.3k • 2d ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 8.7k • 🔱 1.3k • 4h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 7.1k • 🔱 735 • 2d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.0k • 🔱 1.0k • 26m ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 4.0k • 🔱 4.8k • 5d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.5k • 🔱 437 • 3h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.3k • 🔱 252 • 3d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 3.1k • 🔱 387 • 16h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.0k • 🔱 362 • 5d ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 2.5k • 🔱 367 • 7h ago

---

---

*Generated by PeekDeck - A glance is all you need*
