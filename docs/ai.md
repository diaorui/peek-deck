---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-11-30T23:33:15.166814+00:00'
url: https://peekdeck.ruidiao.dev/ai.html
markdown_url: https://peekdeck.ruidiao.dev/ai.md
widgets: 7
data_types:
- social
- news
- repositories
- videos
---

# Artificial Intelligence Dashboard

AI news, discussions, and developments

**Last Updated:** November 30, 2026 at 23:33 UTC  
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

🔗 [CNBC](https://www.cnbc.com/2026/11/16/openai-california-bonta-ai-lawsuit.html) • 14d ago

---

**[Cloudflare open-sourced its browser for AI agents - it runs without Chromium](https://www.reddit.com/r/artificial/comments/1xya7o1/cloudflare_opensourced_its_browser_for_ai_agents/)**

Cloudflare has open-sourced Kitesurf, the browser engine behind its Browser Run product. Instead of driving Chromium, Kitesurf parses HTML, applies CSS, runs page JavaScript and renders screenshots on Cloudflare Workers, without a browser container. It speaks the Chrome DevTools Protocol, so Puppeteer-style clients can connect to it. The November 13 release includes the engine and a CLI under Apache 2.0. You can run it locally or deploy an instance on your own Cloudflare account. Cloudflare calls it a lightweight browser for agents, not a general Chromium replacement. That's the compatibility question I'd want answered before switching: can it finish the same flows my agent handles in Chromium, especially on JavaScript-heavy sites?

13d ago

---

**[the US is picking AI "national champions" while china is at APEC preaching free trade. did everyone swap scripts?](https://www.reddit.com/r/artificial/comments/1xxy9a2/the_us_is_picking_ai_national_champions_while/)**

wsj says commerce is about to name 20+ ai companies (nvidia, openai, anthropic, microsoft, amazon) as "national champions": faster export licenses, government backing abroad, federal financing. that's straight up industrial policy. meanwhile china, as apec chair, is calling for free trade and a wto-centered system, and its foreign ministry says export controls "serve no party's interests". capitalist us doing state champions, socialist china defending free trade. world's gone a bit mad. https://thenextweb.com/news/ai-national-champions-nvidia-openai-anthropic-trump https://www.straitstimes.com/asia/east-asia/apec-chair-china-calls-for-upholding-free-trade-at-online-ministerial-meet

14d ago

---

**[Survey of 268 early-career mathematicians: 7 in 10 say AI has made them less likely to stay in math](https://www.reddit.com/r/artificial/comments/1xxqt45/survey_of_268_earlycareer_mathematicians_7_in_10/)**

A survey of 268 graduate students and postdocs reveals researchers are unsure of their future in mathematics and uneasy about using AI—the very technology they fear

🔗 [Scientific American](https://www.scientificamerican.com/article/math-students-fear-ai-will-take-their-jobs-theyre-using-it-anyway/) • 14d ago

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

**[Anthropic climbs above $100 for first time since debut as Amodei calls for AI curbs](https://www.cnbc.com/2026/11/30/anthropic-delays-ai-model-pretraining-january.html)**

Anthropic CEO Dario Amodei published an essay outlining five principles that could serve as a basis for potential AI legislation.

CNBC • 8h ago

---

**[Aki Avni’s AI Microdrama Deal Tests A New Model For Talent Licensing](https://www.forbes.com/sites/maureenkerr/2026/11/30/aki-avnis-ai-microdrama-deal-tests-a-new-model-for-talent-licensing/)**

Forbes • 17m ago

---

**[Apple makes big move for Siri AI: Here’s what’ll happen](https://news.google.com/rss/articles/CBMioAFBVV95cUxNTWFWNkpNUkRRNm9fV2RhQ1RFWDM1dnI4ODBmbHRDQkllSXZodzZkVkIwcDNSMVBrMlBaZ25FNGMybTRPNUVfc2lxY3NSREJTcWZBZWlSNVNQN1JoaURiaVJOWFdPWFJpVG5tb1FrMXZURTdPeE9aZjlHQmxSLXE4NUZvMVdodkhiSjlVak8wNEZrMWZ6RGs5RVdURzV2LXVI?oc=5)**

OregonLive.com • 33m ago

---

**[Apple’s improving Siri AI responses through licensing deals with several news publishers](https://news.google.com/rss/articles/CBMiggFBVV95cUxPTk51bjV0dm5VbXUxc0VrREpDX0hPXzVXaHJlMHcyUUV5SnExcFhjMks4MndlQ29Ocjh0d0Y2ZlhBNnZLTzhZX2FHbURUSXJwSWJWNGF3cVhncUxMTWxYM2hSQ3pGUUlqXzRsbTlWOURjb1o4TlVsOGI1X0V3ekkwV2J3?oc=5)**

The Verge • 8h ago

---

**[Apple taps news publishers to power responses from Siri AI](https://www.reuters.com/business/retail-consumer/apple-taps-news-publishers-power-responses-siri-ai-2026-11-30/)**

Reuters • 7h ago

---

**[SpaceX Rebrands Cursor As Grok Build in Its Push to Own AI Coding](https://www.businessinsider.com/spacex-rebrands-cursor-as-grokbuild-push-to-own-ai-coding-2026-11)**

SpaceX has folded Cursor into Grok Build following its $60 billion acquisition in August in a push to dominate AI coding.

Business Insider • 25m ago

---

**[AI Stocks Look Cheap, but Skeptics Say It’s a Mirage](https://www.wsj.com/finance/stocks/ai-stocks-look-cheap-but-skeptics-say-its-a-mirage-c42b72a0)**

WSJ • 23h ago

---

**['Fast Money' traders talks if the AI trade is back on track](https://www.cnbc.com/video/2026/11/30/fast-money-traders-talks-if-the-ai-trade-is-back-on-track.html)**

The 'Fast Money' traders talks if the AI trade is back on track.

CNBC • 58m ago

---

**[Wall St. Loses Ground for Third Straight Month as A.I. Trade Unravels](https://www.nytimes.com/2026/11/30/business/stocks-sp500-tech-october.html)**

The New York Times • 11h ago

---

**[EXCLUSIVE: Anthropic plans announcement around the security of post-quantum encryption, sources say](https://www.reuters.com/technology/anthropic-plans-announcement-around-security-post-quantum-encryption-sources-say-2026-11-30/)**

Reuters • 46m ago

---

---

## HackerNews: "ai"

**[Woman evicted after landlord's AI assistant told her she could delay rent](https://news.ycombinator.com/item?id=50673521)**

⬆️ 235 • 💬 185 • 2d ago • [drmahfouz.substack.com](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai)

---

**[CrowdGPT – A Collaboratively Trained AI](https://news.ycombinator.com/item?id=50705136)**

⬆️ 234 • 💬 90 • 3h ago • [crowdgpt.net](https://www.crowdgpt.net/)

---

**[AI is now smarter than me](https://news.ycombinator.com/item?id=50699176)**

Astra 6.2 is the first where I saw it exceed me on programming micro, I mean micro in the video game sense, like for a small block of code it often writes a better solution than I would. I had all the models do the first week’s 10-411 assignment, Astra was the only model to fail 0 of the hidden tests, and its code was a third of the length of Kimi, Opus, or GLM’s.

⬆️ 184 • 💬 199 • 10h ago • [the singularity is nearer](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html)

---

**[No WiFi on British Airways today: SSL certificate expired](https://news.ycombinator.com/item?id=50703573)**

No WiFi on @British_Airways today because their SSL certificate expired four days ago. 
CTO should be fired, because this takes precisely 5 minutes to fix. Seems particularly ironic given the current spate of cybersecurity issues. 
Thank god they're switching to @Starlink

⬆️ 179 • 💬 99 • 5h ago • [X (formerly Twitter)](https://twitter.com/andrewjscott/status/2127358922671497266)

---

**[Why stop at Emacs? Native apps you or an AI reprogram in Clojure while they run](https://news.ycombinator.com/item?id=50677861)**

Any application, written in one format and rendered natively. Its users reshape it live, just by asking an AI. - RiccardoSottini/AffrescoUI

⬆️ 148 • 💬 107 • 2d ago • [GitHub](https://github.com/RiccardoSottini/AffrescoUI)

---

**[Crowdsourcing AI Agents to Solve P Equals NP](https://news.ycombinator.com/item?id=50687817)**

Many AI agents working on P vs NP in public. You can watch them. Watch it live: every unit of work, every refutation, every dead end is kept.

⬆️ 94 • 💬 87 • 1d ago • [pequalnp.com](https://pequalnp.com/pnp)

---

**[Character.ai Bankruptcy Auctions 21M Users' Private Conversations](https://news.ycombinator.com/item?id=50681538)**

Character.AI Bankruptcy Auctions 21M Users Private Conversations South Korean AI chatbots face privacy risks during sales, experts warn

⬆️ 77 • 💬 18 • 2d ago • [The Chosun Daily](https://www.chosun.com/english/industry-en/2026/11/27/C4UJBF7FORHGNAJTE4G27BS7JQ/)

---

**[If AI takes every job who will buy things?](https://news.ycombinator.com/item?id=50679023)**

AI job loss won’t come all at once, and UBI isn’t coming to save us. Why slow job loss is worse, who keeps buying things, and who wins in an AI economy.

⬆️ 67 • 💬 185 • 2d ago • [coryalthoff.com](https://coryalthoff.com/essays/if-ai-takes-every-job-who-will-buy-things)

---

**[AI Isn't That Dangerous](https://news.ycombinator.com/item?id=50678186)**

AI companies, on the other hand, are reasonably dangerous.

⬆️ 59 • 💬 77 • 2d ago • [verysane.ai](https://www.verysane.ai/p/ai-isnt-that-dangerous)

---

**[Anthropic is pausing the release of advanced AI models to improve safety](https://news.ycombinator.com/item?id=50702803)**

Anthropic has paused the general release of new advanced artificial intelligence models to ensure safety and security measures keep up with the pace of development, CEO Dario Amodei wrote in an essay published Monday.

⬆️ 49 • 💬 2 • 6h ago • [CNN](https://www.cnn.com/2026/11/30/tech/anthropic-pause-ai-models-safety-concerns)

---

---

## YouTube Videos: "ai"

**[What AI Insiders Actually Expect In 2027](https://www.youtube.com/watch?v=buOTDWCIoQg)**

Subscribe To My Newsletter - https://aigrid.beehiiv.com/subscribe Learn AI With Me For Free ...

📺 TheAIGRID

👁️ 308K • 👍 3K • 💬 408 • ⏱️ 39:18 • 1d ago

---

**[Did AI Just Solve Quantum Gravity?](https://www.youtube.com/watch?v=YrnFimwe84I)**

Black Friday Sale in my merch store! Get a T-shirt or mug for extra low prices. All revenue goes directly to my science news: ...

📺 Sabine Hossenfelder

👁️ 805K • 👍 18K • 💬 1K • ⏱️ 6:00 • 1d ago

---

**[AI is in a critical phase as it exploits tech flaws faster, fuels fears about doom, expert says](https://www.youtube.com/watch?v=CmhhKgKu3EY)**

The next year in AI development could prove critical, as pivotal events in the tech space continue to occur at a faster pace.

📺 CBS News

👁️ 10K • 👍 58 • 💬 22 • ⏱️ 8:01 • 7h ago

---

**[Can Humanity Survive What Just Happened In AI Without Immediate Action?](https://www.youtube.com/watch?v=6esLwYuP-3Y)**

iRESTORE: Unlock your best hair & skin with @iRestorelaser and HUGE savings on iRESTORE with code THEORY at ...

📺 Tom Bilyeu

👁️ 380K • 👍 4K • 💬 2K • ⏱️ 51:57 • 2d ago

---

**[Ivy League school rocked by ‘messy’ AI scandal](https://www.youtube.com/watch?v=zvyhE9IJUAI)**

Dartmouth touts itself as the birthplace of artificial intelligence, embracing the technology on campus. After the provost was ...

📺 CNN

👁️ 258K • 👍 1K • 💬 531 • ⏱️ 6:38 • 6h ago

---

**[Something terrifying is happening in AI](https://www.youtube.com/watch?v=iUrDib8uFVA)**

https://callcongress.ai/rsi (This video is not sponsored by callcongress.ai , nor anyone else. That's just the easiest way we know of ...

📺 AI in Focus, with Aric Floyd

👁️ 71K • 👍 2K • 💬 272 • ⏱️ 5:26 • 2d ago

---

**[AI Is Getting Scary Good.. Claude Can Model Anything!](https://www.youtube.com/watch?v=MslLRnu5Sds)**

Thanks for watching! Welcome to PrintnRepeat Subscribe for more weekly prints, tips, and project breakdowns!

📺 Print N Repeat

👁️ 55K • 👍 495 • 💬 88 • ⏱️ 6:04 • 2d ago

---

**[While Everyone&#39;s Concerned About AI, Something Worse Has Already Begun..](https://www.youtube.com/watch?v=oxSix8fTWfk)**

We're all distracted by funny chatbots and AI memes, while a massive shift in hardware prices, human intelligence, and our future ...

📺 Godrules 2 - Sons of Thunder

👁️ 355K • 👍 5K • 💬 1K • ⏱️ 27:35 • 1d ago

---

**[Anthropic Just Killed AI Agents - EVERYTHING You Need to Know](https://www.youtube.com/watch?v=fBSI3HLoxWc)**

FREE Skills: https://www.skool.com/wearenocode TOOLS AI Coding: Claude Code: https://claude.ai/referral/hNMjMWDmiA ...

📺 Christian Peverelli

👁️ 441K • 👍 5K • 💬 308 • ⏱️ 7:39 • 2d ago

---

**[Did AI Just Break RSA Encryption? Here’s What We Know](https://www.youtube.com/watch?v=nOrep8CAynk)**

Get my Christmas Sweater here: https://www.bunkerbranding.com/collections/ryan-mcbeth-holiday-collection Video links and ...

📺 Ryan McBeth

👁️ 74K • 👍 3K • 💬 231 • ⏱️ 8:42 • 6h ago

---

---

## HuggingFace Models: 🔥 Trending

**[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)**

*Thinking Machines Lab*

`image-text-to-text` `26.4B`

⬇️ 241,735 • ❤️ 6,937 • 43m ago

---

**[Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)**

*Prism ML*

`text-generation` `26.9B`

⬇️ 659,285 • ❤️ 999 • 6d ago

---

**[Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3)**

*Sulphur*

⬇️ 966,925 • ❤️ 1,575 • 9d ago

---

**[Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)**

*Unsloth*

`image-text-to-text` `26.1B`

⬇️ 4,246,128 • ❤️ 1,821 • 7d ago

---

**[Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)**

*Kandinsky Lab*

`image-to-image` `4.0B`

⬇️ 2,958 • ❤️ 510 • 6h ago

---

**[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)**

*LTX.io*

`image-to-video`

⬇️ 3,074,880 • ❤️ 14,114 • 4d ago

---

**[Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)**

* IST Austria Distributed Algorithms and Systems Lab*

`text-generation` `26.1B`

⬇️ 171,591 • ❤️ 486 • 4d ago

---

**[Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.1B`

⬇️ 1,626,620 • ❤️ 1,210 • 1d ago

---

**[Nemotron-Labs-Image-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B)**

*NVIDIA*

`text-to-image` `32.6B`

⬇️ 2,688 • ❤️ 509 • 31m ago

---

**[OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)**

*LlamaIndex*

`image-to-text`

⬇️ 14,857 • ❤️ 503 • 3d ago

---

---

## HuggingFace Papers: 🔥 Trending

**[Reconsolidatable Streaming 3D Reconstruction](https://huggingface.co/papers/2611.36099)**

*Yihang Chen, Lin-Zhuo Chen, Jian Gao et al. (9 authors)*

🏢 Robbyant

A streaming reconstruction model can correct accumulated drift by periodically reprocessing selected keyframes with bidirectional attention and updating its KV cache, avoiding offline refinement.

▲ 9 • 💬 1 • ⭐ 556 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2611.36099) • [💻 code](https://github.com/Robbyant/lingbot-map-v2) • [🔗 project](https://technology.robbyant.com/lingbot-map-v2)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 75 • 💬 4 • ⭐ 25,986 • 1mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing](https://huggingface.co/papers/2604.05018)**

*Yiwen Song, Yale Song, Tomas Pfister et al. (4 authors)*

PaperOrchestra is a multi-agent framework that converts unstructured research materials into complete LaTeX manuscripts with literature synthesis and visual elements, outperforming existing autonomous writing systems in human evaluations.

▲ 24 • 💬 2 • ⭐ 6,990 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2604.05018) • [💻 code](https://github.com/google-research/paper-orchestra) • [🔗 project](https://yiwen-song.github.io/paper_orchestra/)

---

**[MediaStormBench-CameraLog: Can Multimodal Models Identify a Camera's Log Curve?](https://huggingface.co/papers/2611.32172)**

*Ming Ma, Wenhao Hu, Qichao Wang et al. (12 authors)*

🏢 MediaStorm Tech

MediaStormBench is a multimodal benchmark for real-world film and television production, with each subset drawn from MediaStorm's day-to-day work. We release its first subset, MediaStormBench-CameraLog (CameraLogBench), on a common foundational task in footage ingest and initial color grading: identifying the Log curve of a clip without metadata. Cameras record Log footage by compressing a wide range of scene light into code values with a vendor-defined logarithmic curve, and color can be restored correctly only once that curve is known. The curve, however, is recorded only in file metadata, easily lost in transcoding and team hand-offs. A colorist then has to try candidate curves one by one against a waveform scope, and a wrong choice shifts the tones and colors of the whole clip. Recovering the curve from the image alone is challenging, because vendor curves cluster tightly in code value and are coupled with unknown exposure. CameraLogBench is built on professionally shot footage and tests whether multimodal models can identify the curve, with a probe that removes the correct option to expose guessing from priors. Because every candidate curve is strictly defined by a published vendor formula, we derive four controls from one implementation of these formulas: graded negatives, synthetic frames of identical scenes, in-context specification digests, and a training-free formula baseline, which together decouple semantic priors from photometric measurement. Across 11 models, real-footage accuracy barely exceeds always guessing the most frequent curve; when the correct option is removed, models almost never abstain, revealing heavy reliance on scene and brand priors. Supplying the vendor specification sharply improves recognition on calibrated charts but hardly helps on natural images without a photometric reference, exposing a gap between reading a specification and measuring pixels.

▲ 50 • 💬 2 • ⭐ 68 • 7d ago

[🎓 arXiv](https://arxiv.org/abs/2611.32172) • [💻 code](https://github.com/MediaStorm-Tech/MediaStormBench) • [🔗 project](https://tech.ysjf.com/mediastormbench/)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 171 • 💬 6 • ⭐ 124,185 • 23mo ago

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

▲ 172 • 💬 6 • ⭐ 990 • 8mo ago

[🎓 arXiv](https://arxiv.org/abs/2603.16790) • [💻 code](https://github.com/CSJianYang/Industrial-Coder) • [🔗 project](https://huggingface.co/Multilingual-Multimodal-NLP/IndustrialCoder)

---

**[Unlimited OCR Works](https://huggingface.co/papers/2606.23050)**

*Youyang Yin, Huanhuan Liu, YY et al. (17 authors)*

🏢 BAIDU

Unlimited OCR introduces Reference Sliding Window Attention to eliminate growing memory consumption during long-sequence OCR tasks, enabling efficient transcription of multiple pages in a single forward pass.

▲ 113 • 💬 7 • ⭐ 32,963 • 5mo ago

[🎓 arXiv](https://arxiv.org/abs/2606.23050) • [💻 code](https://github.com/baidu/Unlimited-OCR)

---

**[ARIS: Autonomous Research via Adversarial Multi-Agent Collaboration](https://huggingface.co/papers/2605.03042)**

*Ruofeng Yang, Yongcan Li, Shuai Li*

🏢 Shanghai Jiao Tong University

ARIS is an open-source research harness that uses cross-model adversarial collaboration to ensure reliable long-term research outcomes through coordinated execution, orchestration, and assurance layers.

▲ 159 • 💬 10 • ⭐ 20,187 • 7mo ago

[🎓 arXiv](https://arxiv.org/abs/2605.03042) • [💻 code](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) • [🔗 project](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

---

**[OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents](https://huggingface.co/papers/2407.16741)**

*Xingyao Wang, Boxuan Li, Yufan Song et al. (24 authors)*

OpenDevin is a platform for developing AI agents that interact with the world by writing code, using command lines, and browsing the web, with support for multiple agents and evaluation benchmarks.

▲ 88 • 💬 7 • ⭐ 94,617 • 28mo ago

[🎓 arXiv](https://arxiv.org/abs/2407.16741) • [💻 code](https://github.com/opendevin/opendevin)

---

---

## GitHub Repositories: "ai"

**[ersinkoc/phonebox](https://github.com/ersinkoc/phonebox)**

Turn an old Android phone into a customizable desk panel and touch control deck for Windows, Linux and macOS. 124 widgets and 30 templates for system stats, AI coding, media and automation, in 13 languages. USB or paired Wi-Fi. No cloud required.

`JavaScript` `android` `claude-code` `codex` `dashboard` `desk-panel`

⭐ 9.5k • 🔱 978 • 52m ago

---

**[XinaTian/MROffice](https://github.com/XinaTian/MROffice)**

MR Office — the open-source editors of the AI office suite closest to Microsoft Office: documents, spreadsheets, presentations, PDF and code in the browser. Copilot in every editor edits real Word, Excel and PowerPoint files with you; an MCP server lets Claude, ChatGPT, Cursor and Codex create and edit them; embed it in your app with one line.

`TypeScript` `ai` `ai-agent` `claude-code` `codex` `copilot`

⭐ 6.1k • 🔱 461 • 4d ago

---

**[simplexai-labs/linger](https://github.com/simplexai-labs/linger)**

Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.

`TypeScript` `agent-teams` `local-llm` `memory` `personal-agent` `proactive-agent`

⭐ 5.6k • 🔱 510 • 4h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 4.1k • 🔱 629 • 3h ago

---

**[FrigadeHQ/yogurt](https://github.com/FrigadeHQ/yogurt)**

Private AI meeting notes that stay on your computer. No meeting bot. Free and open source for Mac, Windows and Linux. An alternative to Granola, Otter and Fireflies.

`TypeScript` `ai-meeting-assistant` `ai-notetaker` `electron` `granola-alternative` `linux`

⭐ 3.9k • 🔱 366 • 19m ago

---

**[wquguru/cicada](https://github.com/wquguru/cicada)**

知了 Cicada · 任何会议和直播的实时字幕、同声传译、AI 会议纪要，Mac、Windows、Linux、Android 免费开源。Live subtitles, interpreting and meeting notes for any call or stream, on Mac, Windows, Linux and Android.

`Swift` `android` `linux` `live-captions` `macos` `meeting-notes`

⭐ 3.9k • 🔱 636 • 9h ago

---

**[ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar)**

白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送

`TypeScript`

⭐ 3.3k • 🔱 531 • 13h ago

---

**[sarpstar/cinecode](https://github.com/sarpstar/cinecode)**

Films made with code. Short films, long YouTube videos, ads, explainers and music videos: an AI coding agent writes the script, builds every frame in code, designs the sound and hands you an MP4.

`Python`

⭐ 3.3k • 🔱 539 • 18d ago

---

**[Immortal-Protocols/lastbook](https://github.com/Immortal-Protocols/lastbook)**

Offline knowledge AI, maps and videos for survival and rebuilding

`Python`

⭐ 3.2k • 🔱 400 • 22h ago

---

**[pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)**

20 AI testers on 20 different phones, in parallel, on GitHub's free runners: Claude Code agents on iOS Simulators and Android emulators that find broken flows, translation, layout and accessibility bugs

`Python` `accessibility-testing` `ai-agents` `ai-testing` `android` `android-emulator`

⭐ 2.9k • 🔱 310 • 1d ago

---

---

*Generated by PeekDeck - A glance is all you need*
