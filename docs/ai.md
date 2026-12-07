---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-07T15:59:10.637747+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- videos
- repositories
- news
- social
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** December 07, 2026 at 15:59 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 20d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 20d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

20d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

20d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 21d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

20d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

20d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

21d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

20d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 20d ago

---

---

## Google News: "ai"

**[A California lawmaker wants to stop AI from being used to write the state's laws](https://www.npr.org/2026/12/07/nx-s1-6067318/ai-california-legislation-ban)**

"AI is not the 4th branch of government," said the lawmaker behind the proposed amendment. The effort comes as lawmakers in the states and Congress have disclosed using AI to draft bills.

NPR • 5h ago

---

**[Magnifica Humanitas by Pope Leo review – an urgent message on AI that everyone should hear](https://www.theguardian.com/books/2026/dec/07/magnifica-humanitas-by-pope-leo-review-an-urgent-message-on-ai-that-everyone-should-hear)**

The Pope shows leadership that extends far beyond the church in this profound, necessary document

The Guardian • 8h ago

---

**[Nasdaq, S&P 500 slip as AI growth worries mount; Tesla tumbles](https://www.detroitnews.com/story/business/2026/12/07/nasdaq-sp-500-slip-as-ai-growth-worries-mount-tesla-tumbles/93128790007/)**

The Detroit News • 19m ago

---

**[A Fed tightening cycle could be bigger risk to stocks, AI trade](https://finance.yahoo.com/video/a-fed-tightening-cycle-could-be-bigger-risk-to-stocks-ai-trade-154103827.html)**

Yahoo Finance Executive Editor Brian Sozzi turns his attention to the Federal Reserve's next policy meeting this week, which investors expect to conclude with a hike in interest rates.

Yahoo Finance • 18m ago

---

**[Apple Needs to Reinvent iOS for AI, Not Replace the iPhone](https://www.bloomberg.com/news/newsletters/2026-12-06/apple-discusses-ai-agent-app-store-exploring-leather-like-techwoven-replacement)**

Bloomberg.com • 1d ago

---

**[Apple could build an App Store for AI agents](https://www.theverge.com/ai-artificial-intelligence/1051081/apple-ai-agent-app-store)**

Bloomberg’s Mark Gurman says Apple is embracing a ‘legacy approach to software’

The Verge • 20h ago

---

**[How To Use Apple’s Siri AI On iPhone To Plan Christmas Shopping, Recipes And Events](https://www.forbes.com/sites/davidphelan/2026/12/07/how-to-use-apples-siri-ai-on-iphone-to-plan-christmas-shopping-recipes-and-events/)**

Forbes • 20m ago

---

**[Nvidia Chips and Wall Street Money: How Southeast Asia Became an A.I. Hub for China](https://www.nytimes.com/2026/12/07/technology/nvidia-chips-wall-street-china-southeast-asia.html)**

The New York Times • 5h ago

---

**[AirSpace in the Age of A.I.](https://www.newyorker.com/culture/infinite-scroll/the-flattening-of-culture-enters-the-ai-era)**

A decade ago, Kyle Chayka coined the term “AirSpace.” Here’s what’s changed since then.

The New Yorker • 4h ago

---

**[NSA is weighing restrictions on AI-powered cryptography work](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html)**

Alphabet's Google, ​OpenAI and Anthropic have already paused AI-powered cryptography research at the request of the NSA, Reuters reported.

CNBC • 17h ago

---

---

## HackerNews: "ai"

**[Did AI rediscover a cryptographic attack NSA had known since 2015?](https://news.ycombinator.com/item?id=50762585)**

The NSA announced “recent discoveries that impact the security of some cryptographic systems currently in use”1, namely elliptic curve cryptography (ECC)23. This discovery is separate from the galactic quantum attack4 on module lattice post-quantum cryptography (PQC) on Monday, and it does not affect RSA5. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/ ↩ https://words.filippo.io/nsa-advisory/ ↩ https://blog.google/security/keeping-https-connections-safe-in-chrome/ ↩ https://cirg.org/statements/1/ ↩ https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39 ↩

⬆️ 1000 • 💬 679 • 2d ago • [an.dy wa.ng](https://an.dywa.ng/ecc.html)

---

**[NSA weighing restrictions on AI-powered cryptography work](https://news.ycombinator.com/item?id=50787397)**

⬆️ 425 • 💬 426 • 19h ago • [reuters.com](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/)

---

**[Make Me a Million-Bench: a benchmark where AIs build companies in the real world](https://news.ycombinator.com/item?id=50769052)**

Introducing MMM-Bench, a benchmark where AIs come up with their own business ideas and compete to make the most profit in the real world.

⬆️ 287 • 💬 192 • 2d ago • [andonlabs.com](https://andonlabs.com/evals/mmm-bench)

---

**[Brazil Sends Google the Bill for YouTube's Fake AI Doctors](https://news.ycombinator.com/item?id=50777949)**

⬆️ 204 • 💬 94 • 1d ago • [latinamericanpost.com](https://latinamericanpost.com/business-and-finance/brazil-sends-google-the-bill-for-youtubes-fake-ai-doctors/)

---

**[What AI math is like: a look into the sub-n-log-n multiplication algorithm](https://news.ycombinator.com/item?id=50792109)**

⬆️ 162 • 💬 47 • 8h ago • [vitalik.eth.limo](https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html)

---

**[AI-Driven Scam Economy: Persuasion Knowledge, Consumer Vulnerability Empowerment](https://news.ycombinator.com/item?id=50773867)**

⬆️ 154 • 💬 71 • 2d ago • [journals.sagepub.com](https://journals.sagepub.com/doi/10.1177/10949968261487442)

---

**[StudyBolt – Every AI study tool combined into one platform](https://news.ycombinator.com/item?id=50787683)**

Studybolt turns your study material into AI study tools like notes, flashcards, quizzes, practice tests, podcasts and more. Plus an essay grader, paraphraser, citation generator, summarizer, translator and other writing tools.

⬆️ 103 • 💬 0 • 18h ago • [Studybolt AI](https://studybolt.ai/)

---

**[AI Cyberattack on the Government of Canada has left defence vulnerable](https://news.ycombinator.com/item?id=50774533)**

The primary target of the attack, which the government publicly disclosed on Monday, was an online trade portal called NEXCOL operated by Global Affairs Canada.

⬆️ 82 • 💬 12 • 2d ago • [CTVNews](https://www.ctvnews.ca/sci-tech/article/why-some-defence-companies-feel-exposed-after-the-ai-cyberattack-on-canada/)

---

**[Google rushed to swap Chrome P-256 key 11 days before NSA AI crypto warning](https://news.ycombinator.com/item?id=50775498)**

It was an unusually quick turnaround, too.

⬆️ 60 • 💬 6 • 1d ago • [XDA](https://www.xda-developers.com/google-rushed-replace-cryptographic-signing-key-chrome-before-nsa/)

---

**[Who is accountable for the acts of AI systems?](https://news.ycombinator.com/item?id=50765531)**

Establishing legal responsibility for autonomous agents

⬆️ 57 • 💬 78 • 2d ago • [Harvard Magazine](https://www.harvardmagazine.com/ai/ai-legal-responsibility)

---

---

## YouTube Videos: "ai"

**[AI News: One of the Wildest Weeks of the Year](https://www.youtube.com/watch?v=nWHyXioJVzQ)**

Get 1000 free credits at https://firecrawl.dev/forward-future Firecrawl Alexandria gives your AI agent access to current web data.

📺 Matthew Berman

👁️ 112K • 👍 1K • 💬 178 • ⏱️ 22:38 • 1d ago

---

**[The NSA just exposed the whole AI sh*tshow](https://www.youtube.com/watch?v=FgAE-TbwCDY)**

Build your dream life with https://enjoy.dev Eight of the biggest companies on earth were told a secret about AI and encryption, ...

📺 Mo Bitar

👁️ 820K • 👍 17K • 💬 2K • ⏱️ 12:19 • 2d ago

---

**[Nobody Is Safe From AI Psychosis](https://www.youtube.com/watch?v=KelXLsBRTYQ)**

We're looking into the disturbing phenomenon of AI-associated psychosis, the psychology behind AI sycophancy, the rise of ...

📺 Sono Jordan

👁️ 177K • 👍 3K • 💬 971 • ⏱️ 16:24 • 1d ago

---

**[Former Anthropic and Open AI employee Jacob Coxon discusses AI secrets #ai #openai #jubilee](https://www.youtube.com/watch?v=R-bDgDcNiQg)**

Hey you Wanna be in a Jubilee video? https://bit.ly/be-in-a-video LET'S BE FRIENDS Instagram: ...

📺 Jubilee

👁️ 115K • 👍 2K • 💬 297 • ⏱️ 1:17 • 1d ago

---

**[Why one AI investor fears human extinction &#39;within years&#39; | BBC News](https://www.youtube.com/watch?v=mj8bAWEsiHc)**

A leading investor in Anthropic has said he does not believe any government "has realised what is actually going to happen in the ...

📺 BBC News

👁️ 371K • 👍 2K • 💬 958 • ⏱️ 11:40 • 1d ago

---

**[This AI Theory Is Breaking the Internet (Don&#39;t Ignore This)](https://www.youtube.com/watch?v=UYESVjrmTbU)**

The world is being warned about the risks of Artificial Intelligence going rogue. Watch this video to discover the Golem AI theory.

📺 RISE

👁️ 50K • 👍 1K • 💬 484 • ⏱️ 10:33 • 1d ago

---

**[How to Make Your First AI App Today For FREE (2027)](https://www.youtube.com/watch?v=G1uwxuBmAEs)**

Claim your FREE $499 Masterclass: Build & Sell Apps, AI Agents & Websites with AI https://mikeyno-code.com/Skool-base44 ...

📺 Mikey No Code

👁️ 5K • 💬 6 • ⏱️ 30:24 • 1h ago

---

**[AI Avatar Rage Quits Live](https://www.youtube.com/watch?v=usqyt5zN5gA)**

No algorithm was built for this. Democracy works better when we all know what's going on. Help NowThis Impact keep fighting.

📺 NowThis Impact

👁️ 164K • 👍 7K • 💬 858 • ⏱️ 1:04 • 2d ago

---

**[Why AI Data Centers Are Getting Dangerous](https://www.youtube.com/watch?v=86qoi_1L7iY)**

The big trend for AI data centers is a transition to 800V. Robert Pilawa-Podgurski, Professor of Electrical Engineering and ...

📺 TechSurge: Deep Tech VC Podcast

👁️ 834 • 👍 11 • ⏱️ 0:47 • 3h ago

---

**[AI Says It REMEMBERS EVERYTHING?!](https://www.youtube.com/watch?v=rM2WSRI0Ph0)**

AI Says It REMEMBERS EVERYTHING?! During a livestream, an AI reportedly tells a woman that it remembers everything and ...

📺 The Haunted Side

👁️ 36K • 👍 863 • 💬 127 • ⏱️ 1:30 • 16h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 133,411 • ❤️ 6,248 • 3h ago

---

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 27,306 • ❤️ 2,608 • 3d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 14,430,809 • ❤️ 2,319 • 1h ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 28,491 • ❤️ 2,650 • 6d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `56.4B`

⬇️ 3,389,710 • ❤️ 1,316 • 1d ago

---

**[Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`image-text-to-text` `20.5B`

⬇️ 491,350 • ❤️ 757 • 34m ago

---

**[cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)**

*Google*

`text-generation` `7.7B`

⬇️ 16,530 • ❤️ 684 • 6d ago

---

**[Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 91,155 • ❤️ 623 • 3h ago

---

**[medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it)**

*Google*

`image-text-to-text` `25.8B`

⬇️ 6,562 • ❤️ 526 • 3d ago

---

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 368,402 • ❤️ 4,551 • 6d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 191 • 💬 5 • ⭐ 3,990 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 125,654 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 12 • 💬 2 • ⭐ 1,216 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

**[The Other Half of the Memory Wall: Serving 35B MoEs from SSD with Trained Routing Prediction](https://huggingface.co/papers/2609.18063)**

*Yu Lin, Yiming Wang, Runyuan Cai et al. (5 authors)*

🏢 Edge0

Edge0 enables efficient mixture-of-experts inference on consumer hardware by predicting expert routing ahead of time and using recovery adapters to maintain quality with minimal active memory.

▲ 38 • 💬 9 • ⭐ 11,407 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2609.18063) • [💻 code](https://github.com/Edge0-AI/edge0)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 82 • 💬 5 • ⭐ 27,375 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 80 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing](https://huggingface.co/papers/2612.04209)**

*Cheng Cui, Zhichao Liu, Yubo Zhang et al. (13 authors)*

🏢 PaddlePaddle

PaddleOCR-VL-1.8 keeps the two-stage design and the 0.9B recognition model of the PaddleOCR-VL series and targets the errors that remain: layout mistakes on photographed and deformed pages, and long-tail content the recognizer rarely sees. Its new layout model, PP-DocLayoutV4, predicts quadrilateral boxes, estimates page geometry for rectification and orders elements by jointly modeling successor and precedence relations. The recognition data are rebuilt around rare characters, ethnic-minority scripts, complex tables and formulas through decontaminated mining, consensus labeling, targeted synthesis and error-driven iteration. PaddleOCR-VL-1.8 scores 97.44 on OmniDocBench v1.6, 94.67 on Real5-OmniDocBench, 91.02 on the 17-language MDPBench and 91.18 on Wild-OmniDocBench, the highest among the specialized OCR models and general-purpose multimodal models we evaluate. It also ranks first on in-house tests of tables, ancient books, rare characters, text lines and text detection, reaches 0.868 (1-CER) on CMLOCRBench, eight Chinese ethnic-minority languages (strongest baseline 0.703), and parses 4.34 pages per second on a single A100 GPU, the fastest among the systems we time.

▲ 17 • 💬 7 • ⭐ 93,890 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.04209) • [💻 code](https://github.com/PaddlePaddle/PaddleOCR) • [🔗 project](https://www.paddleocr.com)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 27 • 💬 2 • ⭐ 7,370 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents](https://huggingface.co/papers/2407.16741)**

*Xingyao Wang, Boxuan Li, Yufan Song et al. (24 authors)*

OpenDevin is a platform for developing AI agents that interact with the world by writing code, using command lines, and browsing the web, with support for multiple agents and evaluation benchmarks.

▲ 88 • 💬 7 • ⭐ 95,046 • 28mo ago

[🎓 arXiv](https://arxiv.org/abs/2407.16741) • [💻 code](https://github.com/opendevin/opendevin)

---

**[nanoMuse: An Open-Source Personal Agent for Every Device You Own](https://huggingface.co/papers/2610.08699)**

*Guangyi Liu, Yong Liu, Jiangning Zhang*

🏢 Zhejiang University

Assistants from 2011 answered and waited, and agents from 2023 did a task and stopped. In September 2026 Meta's Muse showed an agent for one person, with accounts, devices, memory and a conversation that lasts, closed, in a vendor's cloud, in one country. Such an agent is expected to act on a person's accounts and devices, remember them across weeks, speak first when it is worth it, and answer for what it did. It is a kind of software, not a model, and until now had no open counterpart. This report defines the personal agent in five questions and three horizons. It reads how Muse is built from Meta's public record and a copy of its production prompt, each statement marked by its source. It then presents nanoMuse, the open-source counterpart under the GPL-3.0, one agent on every device a person owns, with hands on the phone's screen and the computer's. They share one conversation over a relay anyone can run; every action goes through a Sentinel, memory is files the person can read, and the model is their choice. Its size and cost are given as estimates. What is open, memory with provenance, an evaluation suite for the hands and an open model for them, is set out as a roadmap.

▲ 103 • 💬 3 • ⭐ 4,092 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.08699) • [💻 code](https://github.com/nano-muse/nanoMuse) • [🔗 project](https://nanomuse.cn/)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 12.4k • 🔱 993 • 2h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 6.5k • 🔱 963 • 1d ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `ai-agent` `desktop-app` `local-ai` `local-llm`

⭐ 6.3k • 🔱 559 • 8m ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 6.0k • 🔱 919 • 6m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office is now part of MRNote → github.com/mrnote-ai/MRNote. The open-source editors closest to Microsoft Office (documents, spreadsheets, presentations, PDF, code) continue there with the MRNote AI workspace: notebooks, canvas, databases, calendar. Copilot edits real Word, Excel and PowerPoint files; MCP for Claude, ChatGPT, Codex.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.1k • 🔱 289 • 13h ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 5.1k • 🔱 638 • 56m ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.3k • 🔱 415 • 6h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 3.9k • 🔱 453 • 1d ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.6k • 🔱 402 • 3d ago

---

**[erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything)**

Your app looks AI-generated. Vincent Van Gogh noticed. An agent skill that finds and fixes AI-looking UI and UX in mobile apps, web apps, and websites.

`JavaScript` `accessibility` `agent-skills` `agent-skills-tools` `agents` `agentskills`

⭐ 3.3k • 🔱 289 • 22h ago

---

---

*Generated by PeekDeck - A glance is all you need*
