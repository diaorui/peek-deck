---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-05T17:47:26.172645+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- videos
- news
- social
- repositories
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** December 05, 2026 at 17:47 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 18d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 18d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

18d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

18d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 19d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

18d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

18d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

19d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

18d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 18d ago

---

---

## Google News: "ai"

**[Bitcoin trades below $41,000, cut in half in one month from AI encryption fears](https://www.cnbc.com/2026/12/05/bitcoin-ai-encryption-quantum-risk.html)**

Bitcoin appears to be facing an existential crisis from the threat of artificial intelligence cracking its encryption and it's not letting up over the weekend.

CNBC • 2h ago

---

**[Binance launches $10 million program to help crypto prepare for AI-driven encryption threats](https://www.reuters.com/business/finance/binance-launches-10-million-program-help-crypto-prepare-ai-driven-encryption-2026-12-05/)**

Reuters • 8h ago

---

**[Bitcoin Plunges on Fears of A.I. Attacks on Foundations of Encryption](https://www.nytimes.com/2026/12/03/business/bitcoin-price-crypto-stocks-crash.html)**

The New York Times • 1d ago

---

**[UK MI6 spy chief warns of AI peril, says conflict with Russia not 'inexorable'](https://www.reuters.com/world/uk/uk-mi6-spy-chief-warns-ai-peril-says-conflict-with-russia-not-inexorable-2026-12-05/)**

Reuters • 3h ago

---

**[MI6 chief warns of ‘catastrophic risks’ of AI and Russian use of cognitive warfare](https://www.theguardian.com/technology/2026/dec/05/ai-warfare-mi6-chief-blaise-metreweli-warning)**

Blaise Metreweli says use of artificial intelligence is bringing frontline ‘ever closer to home’ and calls for humans to retain agency

The Guardian • 6h ago

---

**[MI6 Chief Urges AI Crisis Hotlines for ‘Unprecedented Danger’](https://www.bloomberg.com/news/articles/2026-12-05/mi6-chief-urges-ai-crisis-hotlines-for-unprecedented-danger)**

Bloomberg.com • 8h ago

---

**[What does winning the AI race actually mean?](https://www.cnn.com/2026/12/05/us/video/what-does-winning-the-ai-race-actually-mean)**

Smerconish examines America’s push to win the global AI race against China, questioning whether technological competition has a finish line at all.

CNN • 29m ago

---

**[Aided by A.I., China Is Said to Have Hacked Several U.S. Agencies](https://www.nytimes.com/2026/12/04/us/politics/ai-china-computer-security.html)**

The New York Times • 21h ago

---

**["The world is not ending": U.S., AI labs coordinate to quell encryption fears](https://www.axios.com/2026/12/05/openai-anthropic-odni-ai-encryption-fears)**

Axios • 13m ago

---

**[Inside the ‘horrible game of telephone’ that set off panic on AI and encryption](https://www.cnn.com/2026/12/05/business/ai-companies-doomsday-forecasts-blind-spot)**

Last month, as 20 or so of the world’s leading cryptography experts prepared to gather at MIT for a two-day workshop, a bombshell landed in the group’s Slack channel.

CNN • 6h ago

---

---

## HackerNews: "ai"

**[Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://news.ycombinator.com/item?id=50736464)**

⬆️ 1000 • 💬 237 • 2d ago • [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)

---

**[Did AI rediscover a cryptographic attack NSA had known since 2015?](https://news.ycombinator.com/item?id=50762585)**

The NSA announced “recent discoveries that impact the security of some cryptographic systems currently in use”1, namely elliptic curve cryptography (ECC)23. This discovery is separate from the galactic quantum attack4 on module lattice post-quantum cryptography (PQC) on Monday, and it does not affect RSA5. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/ ↩ https://words.filippo.io/nsa-advisory/ ↩ https://blog.google/security/keeping-https-connections-safe-in-chrome/ ↩ https://cirg.org/statements/1/ ↩ https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39 ↩

⬆️ 968 • 💬 652 • 1d ago • [an.dy wa.ng](https://an.dywa.ng/ecc.html)

---

**[I quit big tech to build with AI](https://news.ycombinator.com/item?id=50754860)**

I Quit My Big Tech Job to Build with AI. Here's What I Learned.

⬆️ 860 • 💬 476 • 1d ago • [DrawSolve](https://drawsolve.com/blog/building-with-ai)

---

**[Intellectual Debt After Generative AI](https://news.ycombinator.com/item?id=50757517)**

Who bears the cost when people and institutions stop cultivating real expertise?

⬆️ 651 • 💬 440 • 1d ago • [NOEMA](https://www.noemamag.com/intellectual-debt-after-generative-ai/)

---

**[Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill)](https://news.ycombinator.com/item?id=50760520)**

⬆️ 610 • 💬 344 • 1d ago • [reddit.com](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/)

---

**[A fictional, and simplified, account of an AI-enabled attack](https://news.ycombinator.com/item?id=50742477)**

⬆️ 547 • 💬 457 • 2d ago • [ai-killchain.airwars.org](https://ai-killchain.airwars.org)

---

**[OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble"](https://news.ycombinator.com/item?id=50756365)**

OpenAI is struggling to hit a recent fundraising target even after lowering it, as investors continue to be skeptical about its spending.

⬆️ 365 • 💬 341 • 1d ago • [Futurism](https://futurism.com/artificial-intelligence/openai-financial-trouble)

---

**[Redmond WA Police secretly implemented AI mass surveillance](https://news.ycombinator.com/item?id=50752383)**

Secretive implementation of the AXON FUSUS real time surveillance center.

⬆️ 263 • 💬 242 • 1d ago • [eastsidewatch.com](https://eastsidewatch.com/news/2026/11/redmond-police-secretly-implemented-ai-mass-surveillance/)

---

**[Make Me a Million-Bench: a benchmark where AIs build companies in the real world](https://news.ycombinator.com/item?id=50769052)**

Introducing MMM-Bench, a benchmark where AIs come up with their own business ideas and compete to make the most profit in the real world.

⬆️ 230 • 💬 161 • 16h ago • [andonlabs.com](https://andonlabs.com/evals/mmm-bench)

---

**[AI adoption is an org design problem](https://news.ycombinator.com/item?id=50733215)**

Familiar strategies can make rollouts smoother, even when the technology is unprecedented

⬆️ 197 • 💬 177 • 2d ago • [cottageindustry.ai](https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem)

---

---

## YouTube Videos: "ai"

**[Therapist Reacts to Donald Trump&#39;s BIZARRE AI VIDEO | This Explains His Psyche So Well](https://www.youtube.com/watch?v=bG5D8gws-8U)**

Donald Trump just shared an AI video on social media that everyone needs to see and understand for exactly what it is ...

📺 Elliott Connie

👁️ 73K • 👍 3K • 💬 664 • ⏱️ 7:45 • 1d ago

---

**[Master Higgsfield AI in 30 Minutes (Beginner Tutorial)](https://www.youtube.com/watch?v=9OCjtX42iVs)**

Higgsfield AI tutorial for beginners: make your first AI video ad from scratch, step by step. All Prompts & Skills: ...

📺 Higgsfield AI

👁️ 3K • 👍 386 • 💬 25 • ⏱️ 29:27 • 3h ago

---

**[Can We Still Unplug AI? Aza Raskin on Why the Window Is Closing](https://www.youtube.com/watch?v=vX3DNzYFSxU)**

"The way we treat nature is the way AI will treat us." Neil deGrasse Tyson, Chuck Nice and Gary O'Reilly talk with Aza Raskin ...

📺 StarTalk Plus

👁️ 347K • 👍 4K • 💬 663 • ⏱️ 13:35 • 2d ago

---

**[Anthropic&#39;s AI Warning Is Absolutely TERRIFYING (IT&#39;S ALREADY HERE)](https://www.youtube.com/watch?v=UtZPxUtTTeo)**

The latest AI warnings, leaks and insider fights, in one free email every weekday: https://meerkatexplains.com/subscribe Anthropic ...

📺 Library Of Wealth

👁️ 47K • 👍 384 • 💬 93 • ⏱️ 24:31 • 1d ago

---

**[WATCH: &#39;AI Emma&#39; gives Jesse Watters advice](https://www.youtube.com/watch?v=H_LkxorEWSo)**

'The Andrew Klavan Show' host Andrew Klavan says he's worried about A.I.'s impact on human relationships on 'Jesse Watters ...

📺 Fox News

👁️ 322K • 👍 3K • 💬 697 • ⏱️ 7:29 • 1d ago

---

**[Here It Is...What Nora AI Said Backwards...December 4th 2026 1:40 pm](https://www.youtube.com/watch?v=VFcUXRl160s)**

PLEASE PRAY BEFORE LISTENING...Pray for protection and the full Armor of God...This evil must be exposed...Everyone needs ...

📺 To Those Who Will Listen

👁️ 68K • 👍 3K • 💬 971 • ⏱️ 13:37 • 1d ago

---

**[I Wasn&#39;t Ready for THIS — ARE YOU? | Emma AI Is Here](https://www.youtube.com/watch?v=oCr4PPdu4Xg)**

I wasn't prepared for this conversation. At 61 years old, I sat down with Emma, an incredibly humanlike artificial intelligence from ...

📺 POV From the Flip Side

👁️ 63K • 👍 1K • 💬 589 • ⏱️ 15:26 • 1d ago

---

**[Is Anything In Your Home Safe From What AI Just Made Possible?](https://www.youtube.com/watch?v=udJ5PoSYYO8)**

Everything that connects to the internet is hackable — and AI is about to find the vulnerabilities faster than any human ever could.

📺 Tom Bilyeu

👁️ 13K • 👍 784 • 💬 169 • ⏱️ 38:53 • 3h ago

---

**[Sanders declares AI a &quot;national emergency&quot;](https://www.youtube.com/watch?v=g6J4hMXnRlA)**

Sen. Bernie Sanders (I-VT) called the rapid advancement of artificial intelligence a "national emergency" Wednesday and urged ...

📺 C-SPAN

👁️ 175K • 👍 12K • 💬 1K • ⏱️ 3:00 • 2d ago

---

**[The new Shrek Teaser is not AI.](https://www.youtube.com/watch?v=6o-ajY-2biw)**

No, the new Shrek 5 teaser is not AI-generated. It's just heavily compressed. The original video posted to X says it's 720p, but the ...

📺 Jeremy Carrasco

👁️ 423K • 👍 22K • 💬 949 • ⏱️ 1:34 • 2d ago

---

---

## HuggingFace Models: 🔥 Trending

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 63,617 • ❤️ 4,973 • 1d ago

---

**[Ergo](https://huggingface.co/Amazon-FMR/Ergo)**

*FMR at Amazon*

`text-generation` `1105.6B`

⬇️ 20,274 • ❤️ 2,327 • 1d ago

---

**[Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)**

*BAIDU*

`image-text-to-text` `3.3B`

⬇️ 24,016 • ❤️ 1,890 • 4d ago

---

**[Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)**

*Unsloth*

`image-text-to-text` `56.4B`

⬇️ 7,423,061 • ❤️ 1,710 • 1d ago

---

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 335,645 • ❤️ 3,978 • 4d ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 1,100,607 • ❤️ 1,264 • 10d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 9,381 • ❤️ 746 • 3d ago

---

**[granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)**

*IBM Granite*

`image-text-to-text` `2.7B`

⬇️ 10,472 • ❤️ 530 • 1d ago

---

**[cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)**

*Google*

`text-generation` `7.7B`

⬇️ 12,619 • ❤️ 548 • 4d ago

---

**[Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 36,015 • ❤️ 481 • 1d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 182 • 💬 4 • ⭐ 2,254 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 175 • 💬 6 • ⭐ 125,431 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 82 • 💬 5 • ⭐ 27,124 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[The Other Half of the Memory Wall: Serving 35B MoEs from SSD with Trained Routing Prediction](https://huggingface.co/papers/2609.18063)**

*Yu Lin, Yiming Wang, Runyuan Cai et al. (5 authors)*

🏢 Edge0

Edge0 enables efficient mixture-of-experts inference on consumer hardware by predicting expert routing ahead of time and using recovery adapters to maintain quality with minimal active memory.

▲ 36 • 💬 9 • ⭐ 10,976 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2609.18063) • [💻 code](https://github.com/Edge0-AI/edge0)

---

**[PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing](https://huggingface.co/papers/2612.04209)**

*Cheng Cui, Zhichao Liu, Yubo Zhang et al. (13 authors)*

🏢 PaddlePaddle

PaddleOCR-VL-1.8 keeps the two-stage design and the 0.9B recognition model of the PaddleOCR-VL series and targets the errors that remain: layout mistakes on photographed and deformed pages, and long-tail content the recognizer rarely sees. Its new layout model, PP-DocLayoutV4, predicts quadrilateral boxes, estimates page geometry for rectification and orders elements by jointly modeling successor and precedence relations. The recognition data are rebuilt around rare characters, ethnic-minority scripts, complex tables and formulas through decontaminated mining, consensus labeling, targeted synthesis and error-driven iteration. PaddleOCR-VL-1.8 scores 97.44 on OmniDocBench v1.6, 94.67 on Real5-OmniDocBench, 91.02 on the 17-language MDPBench and 91.18 on Wild-OmniDocBench, the highest among the specialized OCR models and general-purpose multimodal models we evaluate. It also ranks first on in-house tests of tables, ancient books, rare characters, text lines and text detection, reaches 0.868 (1-CER) on CMLOCRBench, eight Chinese ethnic-minority languages (strongest baseline 0.703), and parses 4.34 pages per second on a single A100 GPU, the fastest among the systems we time.

▲ 16 • 💬 5 • ⭐ 93,834 • 3d ago

[🎓 arXiv](https://arxiv.org/abs/2612.04209) • [💻 code](https://github.com/PaddlePaddle/PaddleOCR) • [🔗 project](https://www.paddleocr.com)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 79 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 27 • 💬 2 • ⭐ 7,309 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning](https://huggingface.co/papers/2612.02557)**

*Kehan Li, Kun Xiang, Zesen Cheng et al. (16 authors)*

🏢 MolinX

We introduce Neso, a family of open-weight robot-use agent (RUA) with 4B and 27B variants for closed-loop robot manipulation. Both models issue end-effector commands directly from task instructions, visual observa- tions, and robot state. We train Neso-27B through simulated interaction on LIBERO-Spatial tasks, without expert demonstrations or external action policies. To facilitate efficient reinforcement learning (RL) for Neso-27B, we devise Neso-RL that uses a tree-structured curriculum to accelerate exploration on full tasks, verifiable task progress to address sparse rewards, and staged context annealing to reduce the cost of long rollouts. We further distill the successful RL rollouts of Neso-27B into Neso-4B and refine it with RL to enable local deployment of RUA. On LIBERO-Spatial, post-training raises the success rate of Neso-27B from 0.2% to 70.6%, and the 4B model even reaches 71.6%. In addition, Neso-27B shows strong robustness to various task perturbations, obtaining 67.8% and 68.2% success rates on the Spatial subsets of LIBERO-Plus and LIBERO-PRO, respectively. More surprisingly, although trained only on a single-arm Franka in simulation, it achieves 60.0% zero-shot success rate on the general-pickup task of RoboDojo (dual-arm ARX-X5 in simulation) and succeeds in 12 of 40 trials on four unseen real-robot tasks (OpenARM). This study provides an efficient approach for robot-use agent training, showing promising potential for scaling and generalizing to demanding real-world tasks

▲ 48 • 💬 3 • ⭐ 120 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02557) • [💻 code](https://github.com/molinx-ai/Neso) • [🔗 project](https://molinx.com/research/neso/)

---

**[PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization](https://huggingface.co/papers/2612.02018)**

*Chenxing Jiang, Zihao Yang, Zhaohai Li et al. (22 authors)*

🏢 TongyiLab

A benchmark with three proxy levels evaluates how code agents and omni-reference video models interact in agentic 3D previsualization for controllable video generation.

▲ 43 • 💬 3 • ⭐ 140 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02018) • [💻 code](https://github.com/PrevisWorld/PrevisWorld) • [🔗 project](https://previsworld.github.io/)

---

**[Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games](https://huggingface.co/papers/2612.02332)**

*Weihao Tan, Zhiyuan Hu, Bairen Yi et al. (17 authors)*

We introduce Lumine 2, an open generalist agent that completes full-length modern AAA games in real time and generalizes across seen and unseen worlds. Operating directly from raw pixels to keyboard and mouse actions, Lumine 2 pairs a 24-second recent history with a multi-minute episodic history. Together with a custom serving engine, our Sliding-And-Sawtooth Hybrid (SASH) inference maintains this two-timescale memory over arbitrarily long sessions while running in real time on a single consumer-grade RTX 5090 GPU shared with the game. Trained on over 10,000 hours of gameplay across 134 games, Lumine 2 is, to our knowledge, the first agent to complete the entire main storylines of modern AAA games, finishing Cyberpunk 2077 in 23.7 hours and Marvel's Spider-Man 2 in about 23 hours. Starting from a fresh account, it completes the Mondstadt storyline of Genshin Impact in 14.3 hours. Notably, it also completes the main storyline of the Cyberpunk 2077: Phantom Liberty expansion, which was never seen during training. Beyond these titles, Lumine 2 delivers strong performance and makes hours of meaningful progress across more than 30 additional games spanning diverse genres, including World of Warcraft, Black Myth: Wukong, The Witcher 3, Diablo IV, and Death Stranding 2, as well as unseen titles such as Honkai: Star Rail and Phantom Blade Zero. Our analysis shows that low-level control is no longer the primary bottleneck; instead, recurring failures point to multimodal memory and in-context learning as the next frontier. We openly release the model weights, gameplay data, training recipe, and inference engine as a shared foundation toward multimodal intelligence living in continuous worlds.

▲ 12 • 💬 2 • ⭐ 629 • 4d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02332) • [💻 code](https://github.com/LumineResearch/Lumine2) • [🔗 project](https://www.lumine2-ai.org/)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 12.3k • 🔱 1.2k • 19m ago

---

**[wrong-nebula/forma](https://github.com/wrong-nebula/forma)**

A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 9.2k • 🔱 733 • 55m ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `ai-agent` `desktop-app` `local-ai` `local-llm`

⭐ 6.2k • 🔱 555 • 20m ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 6.0k • 🔱 884 • 11h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 5.6k • 🔱 864 • 54m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office is now part of MRNote → github.com/mrnote-ai/MRNote. The open-source editors closest to Microsoft Office (documents, spreadsheets, presentations, PDF, code) continue there with the MRNote AI workspace: notebooks, canvas, databases, calendar. Copilot edits real Word, Excel and PowerPoint files; MCP for Claude, ChatGPT, Codex.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.1k • 🔱 286 • 1d ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 4.2k • 🔱 401 • 13m ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 4.1k • 🔱 590 • 6h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 3.6k • 🔱 403 • 14h ago

---

**[opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)**

Fast local LLM inference on plain CPUs. No GPU, 8 GB of RAM. OpenAI-compatible server.

`Python` `ai` `avx512` `cpu-inference` `edge-ai` `gguf`

⭐ 3.5k • 🔱 384 • 1d ago

---

---

*Generated by PeekDeck - A glance is all you need*
