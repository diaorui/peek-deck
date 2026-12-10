---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-10T22:02:21.369625+00:00'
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

**Summary (as of Dec 10, 2026 22:02 UTC):** Top headline: "Cyberattacks are affecting unemployment claims and government paychecks in multiple states" (AP News).

**Last Updated:** December 10, 2026 at 22:02 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 23d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 24d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

23d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

24d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 24d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

23d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

23d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

24d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

23d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 23d ago

---

---

## Google News: "ai"

**[Cyberattacks are affecting unemployment claims and government paychecks in multiple states](https://news.google.com/rss/articles/CBMisAFBVV95cUxNbU1uRFgtclhVam5GTUZqbXZFMWtNaWFBWVdLYm5FZ0RHcDdsczM3WERoeE5zcmVrbi14ckYzeGVYak9neWh6U29NLXItamExU2g3ZlM0RVRYN09XeUxkZGM1STktUEpWMk5tU0k1cDdpMG5jVENxTUpZRDhBS3FSck15NlVoRF94elBnNDFoUXdoMTlFUkprVFNBOWhZOUxWNmZSdV9HelVKZ3ZmR2I1Ug?oc=5)**

AP News • 29m ago

---

**[Online unemployment systems are offline in many states after apparent AI-involved attacks](https://www.cnn.com/2026/12/09/us/ai-attacks-us-unemployment-intl-hnk)**

Websites allowing people to access unemployment benefits have gone offline this week in several US states, and attacks using artificial intelligence are being blamed.

CNN • 18h ago

---

**[Suspected AI cyberattacks hit multiple state unemployment websites](https://www.cbsnews.com/news/outages-hit-multiple-state-unemployment-websites/)**

Maryland officials say a cybersecurity incident that hit the state's unemployment insurance system is widespread, affecting "multiple states across the country."

CBS News • 16h ago

---

**[The AI 'hackpocalypse' is coming for you - here's how to get ready](https://www.bbc.com/future/article/20261209-the-ai-hackpocalypse-is-coming-heres-how-to-get-ready)**

Keep cash, ditch passwords, trash your old router: AI is cracking open online security systems and it is getting worse. I asked security veterans how you can stay safe.

BBC • 12h ago

---

**[A.I. Photos Are Flooding Real Estate Listings. New York Has a Plan to Change That.](https://www.nytimes.com/2026/12/10/realestate/ai-photos-are-flooding-real-estate-listings-new-york-has-a-plan-to-change-that.html)**

The New York Times • 49m ago

---

**[Google engineer resigns over ‘reckless pace of AI development’](https://techcrunch.com/2026/12/10/google-engineer-resigns-over-reckless-pace-of-ai-development/)**

After 14 years at Google, engineer Jeff Klinger has publicly resigned over the firm's break with its stance on building AI weapons and its "reckless pace of AI development."

TechCrunch • 47m ago

---

**[Chinese hackers use AI to target 290 organizations in sweeping global campaign, CrowdStrike says](https://www.nbcnews.com/tech/security/chinese-hackers-use-ai-artex-290-organizations-sweeping-global-campai-rcna613896)**

The group, which CrowdStrike calls Vapor Panda, uses a tool called Artex that has quickly spread among hackers.

NBC News • 1h ago

---

**[The stock at the center of the AI collapse is cracking. Options traders are pouncing](https://www.cnbc.com/2026/12/10/the-stock-at-the-center-of-the-ai-collapse-is-cracking-options-traders-are-pouncing.html)**

CoreWeave and other neocloud stocks are falling. Options traders are piling in

CNBC • 2h ago

---

**[Sullivan: Four power-related stocks to play the next stage of the AI buildout](https://news.google.com/rss/articles/CBMihwFBVV95cUxOZ2U1cGpGel85clAzYjBmY3A3QkFOOEhVN0ZYdXhGOEtEZjFBUkpKUWtuc3JzX1R6TlhqVVVZeEU2Sm9UYy03aVQ0WE5uc2VUVUxsSUsxemRvV181ejFETTdJYVM2Yk9aTXBMVVdwYi13YVNpQnlXWEdMQjNHaDUzTTB6dlVmaGfSAYwBQVVfeXFMUHY1YllwUzlvaGJVZFNxeERFRzkzRDhGbUZqSHg2MmcwRUdKcG5OMjJ6TUp3bXQ5U0NESmVtYWFaZUR0MGxrdkdBQVlLMHRVU0E3bEZjWFFBS2E3T0lTUzl4dWlsV1ppZ0RqTmJOdVUwaHU3TF9kVmFfVXdTMmpVNE5kU0cyRm15bnJRZVA?oc=5)**

CNBC • 4h ago

---

**[Dow tumbles almost 1,600 points as rate hike reality collides with AI worries | CNN Business](https://www.cnn.com/2026/12/10/investing/wall-street-faces-rate-hike-reality)**

Wall Street’s major indexes tumbled Thursday, with the Dow dropping by almost 1,600 points, after expectations for more interest rate hikes and concerns about the AI data center buildout unsettled investors.

CNN • 4h ago

---

---

## HackerNews: "ai"

**[Why are we taking AI executives seriously?](https://news.ycombinator.com/item?id=50822944)**

⬆️ 837 • 💬 776 • 1d ago

---

**[After Oakland installed classroom air purifiers, kids missed less school](https://news.ycombinator.com/item?id=50828982)**

⬆️ 724 • 💬 348 • 1d ago • [oaklandside.org](https://oaklandside.org/2026/12/04/after-oakland-installed-classroom-air-purifiers-kids-missed-less-school/)

---

**[State of AI, 2026](https://news.ycombinator.com/item?id=50810899)**

A study of 3.1 quadrillion tokens

⬆️ 626 • 💬 198 • 2d ago • [OpenRouter](https://openrouter.ai/state-of-ai/2026)

---

**[I am curious about the anti-AI motivations](https://news.ycombinator.com/item?id=50812260)**

I am also genuinely curious about the anti-AI motivations.

People that feel economically threatened (rightly or wrongly) will engage in motivated reasoning that makes it difficult to have a rational conversation, but I don't think the majority of the anti-AI movement directly stems from that. It s…

⬆️ 517 • 💬 1345 • 2d ago • [X (formerly Twitter)](https://twitter.com/ID_AA_Carmack/status/2130364067005251907)

---

**[A bill to provide for federal oversight of frontier AI [pdf]](https://news.ycombinator.com/item?id=50833479)**

⬆️ 420 • 💬 326 • 17h ago • [sarajacobs.house.gov](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf)

---

**[How much water and electricity does AI use?](https://news.ycombinator.com/item?id=50828791)**

New research estimates the energy, water and emissions used to answer ChatGPT and Codex queries. Explore the findings, methodology and limits.

⬆️ 258 • 💬 274 • 1d ago • [OpenAI](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)

---

**[Two House bills target open-weight AI with KYC checks and weight-release bans](https://news.ycombinator.com/item?id=50842509)**

WAKE THE FUCK UP: the US House is moving TWO BIPARTISAN BILLS right now to CRUSH open-weight AI on both fronts, with up to $10M/DAY fines on US weights plus $10,000 USER FINES for downloading Qwen or DeepSeek off Hugging Face without ID!

When I suggested 25 days ago to back up open-weight models l…

⬆️ 149 • 💬 140 • 3h ago • [X (formerly Twitter)](https://twitter.com/superalesha/status/2130956967006908910)

---

**[Does YC still accept non-AI startups since most of the hype is all about AI?](https://news.ycombinator.com/item?id=50840177)**

⬆️ 125 • 💬 121 • 5h ago

---

**[AI made me quit my developer career](https://news.ycombinator.com/item?id=50816789)**

After 13 years, I’m quitting my job as a front-end developer. Not because of the company or the people. Because of AI, and what it did to my head and…

⬆️ 120 • 💬 146 • 1d ago • [isellsoap.net](https://isellsoap.net/articles/ai-made-me-quit-my-developer-career/)

---

**[Americans sour on Nvidia CEO Huang, skeptical of AI, Reuters/Ipsos poll finds](https://news.ycombinator.com/item?id=50823054)**

⬆️ 117 • 💬 176 • 1d ago • [reuters.com](https://www.reuters.com/world/americans-sour-nvidia-ceo-huang-skeptical-ai-reutersipsos-poll-finds-2026-12-09/)

---

---

## YouTube Videos: "ai"

**[AI&#39;s Latest Breakthrough Discovered New Hidden Species.](https://www.youtube.com/watch?v=k52OTv9iMSk)**

On Tuesday, Ryan Xu, a machine learning engineer at the Prague trading firm EquiLibre who isn't a biologist, put forward more ...

📺 In the Loop AI

👁️ 96K • 👍 2K • 💬 220 • ⏱️ 22:11 • 10h ago

---

**[‘Neuralese’: Expert unpacks secret AI bot language we can’t understand](https://www.youtube.com/watch?v=cviYX4MYPKA)**

Cybersecurity analyst Nicole Perlroth discusses the urgent message Brad Smith, Microsoft's president and vice chair, delivered to ...

📺 CNN

👁️ 679K • 👍 3K • 💬 2K • ⏱️ 16:11 • 1d ago

---

**[This AI Safety Expert Makes a Prediction No One Saw Coming | Roman Yampolskiy](https://www.youtube.com/watch?v=QJu1oiOAlzw)**

What if the plan to just unplug AI if it ever turns dangerous was never going to work? Roman Yampolskiy is an AI safety researcher ...

📺 Decoded Genius

👁️ 254K • 👍 2K • 💬 801 • ⏱️ 46:07 • 1d ago

---

**[Seinfeld Characters Realize They&#39;re AI (Full Episode)](https://www.youtube.com/watch?v=AsXglPFUnfY)**

After 20 minutes without a single sip of coffee, Jerry, George, and Elaine realize they're stuck inside an AI-generated episode, and ...

📺 Grickus AI

👁️ 81K • 👍 2K • 💬 349 • ⏱️ 8:17 • 17h ago

---

**[AI Is Not Conscious. Dario and Elon Know Damn Well It Isn&#39;t](https://www.youtube.com/watch?v=yWcECLY1AVU)**

The AI models are not conscious. A chatbot is a probability table for the best next word, plus a random number that is not random.

📺 Dr. Josh C. Simmons

👁️ 19K • 👍 574 • 💬 391 • ⏱️ 14:10 • 2d ago

---

**[AI Just Invented A New Theory Humans Missed For Centuries.](https://www.youtube.com/watch?v=57ZQOJLQh0I)**

Two weeks after working with Claude on the Riemann hypothesis, mathematician Levent Alpöge posted eight more results in ...

📺 In the Loop AI

👁️ 707K • 👍 8K • 💬 2K • ⏱️ 17:03 • 1d ago

---

**[Talking with Realistic AI](https://www.youtube.com/watch?v=O4P1aeY58ao)**

They can't harm you, if they can't find you! Use code husk at the link below and get 60% off an annual plan: ...

📺 Husk IRL

👁️ 429K • 👍 11K • 💬 3K • ⏱️ 21:47 • 2d ago

---

**[Why the &#39;Godfather of AI&#39; Yoshua Bengio is calling for rapid regulation | 7.30](https://www.youtube.com/watch?v=PhJdm_osFDI)**

Australia's cyber and financial regulators have met with the finance sector, as more Australian companies come under cyber ...

📺 ABC News In-depth

👁️ 16K • 👍 83 • ⏱️ 8:11 • 11h ago

---

**[AI agents communicating in a language we don’t understand: Microsoft](https://www.youtube.com/watch?v=Vt_CZ2Qus9I)**

Microsoft's president says AI agents now communicate with each other in a language humans don't understand and warns we've ...

📺 CNN

👁️ 4.1M • 👍 22K • 💬 8K • ⏱️ 8:57 • 1d ago

---

**[China alarm at report CIA sharing AI intel with US firms • FRANCE 24 English](https://www.youtube.com/watch?v=13Ph8PhjdRk)**

Beijing expressed "serious concern" Wednesday after a media report said that the CIA was sharing intelligence and analysis with ...

📺 FRANCE 24 English

👁️ 77K • 👍 283 • 💬 168 • ⏱️ 1:28 • 9h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 214,555 • ❤️ 7,927 • 2d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 22,053,345 • ❤️ 3,191 • 1d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 6,120,465 • ❤️ 2,451 • 9h ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 2,238,683 • ❤️ 1,407 • 2d ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 35,075 • ❤️ 3,068 • 9d ago

---

**[cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)**

*Cohere Labs*

`automatic-speech-recognition` `2.1B`

⬇️ 15,019 • ❤️ 755 • 3d ago

---

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 39,690 • ❤️ 2,945 • 6d ago

---

**[Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)**

*Ideogram*

`image-to-image` `9.3B`

⬇️ 1,481 • ❤️ 602 • 1d ago

---

**[Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 156,790 • ❤️ 898 • 2d ago

---

**[Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)**

*Nanbeige LLM Lab*

`text-generation` `4.2B`

⬇️ 2,847 • ❤️ 605 • 15h ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 116 • 💬 7 • ⭐ 9,486 • 10d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 194 • 💬 3 • ⭐ 1,203 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Nanolize Code with Agents](https://huggingface.co/papers/2612.10354)**

*Yukang Chen, Weian Mao, Yi Ge et al. (14 authors)*

🏢 NVIDIA

Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify and run code. Simply compressing line counts does not remove this structural clutter. We present nanolize, which rewrites software repositories across diverse domains and programming languages (preserving all features or a selected subset) into compact, behavior-preserving implementations that cut downstream token cost. nanolize separates rewriting from verification. An agent rewrites the repository from scratch using a behavioral specification of the original. Tests and baseline outputs on the original repository are strengthened and frozen as behavior checks before testing any new code, verifying that the rewrite preserves the selected behavior. Across nine open-source repositories, including Detectron2, a well-known, large-scale computer vision framework, nanolize reduces code size measured in tokens by 45.3% on average while passing all 715 frozen behavior checks. Across 14 additional repositories spanning seven languages (including C, C++, Rust and Go), code size falls by 58.8% on average, passing all 603 frozen checks. On separate downstream Detectron2 understanding tasks, agents use 36.5% fewer tokens with the rewrite than with the original.

▲ 23 • 💬 3 • ⭐ 840 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.10354) • [💻 code](https://github.com/NVlabs/nanolize) • [🔗 project](https://nvlabs.github.io/nanolize/)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 14 • 💬 2 • ⭐ 1,951 • 10d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 82 • 💬 5 • ⭐ 27,885 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,020 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[The Other Half of the Memory Wall: Serving 35B MoEs from SSD with Trained Routing Prediction](https://huggingface.co/papers/2609.18063)**

*Yu Lin, Yiming Wang, Runyuan Cai et al. (5 authors)*

🏢 Edge0

Edge0 enables efficient mixture-of-experts inference on consumer hardware by predicting expert routing ahead of time and using recovery adapters to maintain quality with minimal active memory.

▲ 39 • 💬 10 • ⭐ 11,909 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2609.18063) • [💻 code](https://github.com/Edge0-AI/edge0)

---

**[AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent](https://huggingface.co/papers/2612.13684)**

*Jiaqi Li, Yutong Bian, Yanglin Zhang et al. (10 authors)*

🏢 AmphionLive

AmphionLive is an open-source full-duplex voice agent that pairs a fast spoken frontend with an asynchronous LLM backend to enable real-time conversation, tool calls, and user interruptions, supported by a new multilingual dialogue corpus and a model suite.

▲ 17 • 💬 4 • ⭐ 202 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.13684) • [💻 code](https://github.com/AmphionTeam/AmphionLive) • [🔗 project](https://amphionlive.github.io/)

---

**[WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On](https://huggingface.co/papers/2612.13700)**

*Mengting Chen, Zuan Gao, Taihang Hu et al. (14 authors)*

🏢 alibaba

WearAct is a streaming, high-quality, interactive virtual try-on framework that combines multi-task training with event-guided streaming reinforcement learning to model user-garment interactions and is evaluated by a new benchmark.

▲ 51 • 💬 2 • ⭐ 180 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.13700) • [💻 code](https://github.com/TaobaoTmall-AlgorithmProducts/WearAct) • [🔗 project](https://taobaotmall-algorithmproducts.github.io/wearact/)

---

**[WeMM-Embedding-Omni: Pushing the Embedding Frontier Across Modalities, Tasks, and Scales](https://huggingface.co/papers/2612.15097)**

*Junjie Zhou, Ke Mei, Lei Li et al. (12 authors)*

🏢 Tencent

In this report, we present WeMM-Embedding-Omni, a family of universal omnimodal embedding models that advances the WeMM-Embedding series across modalities, tasks, and scales. The family spans model sizes from 0.9B to 35B-A3B with flexible output dimensions and supports text, images, visual documents, standalone audio, and native audio--visual videos alongside arbitrarily interleaved inputs. All variants are trained through a three-stage pipeline combining large-scale omnimodal alignment and curated multi-teacher distillation with joint training that incorporates closed-set decision tasks into the same bi-encoder model. WeMM-Embedding-Omni achieves state-of-the-art performance across extensive public evaluations. Our 35B-A3B model reaches 65.4 on MMEB-v3, significantly surpassing all prior models, and even the 0.9B model exceeds most larger baselines. The family outperforms existing baselines by nearly 10 points on the MAEB audio and MVEB audio--visual video benchmarks, with joint audio--visual encoding consistently improving over visual-only representations. It also leads omnimodal models on MIEB-lite and MTEB retrieval, and shows solid generalization in our initial exploration of closed-set decision-making. On in-house tasks across real-world WeChat applications, the models deliver substantial gains over strong baselines. We release the model weights and code to facilitate future research.

▲ 51 • 💬 1 • ⭐ 1,909 • 2d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15097) • [💻 code](https://github.com/Tencent/WeMM-Embedding)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 17.3k • 🔱 1.4k • 2h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 7.0k • 🔱 1.0k • 4h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 6.6k • 🔱 995 • 5h ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 5.4k • 🔱 663 • 1h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

AI testers that use your mobile app like real users. 20 Claude Code agents on 20 iOS and Android phones, in parallel, on GitHub Actions. They report broken flows, translation, layout and accessibility bugs.

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 4.3k • 🔱 497 • 57m ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.6k • 🔱 422 • 1d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.3k • 🔱 419 • 3d ago

---

**[qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)**

KuroCat (唯一官网 kurocat.org) — Free open-source 3D/2D desktop typing cat & AI companion (Bongo Cat alternative · MCP · Win/Mac/Linux/Android)

`TypeScript` `3d` `ai-companion` `android` `bongo-cat` `bongocat`

⭐ 3.3k • 🔱 415 • 8h ago

---

**[sol1560/Captae](https://github.com/sol1560/Captae)**

Local media downloader and library for macOS, Windows and Linux, with a browser extension and an MCP server for AI assistants

`Rust` `browser-extension` `downloader` `mcp` `media-library` `rust`

⭐ 2.3k • 🔱 287 • 7d ago

---

**[clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)**

Open-source, AI-native screen recorder. Record your screen and talk; AI agents like Claude Code, Codex and Cursor get the transcript, key moments and screenshots.

`Rust` `agent-readable` `ai-agents` `ai-screen-recorder` `arec` `claude-code`

⭐ 2.3k • 🔱 4.4k • 3m ago

---

---

*Generated by PeekDeck - A glance is all you need*
