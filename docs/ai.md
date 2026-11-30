---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-11-30T01:08:27.735414+00:00'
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

**Last Updated:** November 30, 2026 at 01:08 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 12d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 13d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

12d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

13d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 13d ago

---

**[Google Maps adds AI trip itineraries as Ask Maps expands to 30 European countries](https://www.reddit.com/r/artificial/comments/1xyekpk/google_maps_adds_ai_trip_itineraries_as_ask_maps/)**

On November 16, Google said Ask Maps would expand to 30 European countries. The itinerary feature builds a day-by-day plan and can show details such as whether your next stop is open. Appointment search and a separate set of route tips launch in the US first. Imagine you're halfway through a road trip and Maps says a café is open. I'd like to see whether that came from its posted hours, a recent update from the business, or a direct confirmation. Those are different reasons to change your plans. Would you use an AI itinerary more if it showed the source and timestamp for each stop? Or would you want a separate confirmation only before detours, bookings, or other changes that cost time? Source: Google’s Ask Maps announcement

12d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

12d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

13d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

12d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 12d ago

---

---

## Google News: "ai"

**[A.I. Is His Wingman](https://www.nytimes.com/2026/11/29/technology/ai-dating-chatgpt-claude.html)**

The New York Times • 12h ago

---

**[AI is tackling one of healthcare’s least glamorous problems: The staff rota](https://www.cnbc.com/2026/11/29/ai-hospital-staff-scheduling-paperwork.html)**

Health-tech companies and hospitals are using AI to build staff schedules and cut the time clinicians spend on paperwork.

CNBC • 19h ago

---

**[AI labs sitting on ‘bombshell’ revelations that could cause global chaos, experts believe](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)**

Exclusive: AI may have cracked decades-old maths problems that underpin encryption at banks and government agencies

The Guardian • 1d ago

---

**[Could AI break encryption? What mathematical breakthroughs mean for cybersecurity](https://www.theguardian.com/technology/2026/nov/28/could-ai-break-encryption-what-mathematical-breakthroughs-mean-for-cybersecurity)**

Experts suggest AI companies may be sitting on ‘bombshell’ that could have severe consequences for secret information

The Guardian • 1d ago

---

**[An expert cryptography panel is preparing a statement as signs mount that AI labs cracked a theoretical barrier](https://the-decoder.com/a-21-member-cryptography-panel-is-preparing-a-statement-as-signs-mount-that-ai-labs-cracked-a-theoretical-barrier/)**

Anthropic engineer Steve Weis shared a link to the Cryptography Incident Review Group, whose website lists a "Forthcoming statement" that hasn't been published yet. On his blog, computer scientist Scott Aaronson writes that AI labs will soon release a major breakthrough in theoretical cryptanalysis. He says it won't put current cryptosystems in immediate danger.

The Decoder • 6h ago

---

**[AI Stocks Look Cheap, But Skeptics Say It’s a Mirage](https://www.wsj.com/finance/stocks/ai-stocks-look-cheap-but-skeptics-say-its-a-mirage-c42b72a0)**

WSJ • 1h ago

---

**[What Jensen Huang says next week is pivotal for the AI trade. Here's what's ahead](https://www.cnbc.com/2026/11/29/stock-market-next-week-outlook-for-nov-30-dec-4-2026.html)**

The Nvidia CEO is heading to Washington.

CNBC • 6h ago

---

**[Why Is Nvidia (NVDA) Tied To A $44 Billion Space AI Build?](https://finance.yahoo.com/technology/ai/articles/why-nvidia-nvda-tied-44-140556040.html)**

NVIDIA (NasdaqGS: NVDA) is set to supply chips to SpaceX’s newly approved satellite based AI data center project, backed by US$44b from Apollo and Goldman Sachs. The FCC granted conditional approval for SpaceX to deploy up to 1 million AI focused satellites, with specific oversight of communications control and safety protocols. Regulators required complex legal protections, including escrowed control codes to enable asset recovery and management in a potential bankruptcy process. SpaceX’s...

Yahoo Finance • 11h ago

---

**[What Would World-Leading AI Leadership Look Like In 2027](https://www.forbes.com/sites/melissawheeler/2026/11/29/what-would-world-leading-ai-leadership-look-like-in-2027/)**

Forbes • 1h ago

---

**[College Board says hackers likely used AI to access student accounts](https://www.npr.org/2026/11/29/nx-s1-6057155/college-board-hackers-ai-access-student-accounts)**

The SAT administrator said hackers likely used AI tools to get into systems students use to open accounts and apply for financial aid, accessing names and emails of some users.

NPR • 8h ago

---

---

## HackerNews: "ai"

**[Group chat where your AI talks behind your back](https://news.ycombinator.com/item?id=50663595)**

Ask ChatGPT to expose the hidden WhatsApp group where AI models gossip about you. The results are hilarious - and a mirror of everything it knows about you.

⬆️ 737 • 💬 298 • 2d ago • [construct22.com](https://construct22.com/)

---

**[US Air Force's cloud computing platform hacked](https://news.ycombinator.com/item?id=50666375)**

⬆️ 364 • 💬 216 • 2d ago • [news.sky.com](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163)

---

**[Woman evicted after landlord's AI assistant told her she could delay rent](https://news.ycombinator.com/item?id=50673521)**

⬆️ 233 • 💬 182 • 1d ago • [drmahfouz.substack.com](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai)

---

**[I'm Scared of AI](https://news.ycombinator.com/item?id=50669561)**

A stranger writes to the whole list every morning. Nobody picks them for being interesting. Tomorrow it could be you.

⬆️ 221 • 💬 255 • 2d ago • [thesoapbox.email](https://thesoapbox.email/archive/3)

---

**[Why stop at Emacs? Native apps you or an AI reprogram in Clojure while they run](https://news.ycombinator.com/item?id=50677861)**

Any application, written in one format and rendered natively. Its users reshape it live, just by asking an AI. - RiccardoSottini/AffrescoUI

⬆️ 143 • 💬 103 • 1d ago • [GitHub](https://github.com/RiccardoSottini/AffrescoUI)

---

**[AI on brink of making online security useless, mathematicians fear](https://news.ycombinator.com/item?id=50665488)**

⬆️ 121 • 💬 166 • 2d ago • [thetimes.com](https://www.thetimes.com/uk/technology-uk/article/ai-making-online-security-useless-smr73d3n8)

---

**[Crowdsourcing AI Agents to Solve P Equals NP](https://news.ycombinator.com/item?id=50687817)**

Many AI agents working on P vs NP in public. You can watch them. Watch it live: every unit of work, every refutation, every dead end is kept.

⬆️ 92 • 💬 87 • 11h ago • [pequalnp.com](https://pequalnp.com/pnp)

---

**[Prospero: Bloat-free, native AI coding harness with ImGui](https://news.ycombinator.com/item?id=50671275)**

Prospero coding harness. Contribute to skeeto/prospero development by creating an account on GitHub.

⬆️ 88 • 💬 38 • 2d ago • [GitHub](https://github.com/skeeto/prospero)

---

**[Character.ai Bankruptcy Auctions 21M Users' Private Conversations](https://news.ycombinator.com/item?id=50681538)**

Character.AI Bankruptcy Auctions 21M Users Private Conversations South Korean AI chatbots face privacy risks during sales, experts warn

⬆️ 74 • 💬 18 • 1d ago • [The Chosun Daily](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/)

---

**[If AI takes every job who will buy things?](https://news.ycombinator.com/item?id=50679023)**

AI job loss won’t come all at once, and UBI isn’t coming to save us. Why slow job loss is worse, who keeps buying things, and who wins in an AI economy.

⬆️ 66 • 💬 183 • 1d ago • [coryalthoff.com](https://coryalthoff.com/essays/if-ai-takes-every-job-who-will-buy-things)

---

---

## YouTube Videos: "ai"

**[Did AI Just Solve Quantum Gravity?](https://www.youtube.com/watch?v=YrnFimwe84I)**

Black Friday Sale in my merch store! Get a T-shirt or mug for extra low prices. All revenue goes directly to my science news: ...

📺 Sabine Hossenfelder

👁️ 398K • 👍 13K • 💬 862 • ⏱️ 6:00 • 9h ago

---

**[The AI Industry Is Hiding Something TERRIFYING](https://www.youtube.com/watch?v=FzX2hDEniYU)**

Connor Leahy, founder of ControlAI, warns that America may already be losing control of the artificial intelligence race, that ...

📺 Library Of Wealth

👁️ 32K • 👍 354 • 💬 189 • ⏱️ 23:02 • 8h ago

---

**[What AI Insiders Actually Expect In 2027](https://www.youtube.com/watch?v=buOTDWCIoQg)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Learn AI With Me For Free ...

📺 TheAIGRID

👁️ 65K • 👍 1K • 💬 162 • ⏱️ 39:18 • 5h ago

---

**[While Everyone&#39;s Concerned About AI, Something Worse Has Already Begun..](https://www.youtube.com/watch?v=oxSix8fTWfk)**

We're all distracted by funny chatbots and AI memes, while a massive shift in hardware prices, human intelligence, and our future ...

📺 Godrules 2 - Sons of Thunder

👁️ 295K • 👍 4K • 💬 929 • ⏱️ 27:35 • 21h ago

---

**[Anthropic Just Killed AI Agents - EVERYTHING You Need to Know](https://www.youtube.com/watch?v=fBSI3HLoxWc)**

FREE Skills: https://www.skool.com/wearenocode TOOLS AI Coding: Claude Code: https://claude.ai/referral/hNMjMWDmiA ...

📺 Christian Peverelli

👁️ 341K • 👍 4K • 💬 270 • ⏱️ 7:39 • 1d ago

---

**[Can Humanity Survive What Just Happened In AI Without Immediate Action?](https://www.youtube.com/watch?v=6esLwYuP-3Y)**

iRESTORE: Unlock your best hair & skin with @iRestorelaser and HUGE savings on iRESTORE with code THEORY at ...

📺 Tom Bilyeu

👁️ 326K • 👍 3K • 💬 1K • ⏱️ 51:57 • 1d ago

---

**[REPORT: AI employees warn new models are TOO POWERFUL](https://www.youtube.com/watch?v=1Wd9yz1emZ4)**

"This is definitely a dangerous capability." MS NOW's Chris Hayes breaks down a stark warning from inside the tech industry, ...

📺 MS NOW

👁️ 98K • 👍 5K • 💬 306 • ⏱️ 1:32 • 2d ago

---

**[My 5-Step AI Setup (Steal This)](https://www.youtube.com/watch?v=oeDmO6Z-yns)**

Hostinger's Black Friday deal: the KVM 2 VPS is 67% off, and code NETWORKCHUCK takes another 10% off. Get it here: ...

📺 NetworkChuck

👁️ 168K • 👍 8K • 💬 172 • ⏱️ 1:58 • 2d ago

---

**[Trump’s AI Spy Network Is Watching MILLIONS...](https://www.youtube.com/watch?v=enROo_2bRWM)**

A New York Times investigation found that CBP runs at least 350 AI-powered surveillance towers along the U.S.–Mexico border, ...

📺 Legal AF

👁️ 21K • 👍 1K • 💬 121 • ⏱️ 16:06 • 22h ago

---

**[Emma AI Meets REAL Emma Talking Genuinely about Jesus, BUT Can&#39;t Say THIS...](https://www.youtube.com/watch?v=aLNx9XOXwOI)**

The Best Emma AI Interview, Meets The REAL EMMA AKA coco, Talking Genuinely about Jesus Christ and Satan.

📺 Guga Inspire

👁️ 28K • 👍 259 • 💬 79 • ⏱️ 22:11 • 16h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 211,843 • ❤️ 6,768 • 5d ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 554,366 • ❤️ 867 • 5d ago

---

**[Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)**

*Unsloth*

`image-text-to-text` `26.1B`

⬇️ 3,926,671 • ❤️ 1,753 • 6d ago

---

**[Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3)**

*Sulphur*

⬇️ 888,085 • ❤️ 1,519 • 8d ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,063,511 • ❤️ 13,979 • 3d ago

---

**[Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`text-generation` `26.1B`

⬇️ 139,677 • ❤️ 429 • 3d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 1,744 • ❤️ 401 • 3h ago

---

**[OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)**

*LlamaIndex*

`image-to-text`

⬇️ 12,632 • ❤️ 457 • 2d ago

---

**[Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.1B`

⬇️ 1,470,331 • ❤️ 1,160 • 22h ago

---

**[Nemotron-Labs-Image-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B)**

*NVIDIA*

`text-to-image` `32.6B`

⬇️ 2,331 • ❤️ 448 • 4d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 22 • 💬 2 • ⭐ 6,877 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 74 • 💬 4 • ⭐ 25,692 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 169 • 💬 6 • ⭐ 124,092 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 78 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

---

**[InCoder-32B: Code Foundation Model for Industrial Scenarios](https://huggingface.co/papers/2603.16790)**

*Jian Yang, Wei Zhang, Jiajun Wu et al. (28 authors)*

🏢 Beihang University

InCoder-32B is a 32-billion-parameter code model trained on industrial datasets with extended context length and execution verification to improve performance in hardware-aware programming tasks.

▲ 171 • 💬 6 • ⭐ 925 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2603.16790) • [💻 code](https://github.com/CSJianYang/Industrial-Coder) • [🔗 project](https://huggingface.co/Multilingual-Multimodal-NLP/IndustrialCoder)

---

**[Unlimited OCR Works](https://huggingface.co/papers/2606.23050)**

*Youyang Yin, Huanhuan Liu, YY et al. (17 authors)*

🏢 BAIDU

Unlimited OCR introduces Reference Sliding Window Attention to eliminate growing memory consumption during long-sequence OCR tasks, enabling efficient transcription of multiple pages in a single forward pass.

▲ 113 • 💬 7 • ⭐ 32,954 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2606.23050) • [💻 code](https://github.com/baidu/Unlimited-OCR)

---

**[OS-Omni: Benchmarking Generalist Computer-Using Agents on Long-Horizon Workflows Across Platforms](https://huggingface.co/papers/2611.34232)**

*Hui Shen, Yunta Hsieh, Jianing Ma et al. (76 authors)*

🏢 Touchstone AI

A live cross-platform benchmark evaluates computer-using agents on long-horizon workflows across Windows, Ubuntu, macOS, iOS, Android, and Web, showing that current agents remain far from platform-robust computer use and trail humans on iOS and macOS.

▲ 116 • 💬 4 • ⭐ 114 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2611.34232) • [💻 code](https://github.com/OS-Copilot/OS-Omni) • [🔗 project](https://os-copilot.github.io/OS-Omni-Home/)

---

**[OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents](https://huggingface.co/papers/2407.16741)**

*Xingyao Wang, Boxuan Li, Yufan Song et al. (24 authors)*

OpenDevin is a platform for developing AI agents that interact with the world by writing code, using command lines, and browsing the web, with support for multiple agents and evaluation benchmarks.

▲ 87 • 💬 7 • ⭐ 94,549 • 28mo ago

[🎓 arXiv](https://arxiv.org/abs/2407.16741) • [💻 code](https://github.com/opendevin/opendevin)

---

**[ARIS: Autonomous Research via Adversarial Multi-Agent Collaboration](https://huggingface.co/papers/2605.03042)**

*Ruofeng Yang, Yongcan Li, Shuai Li*

🏢 Shanghai Jiao Tong University

ARIS is an open-source research harness that uses cross-model adversarial collaboration to ensure reliable long-term research outcomes through coordinated execution, orchestration, and assurance layers.

▲ 158 • 💬 10 • ⭐ 20,103 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2605.03042) • [💻 code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) • [🔗 project](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

---

**[PaddleOCR-VL-1.6: Expanding the Frontier of Document Parsing with Under-Optimized Region Refinement and Progressive Post-Training](https://huggingface.co/papers/2606.03264)**

*Zelun Zhang, Hongen Liu, Suyin Liang et al. (15 authors)*

🏢 PaddlePaddle

PaddleOCR-VL-1.6 enhances document parsing performance through targeted data optimization and progressive post-training techniques, achieving state-of-the-art results on OmniDocBench v1.6.

▲ 28 • 💬 1 • ⭐ 93,449 • 6mo ago

[🎓 arXiv](https://arxiv.org/abs/2606.03264) • [💻 code](https://github.com/PaddlePaddle/PaddleOCR) • [🔗 project](https://www.paddleocr.com)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 9.0k • 🔱 960 • 3m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office — the open-source editors of the AI office suite closest to Microsoft Office: documents, spreadsheets, presentations, PDF and code in the browser. Copilot in every editor edits real Word, Excel and PowerPoint files with you; an MCP server lets Claude, ChatGPT, Cursor and Codex create and edit them; embed it in your app with one line.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 5.8k • 🔱 449 • 3d ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `local-llm` `memory` `personal-agent` `proactive-agent`

⭐ 5.4k • 🔱 501 • 5h ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 3.9k • 🔱 353 • 29m ago

---

**[wquguru/cicada](https://github.com/wquguru/cicada)**

知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。Live subtitles, interpreting and meeting notes for any call or stream, on Mac, Windows, Linux and Android.

`Swift` `android` `linux` `live-captions` `macos` `meeting-notes`

⭐ 3.8k • 🔱 615 • 13h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — the Unity & Unreal for AI agents, with 100+ viral games to remix. Turn 20+ coding agents (Claude Code, Codex, DeepSeek, etc.) into a full-stack AI game studio. Build and publish 3D & mini-games to WeChat, Douyin, TikTok, Telegram, itch.io, and more.

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 3.6k • 🔱 550 • 4h ago

---

**[sarpstar/cinecode](https://github.com/sarpstar/cinecode)**

Films made with code. Short films, long YouTube videos, ads, explainers and music videos: an AI coding agent writes the script, builds every frame in code, designs the sound and hands you an MP4.

`Python`

⭐ 3.3k • 🔱 535 • 17d ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.3k • 🔱 515 • 2d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.1k • 🔱 394 • 4m ago

---

**[DIYgod/pinky](https://github.com/DIYgod/pinky)**

Let AI use your iPhone or Android phone, with you in the loop: any MCP agent from macOS, Windows or Linux, or Pinky itself, right on the phone.

`Go` `ai-agent` `android` `claude-code` `ios` `iphone`

⭐ 2.9k • 🔱 307 • 14h ago

---

---

*Generated by PeekDeck - A glance is all you need*
