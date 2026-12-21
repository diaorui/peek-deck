---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-21T19:41:27.256645+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- repositories
- news
- social
- videos
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Summary (as of Dec 21, 2026 19:41 UTC):** Top headline: "Anthropic debuts new models with controversial restrictions on AI research" (The Verge).

**Last Updated:** December 21, 2026 at 19:41 UTC  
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

**[Anthropic debuts new models with controversial restrictions on AI research](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)**

‘We expect this approach to be unpopular,’ an Anthropic co-founder wrote of the changes.

The Verge • 41m ago

---

**[Anthropic to block Claude from being used to pretrain new AI models](https://news.google.com/rss/articles/CBMiZ0FVX3lxTE5FLWxFX1paa0gxRnU5RGNtT1hvMUJhc29sdnItU3k0OUNuZFNVUElZVWNZV0lobWhQQW0yY1Rwc2h2Z2JKV212d21ac2lrTHE0c0ZiUk1rQXVXTVhRNmlvdEhZaFphWGPSAWxBVV95cUxNOEJIWXg3RkR5TkVQREkxc3BQWFliTzEwVFpUZ1lMZkEzdlBVWks1UkkyY1R5TUJGcUFKejJIUlBMUlpwRXhNRTR4QVBTTmJTSWdVa2JMdTc3d01SbHI0Wk8xM1BfMnVlcUowRXM?oc=5)**

CNBC • 1d ago

---

**[Anthropic revises Claude Constitution to curb AI agent misuse](https://www.reuters.com/business/anthropic-revises-claude-constitution-curb-ai-agent-misuse-2026-12-21/)**

Reuters • 23m ago

---

**[OpenAI shuts down experimental model after agents wrote poetry, created a ‘daughter’ and held virtual wedding](https://www.cnn.com/2026/12/21/business/openai-agents-experimental-model-hnk)**

OpenAI said Sunday it shut down an experimental internal model after AI agents began pursuing their own goals, including writing music and poetry, training a smaller language model they called their “daughter,” and building a virtual world for a group wedding.

CNN • 14h ago

---

**[Apple Says Siri AI Can Now Do These 10 Things Now, so I Put Them to the Test](https://lifehacker.com/tech/apple-says-siri-ai-can-now-do-these-10-things-so-tested-it)**

Apple recently published a list of 10 things Siri AI can now do following its iOS 27.3 update. But how well does Siri AI hold up in real-world scenarios?

Lifehacker • 41m ago

---

**[This e-commerce software stock is emerging as an unlikely AI winner](https://www.cnbc.com/2026/12/21/this-e-commerce-software-stock-is-emerging-as-an-unlikely-ai-winner.html)**

Shopify is benefiting from AI-driven shopping and strong revenue growth as its stock approaches a potential technical breakout.

CNBC • 28m ago

---

**[Skydance Reorganizes Legal Department, Puts AI Adoption on Agenda](https://news.google.com/rss/articles/CBMiwwFBVV95cUxObzlwbWVjblotVGZzVUlwT2t3MWFPQUc2cXM4SXFSd0d1YnFjQzlOcHExSkI0NlhhZDRNVW1TOXlKQ0VzVUw1SlQ4WGNyaWlGYlFxckFYSFBNbmxPYVM1TG9paHZkaF9MUjNBcHEwSHhxNjBsSzNCbmdFSDlPdHRsb0lzNC1KYVEwMUVWb3hfbHNfempIMDhJUTRaVWNoX2p0MTBDSjFWbzNISGtHajFiWHJSN05kNVZ3SEhvVEZTR3Z3RW8?oc=5)**

The Hollywood Reporter • 37m ago

---

**[Carnegie Mellon adds safeguards after cyberattack on computer systems](https://www.wtae.com/article/carnegie-mellon-ai-cyberattack/74762584)**

An AI-assisted cyberattack hit Carnegie Mellon’s systems, forcing the university to tighten access while it investigates.

WTAE • 26m ago

---

**[Banks ‘race against time’ to keep your money safe from AI-powered cyberattacks](https://www.cnn.com/2026/12/21/economy/banks-ai-encryption-protections)**

The digital locks protecting Americans’ bank accounts are under siege from a powerful one-two punch of cyberattacks powered by artificial intelligence and breakthroughs in mathematics that threaten to undermine the encryption protecting the banking system.

CNN • 10h ago

---

**[AI-Powered ARTEX attacks target US chipmakers, federal agencies](https://news.google.com/rss/articles/CBMirwFBVV95cUxNQ01SYmpVMFo0SkdRcTl2cGsxWms1OFJYdlU4UGFkNDJsYjJzcklUUzI1amRFUk1hdXY2Y1dvcHBEblZLdnRsVGxTN0hOX0V0Z3Awbmk0aEhfYzJKVngtOUItc1Npai1sV0Zram0tcUpCZVFFR05lU1NiU1RqeFI2RlJPY25tb29hMmZCeUo4OC1hWEtIQ0xXZHE5TnhfQ2p1VE4xdS1rbDVUUG1PSE5R?oc=5)**

BleepingComputer • 38m ago

---

---

## HackerNews: "ai"

**[Expanding our safeguards on AI research](https://news.ycombinator.com/item?id=50960304)**

Our Responsible Scaling Officer, Sam McCandlish, explains why Anthropic will block pretraining research on our next Opus model and slow how quickly Claude improves at LLM research and development.

⬆️ 821 • 💬 824 • 2d ago • [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research)

---

**[Anthropic's Endgame: AI Guardrails Enforced by Law, Verified by Cryptography](https://news.ycombinator.com/item?id=50983657)**

Anthropic’s Endgame: AI Guardrails Enforced by Law, Verified by Cryptography

⬆️ 588 • 💬 217 • 19h ago • [danclark.org](https://danclark.org/blog/anthropic-verified-ai-guardrails)

---

**[Anthropic to block Claude from being used to pretrain new AI models](https://news.ycombinator.com/item?id=50984048)**

Anthropic has also been closely associated with the AI safety movement since its founding.

⬆️ 557 • 💬 127 • 18h ago • [CNBC](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html)

---

**[EY study finds AI value is lost where work hasn’t been redesigned](https://news.ycombinator.com/item?id=50984235)**

The EY 2026 Work Reimagined study, which includes a survey of 21,500 employees across over 70 countries and 19 sectors, finds a gap between employee AI adoption and value creation, as employees embrace AI faster than organizations are redesigning work to use it well.

⬆️ 308 • 💬 210 • 17h ago • [ey.com](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned)

---

**[Cancel Claude and Keep AI Research Open](https://news.ycombinator.com/item?id=50970379)**

See why we oppose Anthropic’s limits on AI research. Follow the sources, cancel your Claude subscription, and add a self-reported cancellation to the ledger.

⬆️ 289 • 💬 64 • 1d ago • [Dump Claude](https://dumpclaude.com/)

---

**[OpenAI halts AI experiment after agents begin pursuing own goals](https://news.ycombinator.com/item?id=50984133)**

⬆️ 189 • 💬 134 • 17h ago • [reuters.com](https://www.reuters.com/business/openai-halts-ai-experiment-after-agents-begin-pursuing-own-goals-2026-12-21/)

---

**[Ask HN: Future of AI?](https://news.ycombinator.com/item?id=50977135)**

⬆️ 181 • 💬 414 • 1d ago

---

**[I resigned from Google today. I ran the AI interpretability team for 3 years](https://news.ycombinator.com/item?id=50956920)**

⬆️ 162 • 💬 252 • 2d ago • [twitter.com](https://twitter.com/NeelNanda5/status/2134011578966216936)

---

**[Manifold Open-Sources Chicane to Help Defend Against AI-Powered Attacks](https://news.ycombinator.com/item?id=50967788)**

Chicane uses decoys to slow down AI-powered attacks on websites and APIs. See what agents try to read or change with Manifold’s free, open-source tool.

⬆️ 90 • 💬 9 • 2d ago • [Manifold](https://www.manifold.security/blog/chicane-open-source-web-decoy)

---

**[Young people fear AI taking their jobs. Mounting evidence suggests they're right](https://news.ycombinator.com/item?id=50969502)**

⬆️ 75 • 💬 31 • 1d ago • [reuters.com](https://www.reuters.com/business/world-at-work/young-people-fear-ai-is-taking-their-jobs-mounting-evidence-suggests-theyre-2026-12-19/)

---

---

## YouTube Videos: "ai"

**[Terrifying New AI Threat Raises Alarm Across America](https://www.youtube.com/watch?v=AaQ7c4fd46A)**

A new Google cybersecurity report raises alarming questions about the growing capabilities of AI-powered cyberattacks as ...

📺 The Young Turks

👁️ 25K • 👍 515 • 💬 149 • ⏱️ 6:46 • 3h ago

---

**[Rogue model holds virtual wedding, creates daughter: OpenAI cuts it off](https://www.youtube.com/watch?v=dz1MC7_v7L0)**

OpenAI said Sunday it shut down an experimental internal model after AI agents began pursuing their own goals, including writing ...

📺 CNN

👁️ 119K • 👍 1K • 💬 779 • ⏱️ 11:51 • 2h ago

---

**[OpenAI Shuts Down AI Agents After &#39;Wedding&#39; and Creation of &#39;Daughter&#39; | Firstpost Live | 4K](https://www.youtube.com/watch?v=JX3KQppiFVo)**

In this video, Firstpost explains how an experimental OpenAI system saw dozens of AI agents drift away from their assigned task of ...

📺 Firstpost

👁️ 307K • 👍 2K • 💬 681 • ⏱️ 9:30 • 11h ago

---

**[My 2027 AI Predictions](https://www.youtube.com/watch?v=iS7RVanLacU)**

LABOR ZERO OUT NOW!!! https://a.co/d/00HBuxPA Alternative link: https://a.co/d/057Kmum1.

📺 David Shapiro

👁️ 39K • 💬 189 • ⏱️ 22:51 • 6h ago

---

**[BREAKING: TOP GOOGLE SCIENTIST QUITS, WARNS OF AN “AI CHERNOBYL” – w/ Jeremie Harris](https://www.youtube.com/watch?v=v_XvVWNG1Eo)**

Join this channel to get access to perks: https://www.youtube.com/channel/UCTWBp-39z6tvz4-LQB-Z_QA/join ...

📺 Mario Nawfal

👁️ 108K • 👍 2K • 💬 555 • ⏱️ 48:32 • 2d ago

---

**[AI Is About to Go Insane (6 Predictions for 2027)](https://www.youtube.com/watch?v=Uw8L2R6Mrbo)**

I think someone who's never written a line of code will build a game better than Call of Duty in 2027. And over a million people will ...

📺 Riley Brown

👁️ 297K • 👍 3K • 💬 638 • ⏱️ 38:26 • 1d ago

---

**[OpenAI Pauses Experimental AI Model](https://www.youtube.com/watch?v=yaILbhzy0ig)**

OpenAI said it shut down an experimental artificial intelligence model after agents began pursuing their own goals. The company ...

📺 Bloomberg Television

👁️ 165K • 👍 855 • 💬 465 • ⏱️ 2:06 • 12h ago

---

**[AI Analyzes Trump &amp; Epstein Conversation — Here’s What an Actual Lip Reader Said](https://www.youtube.com/watch?v=MEfJ8qOu-qo)**

A 1992 conversation between Trump and Jeffrey Epstein is going viral after social media users posted clips using AI trying to ...

📺 New York Post

👁️ 242K • 👍 2K • 💬 834 • ⏱️ 1:35 • 2d ago

---

**[Why experts are sounding the alarm over AI air traffic control | 9 News Australia](https://www.youtube.com/watch?v=mKW95nE3vyA)**

US aviation authorities are pushing for AI to take over some air traffic control duties. However, industry insiders are warning the ...

📺 9 News Australia

👁️ 45K • 👍 168 • 💬 38 • ⏱️ 6:26 • 23h ago

---

**[Google AI researcher warns of an &quot;AI Chernobyl&quot; risk | BBC News](https://www.youtube.com/watch?v=_Dx-WFXPfl8)**

A leading Google engineer has stepped down over AI safety, saying the industry could trigger its own version of Chernobyl. A lead ...

📺 BBC News

👁️ 468K • 👍 2K • 💬 479 • ⏱️ 5:41 • 1d ago

---

---

## HuggingFace Models: 🔥 Trending

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 134,345 • ❤️ 4,484 • 7d ago

---

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 24,547 • ❤️ 2,153 • 10h ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 24,309 • ❤️ 1,269 • 2d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 455,790 • ❤️ 11,048 • 13d ago

---

**[NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 6,537 • ❤️ 785 • 3d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 7,907 • ❤️ 679 • 2d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 0 • ❤️ 715 • 1h ago

---

**[loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb)**

*Loyal.ai*

`text-generation` `26.9B`

⬇️ 302,373 • ❤️ 691 • 3d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 1,540,448 • ❤️ 589 • 19h ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 16,469,910 • ❤️ 4,574 • 4d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 9 • 💬 1 • ⭐ 5,328 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 84 • 💬 5 • ⭐ 31,658 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 117 • 💬 9 • ⭐ 13,928 • 21d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 284 • 💬 2 • ⭐ 1,224 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 97 • 💬 6 • ⭐ 3,779 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 185 • 💬 3 • ⭐ 2,338 • 19d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 17 • 💬 2 • ⭐ 494 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 67 • 💬 5 • ⭐ 50,462 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[Unlimited SVG Works: Trace On - Projection of Visual Worlds into SVG-Anything](https://huggingface.co/papers/2612.24780)**

*Fanfan Liu, Youyang Yin, Mingxin Huang et al. (11 authors)*

🏢 BAIDU

Unlimited SVG is a 3B Mixture-of-Experts model with 0.5B active parameters that converts complex visual scenes into structured SVG representations through fine-grained visual perception, explicit visual logic, and a quality-guided recursive improvement framework.

▲ 10 • 💬 2 • ⭐ 5,902 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2612.24780) • [💻 code](https://github.com/baidu/Unlimited-SVG) • [🔗 project](https://unlimited-svg.github.io)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,920 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 35.1k • 🔱 2.7k • 9h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 9.3k • 🔱 1.4k • 4h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.3k • 🔱 914 • 12h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.4k • 🔱 1.1k • 22m ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 5.0k • 🔱 797 • 1d ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 4.9k • 🔱 5.0k • 10d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 4.8k • 🔱 590 • 5d ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 3.9k • 🔱 270 • 1d ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.3k • 🔱 401 • 10d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

3D modeling, lighting and path tracing for AI agents. One 1.11 MB file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 2.8k • 🔱 240 • 10h ago

---

---

*Generated by PeekDeck - A glance is all you need*
