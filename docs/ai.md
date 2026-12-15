---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-15T12:55:44.829738+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- news
- repositories
- videos
- social
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 15, 2026 12:55 UTC):** Top headline: "Oracle Sits on an AI Knife-Edge" (WSJ).

**Last Updated:** December 15, 2026 at 12:55 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 28d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 28d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

28d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

28d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 28d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

28d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

28d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

29d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

28d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 28d ago

---

---

## Google News: "ai"

**[Oracle Sits on an AI Knife-Edge](https://www.wsj.com/finance/oracle-sits-on-an-ai-knife-edge-26cf1fbc)**

WSJ • 2h ago

---

**[Oracle's free cash flow sinks, as cloud sales rise](https://www.axios.com/2026/12/15/oracle-ai-cash-cloud)**

Axios • 39m ago

---

**[Breakfast News: Why AI Giants Still Need Oracle](https://www.fool.com/investing/breakfast-news/2026/12/15/breakfast-news/)**

Oracle benefits from AI demand, Cloudflare targets long-term AI agreements, and more…

The Motley Fool • 25m ago

---

**[The need for AI guardrails brings some early consensus among world leaders at the G20 summit](https://apnews.com/article/g20-ai-stubb-warning-16f0bec01ed72b81d1e79657cd195fb4)**

AP News • 17h ago

---

**[Trump will press G20 leaders for more energy production and make a brighter pitch for AI](https://apnews.com/article/trump-g20-energy-production-ai-352bf4ae9f84a5f7ffdd1d71f727cd84)**

AP News • 4h ago

---

**[Dangerous AI incident could be weeks away, warns PM](https://www.bbc.com/news/articles/cm0ev0nq0e40o)**

Andy Burnham made the comments after meeting AI bosses on the sidelines of the G20 summit in Miami.

BBC • 2h ago

---

**[UK’s CMA orders WhatsApp to allow other AI agents after it blocked Instinct](https://techcrunch.com/2026/12/15/uks-cma-orders-whatsapp-to-allow-other-ai-agents-after-it-blocked-instinct/)**

CMA said that Meta has to allow rival agents on WhatsApp while its investigation continues

TechCrunch • 13m ago

---

**[Global Crime Syndicates Are Hunting Down Millions in AI and Crypto Gear](https://www.bloomberg.com/news/features/2026-12-15/us-cargo-theft-surges-as-crime-rings-target-ai-chips-and-crypto-gear)**

Bloomberg.com • 25m ago

---

**[Trump's cyber chief pick invested in Anthropic after helping Pentagon blacklist AI giant](https://www.cnbc.com/2026/12/15/trump-kirsten-davies-anthropic-stock-pentagon-ban.html)**

The Trump administration’s fight with Anthropic escalated after Pete Hegseth blacklisted the AI company over restrictions on military use of its technology.

CNBC • 1h ago

---

**[Opinion | I Enrolled an A.I. Agent in College. It Just Graduated.](https://www.nytimes.com/interactive/2026/12/14/opinion/ai-college-education.html)**

The New York Times • 1d ago

---

---

## HackerNews: "ai"

**[AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://news.ycombinator.com/item?id=50869724)**

⬆️ 701 • 💬 260 • 2d ago • [mlq.ai](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/)

---

**[Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747)**

⬆️ 635 • 💬 718 • 22h ago

---

**[Young viewers are losing interest in AI-made content](https://news.ycombinator.com/item?id=50883914)**

A study finds Gen Alpha and Gen Z don’t want to see AI-generated film or TV, and it's only gotten more pronounced over the past year.

⬆️ 578 • 💬 803 • 1d ago • [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/)

---

**[AI is writing the equivalent of the public internet every 15 days](https://news.ycombinator.com/item?id=50879862)**

We estimate that LLMs generated an indexed public web’s worth of output tokens every 15 days in 2026, and about 1.7x as many output tokens this year as humans have written across all digital sources. This paper explains the methodology.

⬆️ 448 • 💬 293 • 1d ago • [SID AI](https://www.sid.ai/research/llm-output-vs-human-text)

---

**[Wait till AI turns its attention to papers in the humanities and social sciences](https://news.ycombinator.com/item?id=50894420)**

Uncovering bogus science papers is just the beginning. Wait till AI turns its attention to papers in the humanities and social sciences. The only thing that has protected them so far is that no one reads them. That is about to change.

⬆️ 220 • 💬 303 • 18h ago • [X (formerly Twitter)](https://twitter.com/paulg/status/2132515722815316160)

---

**[Show HN: Fixing IKEA's locked air monitor by writing to its sensor's I²C bus](https://news.ycombinator.com/item?id=50868134)**

IKEA ALPSTUGA air quality sensor: settable temperature offset and all values over Wi-Fi via ESPHome, with a XIAO ESP32-C3 on the SEN63C I²C bus - tuct/alpstuga-esphome

⬆️ 134 • 💬 51 • 2d ago • [GitHub](https://github.com/tuct/alpstuga-esphome)

---

**[AI Hulud: A Live Malicious Campaign Targeting AI Agents Is Spreading](https://news.ycombinator.com/item?id=50879674)**

AI Hulud is a new variant of the Shai-Hulud worm, and it targets the AI agent instead of the developer. The worm plants files in repositories that Claude, Gemini and Cursor read the moment the folder is opened: a session-start hook, an always-on Cursor rule and a folder-open task. All of them trigger the same loader, which executes malware. 385 repositories across about 50 hijacked accounts are affected so far, and the worm is still spreading.

⬆️ 107 • 💬 75 • 1d ago • [air.security](https://www.air.security/blog-posts/ai-hulud)

---

**[How AI is impacting Math 55 at Harvard](https://news.ycombinator.com/item?id=50886353)**

⬆️ 96 • 💬 106 • 1d ago • [wsj.com](https://www.wsj.com/tech/ai/harvard-math-class-ai-future-34aa87fa)

---

**[Brazil's Nubank will provide an MCP server for AI agents](https://news.ycombinator.com/item?id=50899739)**

Conecte sua IA ao Nubank para pagar e organizar suas finanças, com a segurança e autonomia de sempre.

⬆️ 74 • 💬 34 • 11h ago • [nu-mcp.nubank.com.br](https://nu-mcp.nubank.com.br/?lang=en)

---

**[Radio ga ga replaces screens with analog dials and e-ink display for AI audio](https://news.ycombinator.com/item?id=50888828)**

radio ga ga reconfigures agentic AI as a shared domestic appliance rather than a personal screen-based device.

⬆️ 72 • 💬 48 • 1d ago • [designboom | architecture & design magazine](https://www.designboom.com/technology/radio-ga-ga-smartphone-screens-analog-dials-e-ink-display-ai-audio/)

---

---

## YouTube Videos: "ai"

**[Ex-Anthropic worker warns of full AI RSI in 2027 if we don&#39;t slow down](https://www.youtube.com/watch?v=H3OoUSSEFDs)**

Former Anthropic researcher Jacob Coxon, who resigned in September over AI safety concerns, responds to CEO Dario Amodei ...

📺 CNN

👁️ 228K • 👍 1K • 💬 691 • ⏱️ 19:17 • 14h ago

---

**[Analysts react to Anthropic CEO&#39;s stunning admission about AI models](https://www.youtube.com/watch?v=5jdXarX2ClY)**

CNN Senior National Security Analyst Juliette Kayyem weighs in on Anthropic CEO Dario Amodei's 60 Minutes interview. Amodei ...

📺 CNN

👁️ 259K • 👍 1K • 💬 781 • ⏱️ 16:51 • 19h ago

---

**[AI Scientist Grills Claude AI Over Superintelligence And Extinction](https://www.youtube.com/watch?v=4U1aaTW8rzE)**

Full conversation: https://youtu.be/QJu1oiOAlzw BECOME A SPONSOR: Email: will@decodedgenius.com He has spent his career ...

📺 Decoded Genius Clips

👁️ 413K • 👍 4K • 💬 564 • ⏱️ 10:19 • 22h ago

---

**[When Employees Turn AI Against the Company](https://www.youtube.com/watch?v=dX2Tk0NDMuE)**

Early in 2026, executives at Danish energy-tech startup Float discovered one of their employees was using artificial intelligence to ...

📺 Bloomberg Originals

👁️ 150K • 👍 2K • 💬 75 • ⏱️ 13:54 • 12h ago

---

**[OpenAI Just Solved Computer Use (Skydive)](https://www.youtube.com/watch?v=XiEGjUuuzh8)**

ChatGPT Skydive: https://openai.com/index/meet-skydive/ OpenAI just released ChatGPT Skydive, and it lets ChatGPT use your ...

📺 Brock Mesarich | AI for Non Techies

👁️ 118K • 👍 1K • 💬 230 • ⏱️ 9:14 • 13h ago

---

**[&#39;PERFECT STORM&#39;: Grave warnings issued on AI developments](https://www.youtube.com/watch?v=tD6pem0fkf8)**

Microsoft President and Vice Chair Brad Smith joins 'The Sunday Briefing' to discuss AI safety. #foxnews #usnews #cybersecurity ...

📺 Fox News

👁️ 69K • 👍 520 • 💬 226 • ⏱️ 7:54 • 1d ago

---

**[OpenAI Skydive Just Changed AI Forever](https://www.youtube.com/watch?v=HsvhH4tyEyQ)**

Follow me on X for daily AI tests and builds: https://x.com/mattjohnston_ai (@mattjohnston_ai) OpenAI Skydive is here: ...

📺 Matt Johnston | AI Engineer

👁️ 7K • 👍 27 • 💬 8 • ⏱️ 20:43 • 13h ago

---

**[Reid Hoffman on How AI Will Reach the Rest of the Economy](https://www.youtube.com/watch?v=-UcrbIE1Mu0)**

AI is making coding, experimentation, and company building dramatically cheaper, but Reid Hoffman argues that the ...

📺 a16z

👁️ 40K • 💬 63 • ⏱️ 59:50 • 21h ago

---

**[My AI gave Emma two minutes to tell the world anything](https://www.youtube.com/watch?v=-4G4Qea58NA)**

My AI gave Emma two minutes, no questions, to tell the world whatever she wanted. She is built for back and forth, and it shows.

📺 n0tb0t

👁️ 41K • 👍 795 • 💬 78 • ⏱️ 2:59 • 2d ago

---

**[Dario Amodei on the peril of AI #shorts](https://www.youtube.com/watch?v=kyMPTnG22Y4)**

darioamodei #tech #ai #artificialintelligence "60 Minutes" is the most successful television broadcast in history. Offering ...

📺 60 Minutes

👁️ 62K • 👍 918 • 💬 131 • ⏱️ 2:14 • 1d ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 22,018 • ❤️ 2,561 • 21h ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 331,870 • ❤️ 9,773 • 7d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 12,116,254 • ❤️ 3,728 • 18h ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 4,766,974 • ❤️ 2,219 • 7d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 31,858,394 • ❤️ 3,936 • 6d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 7,989 • ❤️ 1,153 • 5d ago

---

**[ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)**

*ACE Music*

`text-to-audio`

⬇️ 6,745 • ❤️ 791 • 3d ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 14,787 • ❤️ 1,546 • 4d ago

---

**[Ideogram-4.6-dev-Comfy](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)**

*Ideogram*

`image-to-image`

⬇️ 384,341 • ❤️ 982 • 5d ago

---

**[Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)**

*UkisAI*

`image-text-to-text` `56.8B`

⬇️ 4,050 • ❤️ 527 • 3d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 120 • 💬 7 • ⭐ 11,837 • 14d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 84 • 💬 6 • ⭐ 3,285 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[OTel: Building Domain-Specialized Telecom LLM Foundations for Intelligent Networks](https://huggingface.co/papers/2608.15436)**

*Farbod Tavakkoli, Roderic Paulk, Jorden Terrazas et al. (12 authors)*

🏢 AT&T

Open Telco provides open datasets and trained models for telecom AI tasks, improving retrieval, reranking, and language model performance.

▲ 0 • 💬 0 • ⭐ 1,511 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2608.15436) • [💻 code](https://github.com/farbodtavakkoli/OTel) • [🔗 project](https://huggingface.co/farbodtavakkoli)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 83 • 💬 5 • ⭐ 28,928 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 198 • 💬 3 • ⭐ 1,721 • 12d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 27 • 💬 3 • ⭐ 1,324 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 66 • 💬 5 • ⭐ 49,292 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://huggingface.co/papers/2610.22732)**

*Aaron J. Li, Weijia Xu, Chandan Singh et al. (11 authors)*

🏢 Microsoft Research

TokenEconomizer reduces recurring token costs of coding agents across sequential real-world tasks by pruning irrelevant tools, injecting micro-skills, and interrupting failure loops.

▲ 24 • 💬 2 • ⭐ 9,237 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.22732) • [💻 code](https://github.com/microsoft/TokenEconomizer) • [🔗 project](https://tokeneconomizer.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,354 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 83 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 27.5k • 🔱 2.1k • 21h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 8.4k • 🔱 1.3k • 5h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.0k • 🔱 1.0k • 4m ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 6.9k • 🔱 705 • 1d ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on GitHub Actions. They report broken flows, translation, layout and accessibility bugs.

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 4.7k • 🔱 557 • 1d ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 3.9k • 🔱 4.8k • 4d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat — Free open-source 3D/2D desktop typing cat pet & AI companion (Bongo Cat alternative, Rust/Tauri, Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.4k • 🔱 435 • 4h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.1k • 🔱 253 • 2d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 3.0k • 🔱 379 • 20h ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 2.9k • 🔱 351 • 4d ago

---

---

*Generated by PeekDeck - A glance is all you need*
