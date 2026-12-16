---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-16T23:31:17.828704+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- news
- videos
- repositories
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 16, 2026 23:31 UTC):** Top headline: "Providing schools and parents controls for AI products" (blog.google).

**Last Updated:** December 16, 2026 at 23:31 UTC  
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

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 1mo ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

29d ago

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

**[Providing schools and parents controls for AI products](https://blog.google/products-and-platforms/products/education/ai-products-controls/)**

We’ve heard clearly from educators, parents, and policymakers that schools and families want more control over AI products for students.

blog.google • 6h ago

---

**[Google’s hard stance on AI search in schools just cost it $1 billion](https://arstechnica.com/tech-policy/2026/12/google-will-pay-1b-ftc-settlement-let-kids-opt-out-of-ai-in-schools/)**

FTC gets Google to cave to parents’ demands on AI search in schools.

Ars Technica • 5h ago

---

**[Google will let schools turn off its AI features after $1B settlement; CPS among schools blocking generative AI](https://www.cbsnews.com/chicago/news/google-will-let-schools-turn-off-ai-features-1b-settlement/)**

Google said Wednesday it will let schools turn off artificial intelligence features in its search engine following a $1 billion settlement with the Federal Trade Commission, which accused the tech giant of deceptively integrating AI into software used widely by children.

CBS News • 3m ago

---

**[Meta planned to scan and destroy books to train AI systems, documents show](https://www.theguardian.com/technology/2026/dec/16/meta-planned-to-scan-and-destroy-books-to-train-ai-systems-documents-show)**

Tech company’s ‘destructive scanning’ project allegedly aimed to digitise as many as 20m books

The Guardian • 3h ago

---

**[SpaceX Is Developing AI Chips With Broadcom, Report Says. The Risk for Nvidia.](https://www.barrons.com/articles/spacex-broadcom-nvidia-chips-ai-tech-6daf6161)**

Barron's • 41m ago

---

**[The Agentic AI Cyber Threat: What Measures Every Business Must Take](https://www.forbes.com/sites/chuckbrooks/2026/12/16/the-agentic-ai-cyber-threat-what-measures-every-business-must-take/)**

Forbes • 36m ago

---

**[Photoshop and Lightroom Now Let You Disable Generative AI](https://www.macrumors.com/2026/12/16/adobe-disable-generative-ai/)**

Adobe today added an option to disable generative AI features in Photoshop and Lightroom. The company said the new toggle is in response to feedback from users saying it's hard to tell which tools use generative AI and which don't. As generative AI opens up new capabilities, we're hearing from you about the choices you want to make around its use.

MacRumors • 7m ago

---

**[Warner plans to challenge Iran war, address AI concerns as Senate Intel chair](https://www.politico.com/live-updates/2026/12/16/congress/warner-senate-intel-iran-ai-01216322)**

Politico • 1h ago

---

**[Trump tells Reuters he is open to AI safeguards if China agrees; trade truce uncertain](https://www.reuters.com/world/trump-tells-reuters-that-he-xi-discussed-ai-guardrails-2026-12-16/)**

Reuters • 35m ago

---

**[Trump says US attitude to AI guardrails depends on China as he meets Xi at close of G20](https://www.theguardian.com/world/2026/dec/16/trump-xi-g20-miami-ai-safety-guardrails-china)**

The US president has chafed against global AI regulation but shown openness to a light-touch approach led by Washington and Beijing

The Guardian • 3h ago

---

---

## HackerNews: "ai"

**[Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747)**

⬆️ 676 • 💬 767 • 2d ago

---

**[Young viewers are losing interest in AI-made content](https://news.ycombinator.com/item?id=50883914)**

A study finds Gen Alpha and Gen Z don’t want to see AI-generated film or TV, and it's only gotten more pronounced over the past year.

⬆️ 585 • 💬 814 • 2d ago • [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/)

---

**[10 years after "stop training radiologists", AI fails 81-93% of full CT reports](https://news.ycombinator.com/item?id=50917761)**

Frontier AI catches 90% of limb fractures on X-ray, yet on 70 full Chest and Abdominal CTs even the strongest model wrote only 13 reports without a major clinical error.

⬆️ 558 • 💬 335 • 12h ago • [radaibench.org](https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/)

---

**[Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://news.ycombinator.com/item?id=50921426)**

⬆️ 540 • 💬 214 • 7h ago • [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/)

---

**[AI attack tools are making margin calls on tech debt](https://news.ycombinator.com/item?id=50914441)**

⬆️ 499 • 💬 287 • 20h ago • [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/)

---

**[Allstate has been attacked almost continuously by AI tools](https://news.ycombinator.com/item?id=50921788)**

⬆️ 385 • 💬 295 • 7h ago • [Allstate](https://www.allstate.com/serviceupdate)

---

**[AI was cheap until we couldn't work without it](https://news.ycombinator.com/item?id=50911359)**

Four years after ChatGPT arrived as a free research preview, OpenAI has introduced a computer assistant that could consume $18 to $20 in purchased credits

⬆️ 382 • 💬 430 • 1d ago • [ThePricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/)

---

**[Wait till AI turns its attention to papers in the humanities and social sciences](https://news.ycombinator.com/item?id=50894420)**

Uncovering bogus science papers is just the beginning. Wait till AI turns its attention to papers in the humanities and social sciences. The only thing that has protected them so far is that no one reads them. That is about to change.

⬆️ 335 • 💬 583 • 2d ago • [X (formerly Twitter)](https://twitter.com/paulg/status/2132515722815316160)

---

**[AI undermines decades of research on effective problem solving](https://news.ycombinator.com/item?id=50921804)**

Problem-solving research from biology, art, & industrial design contradicts our current AI trajectory

⬆️ 326 • 💬 146 • 7h ago • [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/)

---

**[$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://news.ycombinator.com/item?id=50921838)**

Superheat, the company behind the H1C water heater that mines Bitcoin, has unveiled a prototype of its latest creation, the Superheat I2C, which comes with the tagline...

⬆️ 188 • 💬 180 • 7h ago • [TechSpot](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)

---

---

## YouTube Videos: "ai"

**[TIME just exposed the whole AI sh*tshow](https://www.youtube.com/watch?v=LoGB4Q7V-mU)**

In 1473, a monk in Venice begged his government to shut down the printing press. Last week, TIME put the new version of that ...

📺 Mo Bitar

👁️ 343K • 👍 9K • 💬 1K • ⏱️ 8:38 • 12h ago

---

**[Arguing With The Most Advanced AI Until It Breaks](https://www.youtube.com/watch?v=onlUbUiAvBU)**

She was pressing me Subscribe! WE JUST HIT 60K WHILE FILMING THIS VIDEO. YA'LL ARE GOATED. The growth is ...

📺 Cam Whitt

👁️ 44K • 👍 1K • 💬 179 • ⏱️ 7:01 • 20h ago

---

**[US scrambles to investigate AI-powered cyberattacks](https://www.youtube.com/watch?v=4ZZneVS66LI)**

Chinese-speaking hackers used an AI tool to compromise more than 80 different US government websites in a matter of hours this ...

📺 CNN

👁️ 404K • 👍 2K • 💬 671 • ⏱️ 14:39 • 19h ago

---

**[CLAUDE AI CEO SAYS THEY DON&#39;T UNDERSTAND IT ANYMORE](https://www.youtube.com/watch?v=6kljQbJlHM0)**

Anthropic CEO Dario Amodei did a 60 Minutes interview with Ross Douthat. They talked about AI safety, Recursive Self ...

📺 HasanAbi

👁️ 108K • 👍 2K • 💬 477 • ⏱️ 23:33 • 7h ago

---

**[I Asked AI Questions It Didn&#39;t Want to Answer… 👀](https://www.youtube.com/watch?v=1669mrADeBg)**

How far can you push artificial intelligence before it challenges its own programming? Elizabeth April puts Nora AI to the test, ...

📺 Elizabeth April

👁️ 201K • 👍 8K • 💬 2K • ⏱️ 22:25 • 2d ago

---

**[Asking Dumb Questions To The Most Realistic AI](https://www.youtube.com/watch?v=ePfca1Hdvzo)**

It's never telling another joke   Subscribe! WE ARE ABOUT TO HIT 60K. YA'LL ARE GOATED. The growth is genuinely ...

📺 Cam Whitt

👁️ 231K • 👍 3K • 💬 303 • ⏱️ 7:02 • 2d ago

---

**[OpenAI&#39;s AI Just Created Math That Humans Can&#39;t Understand... And It WORKS](https://www.youtube.com/watch?v=lHpkLmgezHo)**

OpenAI just posted 12 new math papers from an unreleased internal model, claiming proofs of Schanuel's conjecture, the abc ...

📺 AI Revolution

👁️ 179K • 👍 2K • 💬 212 • ⏱️ 20:26 • 2d ago

---

**[xQc shows off his BEST GAME he&#39;s created with AI! | xQc Clips](https://www.youtube.com/watch?v=1awb1imkbYM)**

Subscribe to my other YouTube channels for even more content! Main Channel: https://bit.ly/3glPvVC xQc Reacts: ...

📺 xQc Clips

👁️ 62K • 👍 435 • 💬 138 • ⏱️ 6:37 • 21h ago

---

**[I&#39;m Begging You, Watch This Before You Switch AI Models](https://www.youtube.com/watch?v=1I2_bRY01Cw)**

Master Codex + Claude Code: https://chaseai.io/plus FREE community: https://chaseai.io/community Get 1:1 help: ...

📺 Chase AI

👁️ 74K • 👍 781 • 💬 110 • ⏱️ 23:22 • 2d ago

---

**[🔴DR DISRESPECT - VIBE CODING MY OWN GAME WITH AI](https://www.youtube.com/watch?v=IxGn4EVIKSw)**

"I'm vibe coding my own game live with GPT-6.3 Astra, Unreal Engine 5, and Codex. Vibe Labs has one employee, and the ...

📺 DrDisRespect

👁️ 432K • 👍 10K • 6h ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 44,508 • ❤️ 3,245 • 2d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 355,962 • ❤️ 10,161 • 8d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 13,017,502 • ❤️ 4,018 • 2d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 5,044,120 • ❤️ 2,357 • 13h ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 7,849 • ❤️ 971 • 4d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 8,624 • ❤️ 1,301 • 7d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 33,426,285 • ❤️ 4,128 • 7d ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 409,761 • ❤️ 1,130 • 7d ago

---

**[Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)**

*UkisAI*

`image-text-to-text` `56.8B`

⬇️ 4,901 • ❤️ 623 • 5d ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 16,770 • ❤️ 1,644 • 5d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 123 • 💬 7 • ⭐ 12,509 • 16d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 91 • 💬 6 • ⭐ 3,420 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 29,074 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models](https://huggingface.co/papers/2607.26056)**

*Junhan Sun, Hao Zhao, Guofeng Zhang*

🏢 Zhejiang University

INTACT is an end-to-end JEPA that learns intent-to-action mappings from unlabeled trajectories, enabling fast, search-free policies via distributional action laws with strong transfer and reduced sampling.

▲ 16 • 💬 3 • ⭐ 1,105 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.26056) • [💻 code](https://github.com/zju3dv/INTACT-JEPA) • [🔗 project](https://zju3dv.github.io/INTACT-JEPA/)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 49,736 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 1 • 💬 0 • ⭐ 1,543 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 188 • 💬 3 • ⭐ 1,794 • 14d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Unlimited SVG Works: Trace On - Projection of Visual Worlds into SVG-Anything](https://huggingface.co/papers/2612.24780)**

*Fanfan Liu, Youyang Yin, Mingxin Huang et al. (11 authors)*

🏢 BAIDU

Unlimited SVG is a 3B Mixture-of-Experts model with 0.5B active parameters that converts complex visual scenes into structured SVG representations through fine-grained visual perception, explicit visual logic, and a quality-guided recursive improvement framework.

▲ 7 • 💬 1 • ⭐ 5,471 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.24780) • [💻 code](https://github.com/baidu/Unlimited-SVG) • [🔗 project](https://unlimited-svg.github.io)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 29 • 💬 3 • ⭐ 1,373 • 10d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://huggingface.co/papers/2610.22732)**

*Aaron J. Li, Weijia Xu, Chandan Singh et al. (11 authors)*

🏢 Microsoft Research

TokenEconomizer reduces recurring token costs of coding agents across sequential real-world tasks by pruning irrelevant tools, injecting micro-skills, and interrupting failure loops.

▲ 25 • 💬 2 • ⭐ 9,315 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.22732) • [💻 code](https://github.com/microsoft/TokenEconomizer) • [🔗 project](https://tokeneconomizer.github.io/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 29.9k • 🔱 2.3k • 2d ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 8.7k • 🔱 1.3k • 4h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 7.2k • 🔱 740 • 2d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.1k • 🔱 1.0k • 2h ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 4.0k • 🔱 4.8k • 6d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.5k • 🔱 437 • 9h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.3k • 🔱 253 • 4d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 3.2k • 🔱 389 • 22h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.0k • 🔱 364 • 6d ago

---

**[PopostAI/popost](https://github.com/PopostAI/popost)**

Remake viral videos and image posts with AI agents. Turn links from 10+ platforms, including TikTok, Instagram, and YouTube, into editable projects. 200+ templates and support for 20+ agents including Codex and Claude Code. Free to run locally.

`HTML` `agent-skills` `ai-agents` `ai-video` `carousel-generator` `claude-code`

⭐ 2.8k • 🔱 276 • 15h ago

---

---

*Generated by PeekDeck - A glance is all you need*
