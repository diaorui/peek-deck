---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-14T01:14:45.983260+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- social
- videos
- news
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 14, 2026 01:14 UTC):** Top headline: "Cyberattacks are ravaging the world. And AI is just getting started" (CNN).

**Last Updated:** December 14, 2026 at 01:14 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 26d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 27d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

26d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

27d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 27d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

26d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

26d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

27d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

26d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 26d ago

---

---

## Google News: "ai"

**[Cyberattacks are ravaging the world. And AI is just getting started](https://www.cnn.com/2026/12/13/tech/global-cyberattacks-ai-intl-hnk)**

A surge in cyberattacks recently has disrupted government services and crippled the operations of major corporations across the globe, prompting urgent calls for a new global body to combat the burgeoning threat, being supercharged by AI.

CNN • 19h ago

---

**[Anthropic CEO Amodei says AI technology is 'unpredictable' and industry leaders need to be deeply concerned](https://www.cnbc.com/2026/12/13/anthropic-dario-amodei-ai-safety.html)**

Anthropic CEO Dario Amodei said people in the chip and software industries, like Jensen Huang and Mark Zuckerberg, don't understand the nature of AI systems.

CNBC • 9h ago

---

**[AI giants urged to deliver cyber-attacks ‘solution’ as world leaders arrive for G20](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks)**

Tech CEOs seek to reassure global powers ahead of Miami summit, amid concern over AI-supercharged cyber-attacks

The Guardian • 23m ago

---

**[Albanese Meets AI Chiefs as Fallout From Cyberattacks Lingers](https://www.bloomberg.com/news/articles/2026-12-13/albanese-meets-ai-chiefs-as-fallout-from-cyberattacks-lingers)**

Bloomberg.com • 1h ago

---

**[Australian prime minister urges human control of AI amid wave of cyberattacks](https://www.reuters.com/world/asia-pacific/australian-prime-minister-urges-human-control-ai-amid-wave-cyberattacks-2026-12-13/)**

Reuters • 21m ago

---

**[Anthropic CEO Dario Amodei says AI extinction risk is "much lower" than 10%](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-says-ai-extinction-risk-is-much-lower-than-10-percent-60-minutes/)**

Dario Amodei tells "60 Minutes" correspondent Ross Douthat that any future AI models should have "very close to a 0% chance" of wiping out humanity.

CBS News • 1h ago

---

**[U.N. Outlines A.I.’s Potential for Child Harm in New Report](https://www.nytimes.com/2026/12/13/technology/un-ai-children.html)**

The New York Times • 1h ago

---

**[The One-Millisecond Test Designed to Keep Nvidia AI Chips Out of China](https://www.wsj.com/tech/the-one-millisecond-test-designed-to-keep-nvidia-ai-chips-out-of-china-e1d9080f)**

WSJ • 8h ago

---

**[Nvidia-backed Nscale signed $100 billion in AI deals. Now it’s scrambling for financing](https://www.cnbc.com/2026/12/11/the-tech-download-nscale-financing.html)**

Nscale paused construction at its flagship West Virginia AI campus as it seeks financing.

CNBC • 2d ago

---

**[Lawmakers Push a Novel High-Tech Fix to Keep Nvidia’s AI Chips Out of China](https://www.inc.com/kevin-haynes/lawmakers-push-a-novel-high-tech-fix-to-keep-nvidias-ai-chips-out-of-china/91450910)**

A bipartisan proposal would implement a 1-millisecond test to detect smuggled chips. Nvidia CEO Jensen Huang initially dismissed the idea, but the company now supports stronger tracking measures.

Inc.com • 41m ago

---

---

## HackerNews: "ai"

**[Is your son an open source AI hacker?](https://news.ycombinator.com/item?id=50848787)**

A fictional satirical homage to Adequacy.org’s 2001 article, reimagined for the open-weight AI era.

⬆️ 1161 • 💬 201 • 2d ago • [Trust Me Bro Certificate Authority](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html)

---

**[OpenFace – A permanent archive for open-source AI models](https://news.ycombinator.com/item?id=50850418)**

Censorship-resistant archival for open-source AI models and datasets. Deterministic BitTorrent v2 swarms, BEP-19 HTTP WebSeeds, zero-copy HF cache seeding, and drop-in HF_ENDPOINT compatibility.

⬆️ 1000 • 💬 183 • 2d ago • [OpenFace](https://openface.co/)

---

**[US govt and frontier AI labs plotting to kill off open-weight AI models?](https://news.ycombinator.com/item?id=50847856)**

Just came off a call. The situation is serious.

There are rumors that right now, in exactly this moment, the government and frontier AI labs are plotting to kill off open-weight AI models.

They likely do this for three main reasons:

1) More and more users are adopting powerful open-weight models…

⬆️ 980 • 💬 506 • 2d ago • [X (formerly Twitter)](https://twitter.com/franzbruckhoff/status/2130839147124519241)

---

**[Search smuggling: AI rigs its research to prove its point](https://news.ycombinator.com/item?id=50863065)**

When the answer actually requires collecting and analyzing data, more than half of runs quietly filter the data before you see it.

⬆️ 766 • 💬 212 • 1d ago • [danshapiro.com](https://www.danshapiro.com/blog/2026/12/search-smuggling/)

---

**[AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://news.ycombinator.com/item?id=50869724)**

⬆️ 400 • 💬 136 • 1d ago • [mlq.ai](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/)

---

**[Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831)**

⬆️ 366 • 💬 154 • 2d ago

---

**[AI is writing the equivalent of the public internet every 15 days](https://news.ycombinator.com/item?id=50879862)**

We estimate that LLMs generated an indexed public web’s worth of output tokens every 15 days in 2026, and about 1.7x as many output tokens this year as humans have written across all digital sources. This paper explains the methodology.

⬆️ 328 • 💬 228 • 6h ago • [SID AI](https://www.sid.ai/research/llm-output-vs-human-text)

---

**[How to make real pixel art games with AI](https://news.ycombinator.com/item?id=50849320)**

Lots of people love pixel art games, but when they make one with AI tools, it never looks quite right. It looks a little sloppy, and that usually comes down to a few core ideas of pixel art itself. This guide is a complete introduction to them: the grid, color, light, depth, motion and more. What each one is, how the industry does it well, which open-source libraries to learn from, and how to talk to your agent to get it right.

⬆️ 246 • 💬 166 • 2d ago • [Mopan](https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai)

---

**[Updating the alignment and AI R&D risk assessments from our August Risk Report](https://news.ycombinator.com/item?id=50850547)**

We’re publishing two updates to our August 2026 Risk Report, on catastrophic risk from misalignment and from automated AI research and development.

⬆️ 126 • 💬 110 • 2d ago • [anthropic.com](https://www.anthropic.com/news/risk-report-updates)

---

**[Show HN: Fixing IKEA's locked air monitor by writing to its sensor's I²C bus](https://news.ycombinator.com/item?id=50868134)**

IKEA ALPSTUGA air quality sensor: settable temperature offset and all values over Wi-Fi via ESPHome, with a XIAO ESP32-C3 on the SEN63C I²C bus - tuct/alpstuga-esphome

⬆️ 123 • 💬 47 • 1d ago • [GitHub](https://github.com/tuct/alpstuga-esphome)

---

---

## YouTube Videos: "ai"

**[GPT-6.3 Just Changed What AI Can Do](https://www.youtube.com/watch?v=ybkDwSREx3E)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Listen on Spotify: ...

📺 TheAIGRID

👁️ 200K • 👍 2K • 💬 270 • ⏱️ 30:45 • 1d ago

---

**[What AI Will Be Able to Do by the End of 2027](https://www.youtube.com/watch?v=aJ6pj3ogzSo)**

Full episode: https://www.youtube.com/watch?v=Em6tbhj9o6A Me on twitter: https://x.com/dwarkesh_sp.

📺 Dwarkesh Clips

👁️ 65K • 👍 500 • 💬 70 • ⏱️ 2:59 • 1d ago

---

**[AI games are getting scary good..](https://www.youtube.com/watch?v=AWvlNEwj2Tw)**

Asmongold's Twitch: https://www.twitch.tv/zackrawrr ▻ Asmongold's X: https://x.com/asmongold ▻ Asmongold's Kick: ...

📺 Asmongold TV  

👁️ 984K • 👍 29K • 💬 3K • ⏱️ 1:41:11 • 9h ago

---

**[‘Cataclysmic’ impact of AI could be in weeks, months, Top Dem warns after new wave of cyberattacks](https://www.youtube.com/watch?v=46j3jbAnIWU)**

This past week, government payroll and unemployment insurance systems were attacked in more than a dozen states, potentially ...

📺 MS NOW

👁️ 71K • 👍 582 • 💬 241 • ⏱️ 9:39 • 8h ago

---

**[Anthropic CEO on how AI models are developed #shorts](https://www.youtube.com/watch?v=ZBDkkph6X64)**

darioamodei #artificialintelligence #ai "60 Minutes" is the most successful television broadcast in history. Offering hard-hitting ...

📺 60 Minutes

👁️ 844 • 👍 27 • 💬 4 • ⏱️ 0:51 • 40m ago

---

**[MIT Just Discovered How AI Actually Ends](https://www.youtube.com/watch?v=kQNJqIlaAUc)**

Why is AI going to kill us all? Interested in supporting the channel? Become a channel member!

📺 Dylan John

👁️ 165K • 👍 2K • 💬 400 • ⏱️ 16:57 • 1d ago

---

**[Kevin O&#39;Leary: Americans must adjust to smaller homes, AI job disruption | Batya!](https://www.youtube.com/watch?v=GojjpOAPPsA)**

New EventInvestor Kevin O'Leary tells Batya Ungar-Sargon that higher mortgage rates are forcing Americans to rethink how much ...

📺 NewsNation

👁️ 7K • 👍 24 • 💬 20 • ⏱️ 8:15 • 16h ago

---

**[The A.I. Race Is About Who Will Win. Tom Friedman Just Returned From China With a Warning.](https://www.youtube.com/watch?v=9yPljxGiHas)**

The columnist Thomas L. Friedman recently returned from a nine-day trip to China — his first visit to the country in the age of ...

📺 New York Times Opinion

👁️ 286K • 👍 3K • 💬 492 • ⏱️ 7:31 • 2d ago

---

**[We are close to the point of no return: AI expert](https://www.youtube.com/watch?v=RK16wu6RoLk)**

In a recent interview, Anthropic CEO Dario Amodei said he doesn't think tech leaders like Facebook's Mark Zuckerberg and ...

📺 CNN

👁️ 686K • 👍 3K • 💬 2K • ⏱️ 9:04 • 2d ago

---

**[Because of AI: What People Changed in Their Own Lives](https://www.youtube.com/watch?v=jISpnfc1rBo)**

An economist says the markets do not believe the people who worry about AI. So what do those people do with their own money, ...

📺 Tomas Sakinis

👁️ 14K • 👍 196 • 💬 56 • ⏱️ 27:51 • 1d ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 290,818 • ❤️ 9,295 • 5d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 4,099,129 • ❤️ 2,086 • 5d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 28,462,711 • ❤️ 3,762 • 4d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 10,046,735 • ❤️ 3,463 • 2d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 6,432 • ❤️ 1,012 • 4d ago

---

**[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)**

*Cohere Labs*

`automatic-speech-recognition` `2.1B`

⬇️ 26,424 • ❤️ 971 • 1h ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 10,420 • ❤️ 1,372 • 2d ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 3,428 • ❤️ 605 • 1d ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 267,159 • ❤️ 823 • 4d ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 40,463 • ❤️ 3,251 • 12d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 71 • 💬 5 • ⭐ 3,073 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 119 • 💬 7 • ⭐ 11,161 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 208 • 💬 3 • ⭐ 1,602 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 0 • 💬 0 • ⭐ 1,153 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 82 • 💬 5 • ⭐ 28,506 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 26 • 💬 3 • ⭐ 1,086 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 15 • 💬 2 • ⭐ 2,123 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

**[TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://huggingface.co/papers/2610.22732)**

*Aaron J. Li, Weijia Xu, Chandan Singh et al. (11 authors)*

🏢 Microsoft Research

TokenEconomizer reduces recurring token costs of coding agents across sequential real-world tasks by pruning irrelevant tools, injecting micro-skills, and interrupting failure loops.

▲ 21 • 💬 2 • ⭐ 9,060 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.22732) • [💻 code](https://github.com/microsoft/TokenEconomizer) • [🔗 project](https://tokeneconomizer.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,263 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 49,021 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 23.5k • 🔱 1.8k • 12h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 7.5k • 🔱 1.1k • 29m ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 6.8k • 🔱 1.0k • 3h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 6.3k • 🔱 634 • 3d ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on GitHub Actions. They report broken flows, translation, layout and accessibility bugs.

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 4.5k • 🔱 522 • 2d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.3k • 🔱 427 • 22h ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 2.8k • 🔱 353 • 21h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 2.8k • 🔱 251 • 1d ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 2.7k • 🔱 328 • 3d ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 2.7k • 🔱 4.5k • 3d ago

---

---

*Generated by PeekDeck - A glance is all you need*
