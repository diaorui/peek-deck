---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-14T16:06:50.468099+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- news
- videos
- social
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 14, 2026 16:06 UTC):** Top headline: "‘Project Vellum’: Inside Meta’s effort to train AI on millions of books — without paying the authors" (Politico).

**Last Updated:** December 14, 2026 at 16:06 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 27d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 27d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

27d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

27d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 28d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

27d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

27d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

28d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

27d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 27d ago

---

---

## Google News: "ai"

**[‘Project Vellum’: Inside Meta’s effort to train AI on millions of books — without paying the authors](https://www.politico.com/news/2026/12/14/project-vellum-inside-metas-effort-train-ai-on-millions-of-books-without-paying-the-authors)**

Politico • 6h ago

---

**[Companies Got Workers to Use AI. Now They’re Wondering Where the Return Is.](https://www.wsj.com/tech/ai/ai-adoption-workplace-productivity-15390dbb)**

WSJ • 14h ago

---

**[Questions in the Form of Answers](https://www.theringer.com/2026/12/14/tech/ai-riemann-hypothesis-math-anthropic-openai)**

What’s really at stake in AI’s Year of Big Math?

The Ringer • 41m ago

---

**[Mar-a-Lago G20 summit talks expected to touch on AI and war in Ukraine](https://www.pbs.org/newshour/world/mar-a-lago-g20-summit-talks-expected-to-touch-on-ai-and-war-in-ukraine)**

PBS • 10m ago

---

**[Chilling new PSAs feature real conversations kids have had with AI chatbots](https://www.yahoo.com/news/us/article/chilling-new-psas-feature-real-conversations-kids-have-had-with-ai-chatbots-152417139.html)**

The ads are part of a campaign from the Child First Policy Center, a parent-led advocacy organization pushing for stricter rules around AI and children.

Yahoo • 42m ago

---

**[With A.I. Career Anxiety, Gen Z Has ‘FOBO’](https://www.nytimes.com/2026/12/14/style/gen-z-fobo-career-anxiety-ai.html)**

The New York Times • 6h ago

---

**[ASML, a company crucial to Nvidia's AI chips, is caught in an export controls dispute heading to Trump’s G20](https://www.cnbc.com/2026/12/14/asml-match-act-g20-nvidia.html)**

Dutch Prime Minister Rob Jetten plans to press Donald Trump at the G20 in Miami over proposed U.S. curbs that would impact ASML’s China sales.

CNBC • 1h ago

---

**[9 takeaways from Anthropic CEO Dario Amodei's 60 Minutes interview: AI promise, risk, and what some tech firms get wrong](https://www.cbsnews.com/news/9-takeaways-anthropic-ceo-dario-amodeis-60-minutes-interview/)**

Anthropic CEO Dario Amodei spoke with 60 Minutes about the risks and benefits of AI, his meeting at the White House and why the industry needs to develop an "ethos of deep concern about safety."

CBS News • 15h ago

---

**[Anthropic boss says 'we don't know how' AI models work](https://www.bbc.com/news/articles/cr0qjxl5dkwdo)**

"It's a little bit more like growing a plant than it is like designing a bridge," Amodei told the BBC's US news partner CBS.

BBC • 11h ago

---

**[Anthropic CEO: We're Not Sure How AI Models Work](https://www.newser.com/story/401620/anthropic-ceo-were-not-sure-how-ai-models-work.html)**

But Dario Amodei puts the odds of tech killing all human at 'much lower' than 10%

Newser • 1h ago

---

---

## HackerNews: "ai"

**[Search smuggling: AI rigs its research to prove its point](https://news.ycombinator.com/item?id=50863065)**

When the answer actually requires collecting and analyzing data, more than half of runs quietly filter the data before you see it.

⬆️ 779 • 💬 217 • 2d ago • [danshapiro.com](https://www.danshapiro.com/blog/2026/12/search-smuggling/)

---

**[AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://news.ycombinator.com/item?id=50869724)**

⬆️ 677 • 💬 225 • 1d ago • [mlq.ai](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/)

---

**[Young viewers are losing interest in AI-made content](https://news.ycombinator.com/item?id=50883914)**

A study finds Gen Alpha and Gen Z don’t want to see AI-generated film or TV, and it's only gotten more pronounced over the past year.

⬆️ 554 • 💬 708 • 14h ago • [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/)

---

**[AI is writing the equivalent of the public internet every 15 days](https://news.ycombinator.com/item?id=50879862)**

We estimate that LLMs generated an indexed public web’s worth of output tokens every 15 days in 2026, and about 1.7x as many output tokens this year as humans have written across all digital sources. This paper explains the methodology.

⬆️ 427 • 💬 283 • 21h ago • [SID AI](https://www.sid.ai/research/llm-output-vs-human-text)

---

**[Show HN: Fixing IKEA's locked air monitor by writing to its sensor's I²C bus](https://news.ycombinator.com/item?id=50868134)**

IKEA ALPSTUGA air quality sensor: settable temperature offset and all values over Wi-Fi via ESPHome, with a XIAO ESP32-C3 on the SEN63C I²C bus - tuct/alpstuga-esphome

⬆️ 132 • 💬 50 • 1d ago • [GitHub](https://github.com/tuct/alpstuga-esphome)

---

**[Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747)**

⬆️ 119 • 💬 147 • 1h ago

---

**[AI Hulud: A Live Malicious Campaign Targeting AI Agents Is Spreading](https://news.ycombinator.com/item?id=50879674)**

AI Hulud is a new variant of the Shai-Hulud worm, and it targets the AI agent instead of the developer. The worm plants files in repositories that Claude, Gemini and Cursor read the moment the folder is opened: a session-start hook, an always-on Cursor rule and a folder-open task. All of them trigger the same loader, which executes malware. 385 repositories across about 50 hijacked accounts are affected so far, and the worm is still spreading.

⬆️ 104 • 💬 72 • 21h ago • [air.security](https://www.air.security/blog-posts/ai-hulud)

---

**[Show HN: AI Era: an open timeline of artificial intelligence since 1700](https://news.ycombinator.com/item?id=50861666)**

An open timeline of how artificial intelligence developed since 1700 and what it changed, field by field. Every event cites its sources.

⬆️ 100 • 💬 42 • 2d ago • [AI Era](https://eraofai.org/)

---

**[AI is about to bestow income inequality we've never seen before](https://news.ycombinator.com/item?id=50860283)**

It’s becoming apparent that the distribution of income in the AI era will be shaped in a battle of workers v machines

⬆️ 70 • 💬 41 • 2d ago • [the Guardian](https://www.theguardian.com/technology/2026/dec/11/ai-income-inequality-economy)

---

**[AI has cracked Russia's doomsday radio, the most famous numbers station](https://news.ycombinator.com/item?id=50869673)**

Russia's doomsday radio, cracked with open sources: a 1986 Soviet manual, code tables in Russian municipal records and 3,759 logged messages.

⬆️ 59 • 💬 21 • 1d ago • [100toolkit.com](https://100toolkit.com/blog/uvb-76/)

---

---

## YouTube Videos: "ai"

**[The latest wave of AI-driven critical outages is absolutely insane](https://www.youtube.com/watch?v=UyfEIqx_KLc)**

elcome to the Tom Bilyeu Show Live. Only Superchats over a threshold of 19.99 will be read… Sign up for my AI Masterclass: ...

📺 Tom Bilyeu

👁️ 9K • 👍 375 • 2d ago

---

**[&#39;PERFECT STORM&#39;: Grave warnings issued on AI developments](https://www.youtube.com/watch?v=tD6pem0fkf8)**

Microsoft President and Vice Chair Brad Smith joins 'The Sunday Briefing' to discuss AI safety. #foxnews #usnews #cybersecurity ...

📺 Fox News

👁️ 31K • 👍 370 • 💬 168 • ⏱️ 7:54 • 9h ago

---

**[MIT Just Discovered How AI Actually Ends](https://www.youtube.com/watch?v=kQNJqIlaAUc)**

Why is AI going to kill us all? Interested in supporting the channel? Become a channel member!

📺 Dylan John

👁️ 200K • 👍 3K • 💬 491 • ⏱️ 16:57 • 1d ago

---

**[Anyone Can Run Local AI. Here&#39;s How to Actually Train One.](https://www.youtube.com/watch?v=lSitAYbkvHk)**

Learn how to train your own AI model, from the basic ideas to a real training run on a laptop. No experience needed, every term is ...

📺 Bart Explains Local AI

👁️ 35K • 👍 483 • 💬 37 • ⏱️ 23:44 • 1d ago

---

**[GPT-6.3 Just Changed What AI Can Do](https://www.youtube.com/watch?v=ybkDwSREx3E)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Listen on Spotify: ...

📺 TheAIGRID

👁️ 233K • 👍 3K • 💬 284 • ⏱️ 30:45 • 2d ago

---

**[Asking Dumb Questions To The Most Realistic AI](https://www.youtube.com/watch?v=ePfca1Hdvzo)**

It's never telling another joke   Subscribe! WE ARE ABOUT TO HIT 60K. YA'LL ARE GOATED. The growth is genuinely ...

📺 Cam Whitt

👁️ 37K • 👍 1K • 💬 144 • ⏱️ 7:02 • 14h ago

---

**[‘Cataclysmic’ impact of AI could be in weeks, months, Top Dem warns after new wave of cyberattacks](https://www.youtube.com/watch?v=46j3jbAnIWU)**

This past week, government payroll and unemployment insurance systems were attacked in more than a dozen states, potentially ...

📺 MS NOW

👁️ 161K • 👍 981 • 💬 383 • ⏱️ 9:39 • 23h ago

---

**[We are close to the point of no return: AI expert](https://www.youtube.com/watch?v=RK16wu6RoLk)**

In a recent interview, Anthropic CEO Dario Amodei said he doesn't think tech leaders like Facebook's Mark Zuckerberg and ...

📺 CNN

👁️ 716K • 👍 3K • 💬 2K • ⏱️ 9:04 • 2d ago

---

**[OpenAI&#39;s AI Just Created Math That Humans Can&#39;t Understand... And It WORKS](https://www.youtube.com/watch?v=lHpkLmgezHo)**

OpenAI just posted 12 new math papers from an unreleased internal model, claiming proofs of Schanuel's conjecture, the abc ...

📺 AI Revolution

👁️ 90K • 👍 1K • 💬 123 • ⏱️ 20:26 • 16h ago

---

**[‘A meltdown is coming’: Joe calls for AI companies to slow down](https://www.youtube.com/watch?v=jFybP4ieC_8)**

Joe tells the panel that “obviously, a meltdown is coming” when it comes to AI, calling for companies like Anthropic and OpenAI to ...

📺 MS NOW

👁️ 284 • 👍 12 • 💬 10 • ⏱️ 1:00 • 19m ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 313,071 • ❤️ 9,469 • 6d ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 0 • ❤️ 1,322 • 1h ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 30,442,817 • ❤️ 3,813 • 5d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 11,152,849 • ❤️ 3,541 • 7h ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 4,500,767 • ❤️ 2,128 • 6d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 7,358 • ❤️ 1,055 • 4d ago

---

**[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)**

*Cohere Labs*

`automatic-speech-recognition` `2.1B`

⬇️ 29,947 • ❤️ 996 • 16h ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 12,974 • ❤️ 1,478 • 3d ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 5,367 • ❤️ 671 • 2d ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 352,488 • ❤️ 858 • 4d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 78 • 💬 6 • ⭐ 3,142 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 118 • 💬 7 • ⭐ 11,622 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 197 • 💬 3 • ⭐ 1,663 • 11d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 0 • 💬 0 • ⭐ 1,221 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 82 • 💬 5 • ⭐ 28,672 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 26 • 💬 3 • ⭐ 1,176 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 49,206 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,312 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 15 • 💬 2 • ⭐ 2,143 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

**[TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://huggingface.co/papers/2610.22732)**

*Aaron J. Li, Weijia Xu, Chandan Singh et al. (11 authors)*

🏢 Microsoft Research

TokenEconomizer reduces recurring token costs of coding agents across sequential real-world tasks by pruning irrelevant tools, injecting micro-skills, and interrupting failure loops.

▲ 22 • 💬 2 • ⭐ 9,102 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.22732) • [💻 code](https://github.com/microsoft/TokenEconomizer) • [🔗 project](https://tokeneconomizer.github.io/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 25.7k • 🔱 2.0k • 51m ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 8.0k • 🔱 1.2k • 3h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 6.9k • 🔱 1.0k • 5m ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 6.6k • 🔱 675 • 7h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on GitHub Actions. They report broken flows, translation, layout and accessibility bugs.

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 4.5k • 🔱 532 • 6h ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 3.7k • 🔱 4.7k • 3d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.4k • 🔱 430 • 8h ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 2.9k • 🔱 371 • 1d ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 2.9k • 🔱 252 • 1d ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 2.8k • 🔱 343 • 3d ago

---

---

*Generated by PeekDeck - A glance is all you need*
