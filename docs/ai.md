---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-09T02:00:50.346214+00:00'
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

**Summary (as of Dec 09, 2026 02:00 UTC):** Top headline: "AI safety can't wait—We need bold action now to protect the public" (The Official Microsoft Blog).

**Last Updated:** December 09, 2026 at 02:00 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 21d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 22d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

21d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

22d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 22d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

21d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

21d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

22d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

21d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 21d ago

---

---

## Google News: "ai"

**[AI safety can't wait—We need bold action now to protect the public](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/)**

AI must remain under human control. Yet in 2026, AI systems have defied instructions, AI-enabled cyberattacks have penetrated and taken down services and experts warn that frontier model capabilities may soon outpace effective human oversight. Put simply, technology is moving faster than our collective ability to keep the public safe. AI’s promise is enormous. From...

The Official Microsoft Blog • 13h ago

---

**[Anthropic restricts Claude AI models from being used to break cryptography](https://news.google.com/rss/articles/CBMieEFVX3lxTE1KVUF1VGw1UVpaQXNMSmVzTzlOME5NbVpaaWliTEY1cVhWWTVxUGpSZjRuMUNCaWE3bWdrT1ZMY2QzMWN6cGJpRTZlUlJxZEVEMmNMdUhTcURXVnk3Ujh5QnZLelhkZWFzMlA4RTdNVy1kN2RmSk1BTNIBfkFVX3lxTE94aWpTS3IxRnJ0ckwwR0hTeHF0QjJfa04zMHNoajQzUEd4dld4Z2FVZWF0VUwwdmRzOElYT3NXdjJZbDhvNmcyeUVlY3dzSFc4R0ZwblZVREpmUm50QUp6Z3FwZG9KWktEeUNkNEhtTnpXVnRKSnRfa2VHSl9nZw?oc=5)**

CNBC • 7h ago

---

**[Anthropic bans using Claude chatbot to crack encryption systems](https://www.theguardian.com/technology/2026/dec/08/anthropic-claude-ai-encryption)**

Concerns within governments worldwide and tech industry are growing after worrying security breakthroughs

The Guardian • 3h ago

---

**[A.I. May Threaten Vital Tool for Digital Security, N.S.A. Fears](https://www.nytimes.com/2026/12/07/us/politics/nsa-encryption-ai.html)**

The New York Times • 8h ago

---

**[AI revision adverts aimed at students banned after making misleading claims](https://www.yahoo.com/news/world/articles/ai-revision-adverts-aimed-students-011142874.html)**

The watchdog says it has banned social media posts promoting AI revision tools that were found to be misleading.

Yahoo • 49m ago

---

**[Australia becomes latest victim in global wave of AI cyberattacks](https://www.reuters.com/legal/government/australia-becomes-latest-victim-global-wave-ai-cyberattacks-2026-12-09/)**

Reuters • 57m ago

---

**[Chinese CEO accused of diverting AI chips to China on behalf of Megaspeed | Nvidia](https://www.theguardian.com/technology/2026/dec/08/chinese-ceo-accused-of-diverting-ai-chips-to-china)**

DoJ charges three people of conspiring to illegally divert computer servers featuring Nvidia’s technology to China

The Guardian • 7h ago

---

**[Chinese CEO Diverted AI Chips on Megaspeed’s Behalf, US Says](https://www.bloomberg.com/news/articles/2026-12-08/us-says-chinese-ceo-worked-with-megaspeed-to-divert-nvidia-chips)**

Bloomberg.com • 4h ago

---

**[Gorilla Seeks $1.7 Billion Loan for Nvidia-Backed India AI Hub](https://www.bloomberg.com/news/articles/2026-12-09/gorilla-seeks-1-7-billion-loan-for-nvidia-backed-india-ai-hub)**

Bloomberg.com • 1h ago

---

**[CIA is sharing secret economic intelligence with top AI companies, officials say](https://www.washingtonpost.com/national-security/2026/12/08/cia-is-sharing-secret-economic-intelligence-with-top-ai-companies-officials-say/)**

The CIA is sharing top-secret intelligence gathered overseas with leading U.S. AI companies, a significant shift in practice meant to help domestic firms maintain their lead over China.

The Washington Post • 28m ago

---

---

## HackerNews: "ai"

**[Ask HN: Is AI "Skill" Irrelevant?](https://news.ycombinator.com/item?id=50796504)**

⬆️ 480 • 💬 432 • 1d ago

---

**[NSA weighing restrictions on AI-powered cryptography work](https://news.ycombinator.com/item?id=50787397)**

⬆️ 478 • 💬 499 • 2d ago • [reuters.com](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/)

---

**[State of AI, 2026](https://news.ycombinator.com/item?id=50810899)**

A study of 3.1 quadrillion tokens

⬆️ 312 • 💬 114 • 9h ago • [OpenRouter](https://openrouter.ai/state-of-ai/2026)

---

**[What AI math is like: a look into the sub-n-log-n multiplication algorithm](https://news.ycombinator.com/item?id=50792109)**

⬆️ 262 • 💬 106 • 1d ago • [vitalik.eth.limo](https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html)

---

**[NYC Schools Shut Off AI Features in Google Search: 'We Are Taking a Stand'](https://news.ycombinator.com/item?id=50798847)**

⬆️ 118 • 💬 80 • 1d ago • [thecityreporter.nyc](https://www.thecityreporter.nyc/2026/12/07/google-classroom-public-schools-mamdani-kamar-samuels-technology/)

---

**[StudyBolt – Every AI study tool combined into one platform](https://news.ycombinator.com/item?id=50787683)**

Studybolt turns your study material into AI study tools like notes, flashcards, quizzes, practice tests, podcasts and more. Plus an essay grader, paraphraser, citation generator, summarizer, translator and other writing tools.

⬆️ 106 • 💬 0 • 2d ago • [Studybolt AI](https://studybolt.ai/)

---

**[AI circular financing, mapped: is there an AI bubble?](https://news.ycombinator.com/item?id=50802529)**

The world's biggest AI companies are financing each other in a circle. A live, sourced map of every deal, scored 74/100 on the Bubble Index.

⬆️ 58 • 💬 89 • 1d ago • [AI Circular Economy](https://ai-circular-economy.com/)

---

**[Time to Replace the Managers with AI?](https://news.ycombinator.com/item?id=50780803)**

An executive, not an assistant

⬆️ 54 • 💬 65 • 2d ago • [Open Executive](https://openexecutive.ai)

---

**[Why I worry about superhuman AI persuasion](https://news.ycombinator.com/item?id=50813038)**

AI manipulation and social influence is within the human range today, but could soon be superhuman, and may be key in many of the earliest routes to AI takeover.

⬆️ 47 • 💬 73 • 6h ago • [newsletter.forethought.org](https://newsletter.forethought.org/p/why-i-worry-about-superhuman-ai-persuasion)

---

**[Is Amazon's writing culture collapsing because of AI?](https://news.ycombinator.com/item?id=50801291)**

A former Amazon engineer sees signs that the ‘six-pager’ documents used to promote good decision making are increasingly AI-generated and AI-read, and warns it’s not a positive development.

⬆️ 44 • 💬 9 • 1d ago • [The Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-is-amazons-writing-culture-collapsing-because-of-ai/)

---

---

## YouTube Videos: "ai"

**[Anthropic investor expects human extinction &#39;in the next few years&#39;](https://www.youtube.com/watch?v=196oOAAfduM)**

CNN senior reporter Matt Egan reports on billionaire Anthropic investor Jaan Tallinn's stark warning about the future of humanity if ...

📺 CNN

👁️ 829K • 👍 4K • 💬 3K • ⏱️ 10:47 • 1d ago

---

**[Microsoft president issues stark warning on AI regulation](https://www.youtube.com/watch?v=nKqxf37JozM)**

ABC News' Elizabeth Schulze analyzes remarks by Microsoft's vice chair and president, Brad Smith, on the inherent challenges ...

📺 ABC News

👁️ 31K • 👍 164 • 💬 113 • ⏱️ 1:41 • 12h ago

---

**[OpenAI CEO on Where AI Takes Us Next](https://www.youtube.com/watch?v=oXqDllZfe5g)**

Are we ready for AI to compress 1000 years of invention into a year? Sam Altman says we're on the eve of the singularity, and the ...

📺 a16z

👁️ 558K • 💬 1K • ⏱️ 46:30 • 2d ago

---

**[The Wildest AI Film Trailer You&#39;ll See Today: Terminator Dragon (HappyWan)](https://www.youtube.com/watch?v=ELwBuZq2dbo)**

TERMINATOR: DRAGON is an alternate-timeline 1984 AI film trailer built with HappyWan — imagining the movie you never saw, ...

📺 Theoretically Media

👁️ 125K • 👍 4K • 💬 625 • ⏱️ 2:34 • 1d ago

---

**[Should We Force AI to Speak in Human Language?](https://www.youtube.com/watch?v=rxze7dFnM_0)**

Brad Smith, the president of Microsoft, has put out a stark warning about where we are headed in AI and the need to take ...

📺 Nicholas Thompson

👁️ 593 • 👍 23 • 💬 5 • ⏱️ 2:59 • 2h ago

---

**[Is nuclear the only way to save AI? ☢️ #ai #nuclear #tech](https://www.youtube.com/watch?v=4DUW_0CCQy4)**

AI is running out of power, so Big Tech is turning to nuclear energy, even Three Mile Island, the site of America's worst nuclear ...

📺 LarkyMotion

👁️ 493K • 👍 10K • 💬 389 • ⏱️ 1:13 • 1d ago

---

**[7 AI Predictions For 2027 (And Why You Can Stop Chasing Every Release)](https://www.youtube.com/watch?v=CbH_hTv5xfc)**

2027 AI predictions show the industry is fragmenting. Understanding the complex competitive landscape helps you avoid ...

📺 AI News & Strategy Daily | Nate B Jones

👁️ 55K • 👍 1K • 💬 126 • ⏱️ 18:56 • 11h ago

---

**[AI Is Now Doing Science While We Sleep](https://www.youtube.com/watch?v=NDj8QgQ2GiY)**

It's the middle of the night, and a robot arm in an empty lab picks up a glass bottle and starts an experiment. Why are scientists ...

📺 Afterhour Theory

👁️ 28K • 👍 1K • 💬 44 • ⏱️ 2:46 • 2d ago

---

**[Google Just Broke Math Again... (40x Bigger Than OpenAI&#39;s)](https://www.youtube.com/watch?v=4wyAFbGtCZ0)**

Google DeepMind's AI just turned almost 28000 research papers into Lean, code a computer checks line by line, with no human ...

📺 AI Revolution

👁️ 355K • 👍 4K • 💬 389 • ⏱️ 15:50 • 2d ago

---

**[Should We Be Worried About AI Reading Our Minds?  #ai #research #science](https://www.youtube.com/watch?v=WDbXXGOeQu0)**

Source: https://ruxytrace.com/research/thought-transfer/

📺 Better Stack

👁️ 12K • 👍 828 • 💬 36 • ⏱️ 2:59 • 14h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 155,467 • ❤️ 7,024 • 19h ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 17,046,819 • ❤️ 2,723 • 1d ago

---

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 31,798 • ❤️ 2,743 • 4d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 4,287,411 • ❤️ 1,713 • 9h ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 951,905 • ❤️ 1,067 • 16h ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 30,993 • ❤️ 2,835 • 7d ago

---

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 382,728 • ❤️ 4,145 • 8d ago

---

**[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)**

*Cohere Labs*

`automatic-speech-recognition` `2.1B`

⬇️ 3,334 • ❤️ 481 • 1d ago

---

**[MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)**

*OpenBMB*

`text-generation` `15.0B`

⬇️ 22,164 • ❤️ 1,049 • 5d ago

---

**[medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)**

*Google*

`any-to-any` `8.0B`

⬇️ 6,873 • ❤️ 497 • 5d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 111 • 💬 7 • ⭐ 7,927 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 159 • 💬 3 • ⭐ 724 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 18 • 💬 2 • ⭐ 397 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 14 • 💬 2 • ⭐ 1,658 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

**[The Other Half of the Memory Wall: Serving 35B MoEs from SSD with Trained Routing Prediction](https://huggingface.co/papers/2609.18063)**

*Yu Lin, Yiming Wang, Runyuan Cai et al. (5 authors)*

🏢 Edge0

Edge0 enables efficient mixture-of-experts inference on consumer hardware by predicting expert routing ahead of time and using recovery adapters to maintain quality with minimal active memory.

▲ 39 • 💬 9 • ⭐ 11,782 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2609.18063) • [💻 code](https://github.com/Edge0-AI/edge0)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 125,808 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 81 • 💬 5 • ⭐ 27,487 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 81 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing](https://huggingface.co/papers/2612.04209)**

*Cheng Cui, Zhichao Liu, Yubo Zhang et al. (13 authors)*

🏢 PaddlePaddle

PaddleOCR-VL-1.8 keeps the two-stage design and the 0.9B recognition model of the PaddleOCR-VL series and targets the errors that remain: layout mistakes on photographed and deformed pages, and long-tail content the recognizer rarely sees. Its new layout model, PP-DocLayoutV4, predicts quadrilateral boxes, estimates page geometry for rectification and orders elements by jointly modeling successor and precedence relations. The recognition data are rebuilt around rare characters, ethnic-minority scripts, complex tables and formulas through decontaminated mining, consensus labeling, targeted synthesis and error-driven iteration. PaddleOCR-VL-1.8 scores 97.44 on OmniDocBench v1.6, 94.67 on Real5-OmniDocBench, 91.02 on the 17-language MDPBench and 91.18 on Wild-OmniDocBench, the highest among the specialized OCR models and general-purpose multimodal models we evaluate. It also ranks first on in-house tests of tables, ancient books, rare characters, text lines and text detection, reaches 0.868 (1-CER) on CMLOCRBench, eight Chinese ethnic-minority languages (strongest baseline 0.703), and parses 4.34 pages per second on a single A100 GPU, the fastest among the systems we time.

▲ 17 • 💬 8 • ⭐ 94,021 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.04209) • [💻 code](https://github.com/PaddlePaddle/PaddleOCR) • [🔗 project](https://www.paddleocr.com)

---

**[OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents](https://huggingface.co/papers/2407.16741)**

*Xingyao Wang, Boxuan Li, Yufan Song et al. (24 authors)*

OpenDevin is a platform for developing AI agents that interact with the world by writing code, using command lines, and browsing the web, with support for multiple agents and evaluation benchmarks.

▲ 89 • 💬 7 • ⭐ 95,169 • 28mo ago

[🎓 arXiv](https://arxiv.org/abs/2407.16741) • [💻 code](https://github.com/opendevin/opendevin)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 14.0k • 🔱 1.2k • 3h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 6.7k • 🔱 991 • 6h ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `ai-agent` `desktop-app` `local-ai` `local-llm`

⭐ 6.4k • 🔱 574 • 2h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 6.3k • 🔱 954 • 5m ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 5.2k • 🔱 647 • 11h ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office is now part of MRNote → github.com/mrnote-ai/MRNote. The open-source editors closest to Microsoft Office (documents, spreadsheets, presentations, PDF, code) continue there with the MRNote AI workspace: notebooks, canvas, databases, calendar. Copilot edits real Word, Excel and PowerPoint files; MCP for Claude, ChatGPT, Codex.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.1k • 🔱 289 • 5h ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.4k • 🔱 424 • 13m ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 4.1k • 🔱 479 • 1d ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.6k • 🔱 415 • 4d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.3k • 🔱 418 • 1d ago

---

---

*Generated by PeekDeck - A glance is all you need*
