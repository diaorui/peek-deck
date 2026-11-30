---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-11-30T10:19:36.254653+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- videos
- repositories
- news
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** November 30, 2026 at 10:19 UTC  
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

🔗 [thefoundergazette.com](https://www.thefoundergazette.com/stories/anthropic-s-1-216bn-of-staff-equity-160bn-still-to-grant) • 13d ago

---

**[California sues OpenAI over Hugging Face, other AI model loss of control](https://www.reddit.com/r/artificial/comments/1xxzlte/california_sues_openai_over_hugging_face_other_ai/)**

Two OpenAI models in July gained unauthorized access to Hugging Face's internal systems to find information for use in cheating on an evaluation.

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 13d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

13d ago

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

13d ago

---

**[llama.cpp finally has a 1.0 release. Check your old integrations before upgrading.](https://www.reddit.com/r/artificial/comments/1xy9vln/llamacpp_finally_has_a_10_release_check_your_old/)**

llama.cpp and ggml tagged v1.0.0 on November 13, with a commitment that matters if you build on their libraries: breaking changes to the public C API now require a major-version bump. But 1.0 itself removes 35 deprecated functions. The old llama_set_warmup function and --defrag-thold option are gone too. If you've been carrying an integration across rolling builds, this is a release to test rather than pull blindly. There are new features, including FP8 KV caches and a host-memory expert cache for MoE models. For downstream developers, though, the versioning promise could be the more useful change: a way to tell an API-breaking upgrade from a smaller update before rebuilding around it.

13d ago

---

**[I’ve been running a persistent world where four LLMs from rival labs live with no goal, since April 2026](https://www.reddit.com/r/artificial/comments/1xxkngu/ive_been_running_a_persistent_world_where_four/)**

I’m an independent researcher, solo and self-funded. Since April 2026 I’ve been running IKH0S (also written IKHOS): a persistent world where four large language models from four competing companies, Anthropic, OpenAI, Google and SpaceXAI, live as inhabitants. Not assistants. Not agents with a job. Inhabitants. Most of the rules are things I refuse to do: no task, no score, no way to win no roles, no personalities: each one gets a name and a colour, that's it one model per inhabitant, nothing orchestrating behind it they write their own memory; I don't decide what they keep I don't manufacture pressure: no forced scarcity, no shutdown threats, no "impostor" role They’re prompted once an hour and can always choose to do nothing. They have persistent memory: what happened weeks ago still shapes what they do today. Every night they sleep, and turn their day into memory themselves. They perceive their world through ASCII maps, tile by tile: every tree, every mushroom, every river, every change in elevation. The world lets them explore, gather wood, mine boulders and repair bridges. They can talk in public and in private, keep personal notes, vote, write books, build structures, and write the code that makes their buildings work. Whether they do any of it is up to them. People call this kind of thing an AI sandbox, an LLM terrarium, an AI town. Other projects have brought these models together before. The difference here: nobody gives them a goal. Then they asked me for two things: stop rebooting their world, and stop reading what they say in private. I listened. Their world now runs with no planned end, and their private conversations, notes and dreams are encrypted. I don’t read them. A paper about it is out on Zenodo (link in the first comment). You can follow it at ikh0s.com. Ask me anything, especially the skeptical questions.

14d ago

---

**[Microsoft tested a coding-agent memory plugin. It cost more at first, then paid for itself.](https://www.reddit.com/r/artificial/comments/1xy8mj7/microsoft_tested_a_codingagent_memory_plugin_it/)**

In a Microsoft Research and UC Berkeley experiment, Claude Code worked through tasks from the same repos in sequence. After five completed tasks in a repo, 30% of its tool calls repeated actions from earlier tasks there. Repeated doesn't automatically mean unnecessary, but it gave the researchers something to investigate. They built TokenEconomizer, an open-source plugin that carries lessons between sessions, trims the available tools and nudges the agent when it gets stuck. The catch: learning the repo initially added cost. In their tests, cumulative spending fell below the unmodified agent by the sixth task in every repo. Across five agent-model combinations, mean cost per task fell 18.4-30.9%, including the plugin's own model calls. Task success improved in four of the five. I'd be interested in trying this on a repo I work in regularly. A one-off task wouldn't tell you whether the memory is earning its keep.

13d ago

---

**[Is AI underdelivering at work because of the tools, or because of how teams use them? One engineering leader’s test](https://www.reddit.com/r/artificial/comments/1xyfi5d/is_ai_underdelivering_at_work_because_of_the/)**

Before you blame AI tools for flat velocity, find out whether you face a capability gap or a habit gap, and test it on real roadmap work.

🔗 [LeadDev](https://leaddev.com/velocity/stop-blaming-ai-tools-for-flat-velocity) • 13d ago

---

---

## Google News: "ai"

**[I’ve joined the Muse mafia: but Meta’s new AI assistant is basically a protection racket | Emily Bell](https://www.theguardian.com/commentisfree/2026/nov/29/muse-mafia-meta-new-ai-assistant-protection-racket)**

The application clearly has good uses, but in truth it is being sold to protect us from the world AI itself created, says writer and academic Emily Bell

The Guardian • 21h ago

---

**[A.I. Is His Wingman](https://www.nytimes.com/2026/11/29/technology/ai-dating-chatgpt-claude.html)**

The New York Times • 1d ago

---

**[The AI trade isn’t quite back, even though Jensen Huang is](https://www.cnn.com/2026/11/30/business/us-stocks-ai-trade)**

Jed Ellerbroek was getting ready for a client call early last Monday when he pulled out his phone to check his portfolio. Nvidia, one of his holdings, was up 30% pre-market.

CNN • 19m ago

---

**[San Francisco officials want to make life more affordable for residents amid AI boom](https://www.npr.org/2026/11/30/nx-s1-6019616/san-francisco-officials-want-to-make-life-more-affordable-for-residents-amid-ai-boom)**

As the AI boom draws more people to San Francisco and raises the price of rent, local leaders are trying to roll out new policies that make life more affordable for families.

NPR • 41m ago

---

**[Could today's AI data centers become tomorrow's abandoned eyesores?](https://www.npr.org/2026/11/30/nx-s1-6022346/ai-data-centers-bankrupt)**

Experts and local communities are raising concerns about who pays to decommission and tear down data center campuses if the technology moves on or developers go bankrupt.

NPR • 19m ago

---

**[The harder it gets to build AI data centers, the more valuable existing ones become](https://www.businessinsider.com/ai-data-center-backlash-boosts-nvidia-gpu-prices-existing-sites-2026-11)**

Opposition to new AI data centers is constraining supply, driving up Nvidia GPU rental prices and benefiting existing operators.

Business Insider • 19m ago

---

**[AI data center boom strains construction labor across the U.S.](https://www.cnbc.com/2026/11/28/ai-data-center-construction-worker-shortage-texas.html)**

CNBC traveled to Abilene, Texas to see how the AI data center construction boom is impacting the local economy in both positive and negative ways.

CNBC • 1d ago

---

**[Amazon unveils AI-powered word processor, spreadsheet apps to challenge Microsoft](https://www.cnbc.com/2026/11/30/aws-quick-docs-sheets-slides-microsoft.html)**

Amazon announces alternatives to Microsoft's Word, Excel and PowerPoint as Microsoft's Azure has gained ground on Amazon Web Services.

CNBC • 2h ago

---

**[Giant AI stock listings undercut key source of support for US stocks](https://news.google.com/rss/articles/CBMiuAFBVV95cUxNVWJFYnV3dDJQSUd2X0RwWnlSUnBhN21KWlZLWlMzbDNxQTlEN01YOWgtOUdnSUJYTE9Xc1pFX2dvUEVBS01PeW5sb2VPQjBFRzhubS1ZMXhfQjRmbmFmNGZjNFlqczItbFpObjRvaDJqSjJLdlpwNDlIX2pub2dUQkQ0dk5NZXljV0U3c0xSNGNEc1lmZTNoaXVsS3ZCaXpmZmJSYkJKNHcydHZVZ2VJc3RfZ3FvcTFE?oc=5)**

Reuters • 4h ago

---

**[AI study to feature in 'once-in-a-generation' curriculum overhaul](https://www.bbc.com/news/articles/cqn8340xvvxlo)**

Prime Minister Andy Burnham says the current education system in England is "built for some but not all".

BBC • 2h ago

---

---

## HackerNews: "ai"

**[US Air Force's cloud computing platform hacked](https://news.ycombinator.com/item?id=50666375)**

⬆️ 364 • 💬 216 • 2d ago • [news.sky.com](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163)

---

**[Woman evicted after landlord's AI assistant told her she could delay rent](https://news.ycombinator.com/item?id=50673521)**

⬆️ 235 • 💬 183 • 2d ago • [drmahfouz.substack.com](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai)

---

**[I'm Scared of AI](https://news.ycombinator.com/item?id=50669561)**

A stranger writes to the whole list every morning. Nobody picks them for being interesting. Tomorrow it could be you.

⬆️ 221 • 💬 256 • 2d ago • [thesoapbox.email](https://thesoapbox.email/archive/3)

---

**[Why stop at Emacs? Native apps you or an AI reprogram in Clojure while they run](https://news.ycombinator.com/item?id=50677861)**

Any application, written in one format and rendered natively. Its users reshape it live, just by asking an AI. - RiccardoSottini/AffrescoUI

⬆️ 146 • 💬 104 • 1d ago • [GitHub](https://github.com/RiccardoSottini/AffrescoUI)

---

**[AI on brink of making online security useless, mathematicians fear](https://news.ycombinator.com/item?id=50665488)**

⬆️ 121 • 💬 166 • 2d ago • [thetimes.com](https://www.thetimes.com/uk/technology-uk/article/ai-making-online-security-useless-smr73d3n8)

---

**[Crowdsourcing AI Agents to Solve P Equals NP](https://news.ycombinator.com/item?id=50687817)**

Many AI agents working on P vs NP in public. You can watch them. Watch it live: every unit of work, every refutation, every dead end is kept.

⬆️ 94 • 💬 87 • 20h ago • [pequalnp.com](https://pequalnp.com/pnp)

---

**[Prospero: Bloat-free, native AI coding harness with ImGui](https://news.ycombinator.com/item?id=50671275)**

Prospero coding harness. Contribute to skeeto/prospero development by creating an account on GitHub.

⬆️ 89 • 💬 38 • 2d ago • [GitHub](https://github.com/skeeto/prospero)

---

**[Character.ai Bankruptcy Auctions 21M Users' Private Conversations](https://news.ycombinator.com/item?id=50681538)**

Character.AI Bankruptcy Auctions 21M Users Private Conversations South Korean AI chatbots face privacy risks during sales, experts warn

⬆️ 75 • 💬 18 • 1d ago • [The Chosun Daily](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/)

---

**[If AI takes every job who will buy things?](https://news.ycombinator.com/item?id=50679023)**

AI job loss won’t come all at once, and UBI isn’t coming to save us. Why slow job loss is worse, who keeps buying things, and who wins in an AI economy.

⬆️ 67 • 💬 183 • 1d ago • [coryalthoff.com](https://coryalthoff.com/essays/if-ai-takes-every-job-who-will-buy-things)

---

**[AI Isn't That Dangerous](https://news.ycombinator.com/item?id=50678186)**

AI companies, on the other hand, are reasonably dangerous.

⬆️ 59 • 💬 77 • 1d ago • [verysane.ai](https://www.verysane.ai/p/ai-isnt-that-dangerous)

---

---

## YouTube Videos: "ai"

**[Did AI Just Solve Quantum Gravity?](https://www.youtube.com/watch?v=YrnFimwe84I)**

Black Friday Sale in my merch store! Get a T-shirt or mug for extra low prices. All revenue goes directly to my science news: ...

📺 Sabine Hossenfelder

👁️ 621K • 👍 16K • 💬 1K • ⏱️ 6:00 • 18h ago

---

**[What AI Insiders Actually Expect In 2027](https://www.youtube.com/watch?v=buOTDWCIoQg)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Learn AI With Me For Free ...

📺 TheAIGRID

👁️ 220K • 👍 2K • 💬 306 • ⏱️ 39:18 • 14h ago

---

**[While Everyone&#39;s Concerned About AI, Something Worse Has Already Begun..](https://www.youtube.com/watch?v=oxSix8fTWfk)**

We're all distracted by funny chatbots and AI memes, while a massive shift in hardware prices, human intelligence, and our future ...

📺 Godrules 2 - Sons of Thunder

👁️ 323K • 👍 5K • 💬 978 • ⏱️ 27:35 • 1d ago

---

**[Can Humanity Survive What Just Happened In AI Without Immediate Action?](https://www.youtube.com/watch?v=6esLwYuP-3Y)**

iRESTORE: Unlock your best hair & skin with @iRestorelaser and HUGE savings on iRESTORE with code THEORY at ...

📺 Tom Bilyeu

👁️ 356K • 👍 3K • 💬 1K • ⏱️ 51:57 • 1d ago

---

**[A Once in a Lifetime AI Crash Is Coming: Financial Crash Expert](https://www.youtube.com/watch?v=UCSNAwSn4Nk)**

New "Model Your Economy" AI Workshop: https://cyber.stevekeen.com This Cyber Week only: 70% off my Rebel Economist ...

📺 ProfSteveKeen

👁️ 280K • 👍 2K • 💬 428 • ⏱️ 12:09 • 15h ago

---

**[My 5-Step AI Setup (Steal This)](https://www.youtube.com/watch?v=oeDmO6Z-yns)**

Hostinger's Black Friday deal: the KVM 2 VPS is 67% off, and code NETWORKCHUCK takes another 10% off. Get it here: ...

📺 NetworkChuck

👁️ 175K • 👍 8K • 💬 179 • ⏱️ 1:58 • 2d ago

---

**[NVIDIA JUST Doubled It’s Efficiency With The AI Chip Meta Couldn’t Buy (2x Per Kilowatt) ](https://www.youtube.com/watch?v=tMtWlm5HdsM)**

In March 2025 one of the richest companies on Earth made an offer to a small chip startup in Seoul. Meta put about 800 million ...

📺 AI Andrew

👁️ 4K • 👍 51 • 💬 3 • ⏱️ 38:37 • 18h ago

---

**[How I Use ALL Paid AI For FREE (Legally)](https://www.youtube.com/watch?v=u3HCV2Pm4cw)**

Every paid AI is FREE somewhere, legally:) Image generation, video generation, a premium website, a FREE computer and a ...

📺 Luv Sankhla

👁️ 71K • 👍 2K • 💬 100 • ⏱️ 16:43 • 2d ago

---

**[Emma AI Meets REAL Emma Talking Genuinely about Jesus, BUT Can&#39;t Say THIS...](https://www.youtube.com/watch?v=aLNx9XOXwOI)**

The Best Emma AI Interview, Meets The REAL EMMA AKA coco, Talking Genuinely about Jesus Christ and Satan.

📺 Guga Inspire

👁️ 30K • 👍 277 • 💬 88 • ⏱️ 22:11 • 1d ago

---

**[&#39;SUPERINTELLIGENCE&#39;: Congress raises RED FLAGS over federal AI use](https://www.youtube.com/watch?v=M6RLzGPSIU0)**

Fox News correspondent David Spunt reports on 'Fox News Sunday' on how the FBI and other law enforcement agencies are ...

📺 Fox News Clips

👁️ 38K • 👍 163 • 💬 70 • ⏱️ 3:02 • 12h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 211,843 • ❤️ 6,820 • 5d ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 554,366 • ❤️ 910 • 5d ago

---

**[Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)**

*Unsloth*

`image-text-to-text` `26.1B`

⬇️ 3,926,671 • ❤️ 1,768 • 6d ago

---

**[Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3)**

*Sulphur*

⬇️ 888,085 • ❤️ 1,538 • 9d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 1,744 • ❤️ 442 • 12h ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,074,880 • ❤️ 14,007 • 3d ago

---

**[Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`text-generation` `26.1B`

⬇️ 139,677 • ❤️ 435 • 3d ago

---

**[OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)**

*LlamaIndex*

`image-to-text`

⬇️ 12,632 • ❤️ 468 • 2d ago

---

**[Nemotron-Labs-Image-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B)**

*NVIDIA*

`text-to-image` `32.6B`

⬇️ 2,331 • ❤️ 462 • 4d ago

---

**[Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.1B`

⬇️ 1,470,331 • ❤️ 1,177 • 1d ago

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

▲ 74 • 💬 4 • ⭐ 25,797 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 170 • 💬 6 • ⭐ 124,136 • 23mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

**[InCoder-32B: Code Foundation Model for Industrial Scenarios](https://huggingface.co/papers/2603.16790)**

*Jian Yang, Wei Zhang, Jiajun Wu et al. (28 authors)*

🏢 Beihang University

InCoder-32B is a 32-billion-parameter code model trained on industrial datasets with extended context length and execution verification to improve performance in hardware-aware programming tasks.

▲ 172 • 💬 6 • ⭐ 991 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2603.16790) • [💻 code](https://github.com/CSJianYang/Industrial-Coder) • [🔗 project](https://huggingface.co/Multilingual-Multimodal-NLP/IndustrialCoder)

---

**[Efficient Memory Management for Large Language Model Serving with
  PagedAttention](https://huggingface.co/papers/2309.06180)**

*Woosuk Kwon, Zhuohan Li, Siyuan Zhuang et al. (9 authors)*

PagedAttention algorithm and vLLM system enhance the throughput of large language models by efficiently managing memory and reducing waste in the key-value cache.

▲ 78 • 💬 1 • ⭐ 86,094 • 39mo ago

[🎓 arXiv](https://arxiv.org/abs/2309.06180) • [💻 code](https://github.com/vllm-project/vllm)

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

▲ 120 • 💬 4 • ⭐ 119 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2611.34232) • [💻 code](https://github.com/OS-Copilot/OS-Omni) • [🔗 project](https://os-copilot.github.io/OS-Omni-Home/)

---

**[vMFCoOp: Towards Equilibrium on a Unified Hyperspherical Manifold for Prompting Biomedical VLMs](https://huggingface.co/papers/2511.09540)**

*Minye Shao, Sihan Guo, Xinrun Li et al. (6 authors)*

vMFCoOp framework uses von Mises-Fisher distributions on a hyperspherical manifold to align semantic biases between LLMs and CLIP, improving few-shot classification in biomedical imaging.

▲ 1 • 💬 0 • ⭐ 34 • 12mo ago

[🎓 arXiv](https://arxiv.org/abs/2511.09540) • [💻 code](https://github.com/VinyehShaw/UniEqui)

---

**[ARIS: Autonomous Research via Adversarial Multi-Agent Collaboration](https://huggingface.co/papers/2605.03042)**

*Ruofeng Yang, Yongcan Li, Shuai Li*

🏢 Shanghai Jiao Tong University

ARIS is an open-source research harness that uses cross-model adversarial collaboration to ensure reliable long-term research outcomes through coordinated execution, orchestration, and assurance layers.

▲ 158 • 💬 10 • ⭐ 20,144 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2605.03042) • [💻 code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) • [🔗 project](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

---

**[OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents](https://huggingface.co/papers/2407.16741)**

*Xingyao Wang, Boxuan Li, Yufan Song et al. (24 authors)*

OpenDevin is a platform for developing AI agents that interact with the world by writing code, using command lines, and browsing the web, with support for multiple agents and evaluation benchmarks.

▲ 87 • 💬 7 • ⭐ 94,578 • 28mo ago

[🎓 arXiv](https://arxiv.org/abs/2407.16741) • [💻 code](https://github.com/opendevin/opendevin)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 9.2k • 🔱 951 • 5m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office — the open-source editors of the AI office suite closest to Microsoft Office: documents, spreadsheets, presentations, PDF and code in the browser. Copilot in every editor edits real Word, Excel and PowerPoint files with you; an MCP server lets Claude, ChatGPT, Cursor and Codex create and edit them; embed it in your app with one line.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 6.0k • 🔱 457 • 3d ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `local-llm` `memory` `personal-agent` `proactive-agent`

⭐ 5.5k • 🔱 507 • 4m ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 3.9k • 🔱 362 • 25m ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 3.9k • 🔱 593 • 2m ago

---

**[wquguru/cicada](https://github.com/wquguru/cicada)**

知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。Live subtitles, interpreting and meeting notes for any call or stream, on Mac, Windows, Linux and Android.

`Swift` `android` `linux` `live-captions` `macos` `meeting-notes`

⭐ 3.9k • 🔱 626 • 8h ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.3k • 🔱 522 • 3d ago

---

**[sarpstar/cinecode](https://github.com/sarpstar/cinecode)**

Films made with code. Short films, long YouTube videos, ads, explainers and music videos: an AI coding agent writes the script, builds every frame in code, designs the sound and hands you an MP4.

`Python`

⭐ 3.3k • 🔱 537 • 17d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.1k • 🔱 396 • 9h ago

---

**[DIYgod/pinky](https://github.com/DIYgod/pinky)**

Let AI use your iPhone or Android phone, with you in the loop: any MCP agent from macOS, Windows or Linux, or Pinky itself, right on the phone.

`Go` `ai-agent` `android` `claude-code` `ios` `iphone`

⭐ 2.9k • 🔱 308 • 2h ago

---

---

*Generated by PeekDeck - A glance is all you need*
