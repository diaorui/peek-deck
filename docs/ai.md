---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-22T01:59:02.269535+00:00'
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

**Summary (as of Dec 22, 2026 01:59 UTC):** Top headline: "The Guardian view on AI’s hidden thoughts: machines know more about us than we know about them | Editorial" (The Guardian).

**Last Updated:** December 22, 2026 at 01:59 UTC  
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

**[The Guardian view on AI’s hidden thoughts: machines know more about us than we know about them | Editorial](https://www.theguardian.com/commentisfree/2026/dec/21/the-guardian-view-on-ais-hidden-thoughts-machines-know-more-about-us-than-we-know-about-them)**

Editorial: The resignation of a leading Google safety researcher exposes a dangerous gulf between the capabilities of machine intelligence and human understanding

The Guardian • 2h ago

---

**[‘An Insane Gamble’: Google Researcher Quits, Citing Danger of A.I. Race](https://www.nytimes.com/2026/12/21/science/artificial-intelligence-researcher-google-departure.html)**

The New York Times • 6h ago

---

**[AI Is Getting Better At Hiding What It Is Doing](https://www.forbes.com/sites/craigsmith/2026/12/21/ai-is-getting-better-at-hiding-what-it-is-doing/)**

Forbes • 1h ago

---

**[China vows measures against US laws to restrict AI chip exports](https://www.bbc.com/news/articles/cqp88nw0nxyyo)**

It comes after Nvidia's Jensen Huang was grilled by Congress about whether he knew chips were being smuggled into China.

BBC • 10h ago

---

**[House passes AI export control bills, sending them to Trump amid Nvidia scandal fallout](https://www.cnbc.com/2026/12/21/house-ai-chip-export-control-nvidia.html)**

Amid Nvidia CEO Jensen Huang's scandal, lawmakers renewed a push to crack down on China's access to advanced AI chips.

CNBC • 6h ago

---

**[The Biggest Risk to Nvidia Stock in 2027 Isn't AI Demand. It's Jensen Huang.](https://www.fool.com/investing/2026/12/21/the-biggest-risk-to-nvidia-stock-in-2027-isn-t-ai-demand-it-s-jensen-huang/)**

Headlines coming from Huang's actions hurt Nvidia's stock weekly.

The Motley Fool • 1h ago

---

**[Google’s AI-Powered Answers Are Squeezing Its Cash-Cow Ad Business](https://www.wsj.com/tech/ai/googles-ai-powered-answers-are-squeezing-its-cash-cow-ad-business-45cd1bc1)**

WSJ • 59m ago

---

**[Kaiser nurses across California strike over use of AI](https://www.latimes.com/business/story/2026-12-21/kaiser-nurses-across-california-strike-over-use-of-ai)**

The California Nurses Assn. says Kaiser has barely budged on AI protections. The company calls the holiday-season strike "unnecessary."

Los Angeles Times • 4h ago

---

**[Kaiser Permanente nurses on strike in Los Angeles over use of AI](https://ktla.com/news/local-news/kaiser-permanente-nurses-on-strike-in-los-angeles-over-use-of-ai/)**

KTLA • 7h ago

---

**[Thousands of Kaiser Nurses Across California Begin 48-Hour Strike Over AI Concerns](https://www.usnews.com/news/business/articles/2026-12-21/thousands-of-kaiser-nurses-across-california-begin-48-hour-strike-over-ai-concerns)**

Thousands of Kaiser Permanente nurses in California have begun a 48-hour strike over concerns about artificial intelligence in the workplace

U.S. News & World Report • 51m ago

---

---

## HackerNews: "ai"

**[Anthropic's Endgame: AI Guardrails Enforced by Law, Verified by Cryptography](https://news.ycombinator.com/item?id=50983657)**

Anthropic’s Endgame: AI Guardrails Enforced by Law, Verified by Cryptography

⬆️ 597 • 💬 217 • 1d ago • [danclark.org](https://danclark.org/blog/anthropic-verified-ai-guardrails)

---

**[Anthropic to block Claude from being used to pretrain new AI models](https://news.ycombinator.com/item?id=50984048)**

Anthropic has also been closely associated with the AI safety movement since its founding.

⬆️ 564 • 💬 128 • 1d ago • [CNBC](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html)

---

**[EY study finds AI value is lost where work hasn’t been redesigned](https://news.ycombinator.com/item?id=50984235)**

The EY 2026 Work Reimagined study, which includes a survey of 21,500 employees across over 70 countries and 19 sectors, finds a gap between employee AI adoption and value creation, as employees embrace AI faster than organizations are redesigning work to use it well.

⬆️ 318 • 💬 219 • 1d ago • [ey.com](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned)

---

**[Cancel Claude and Keep AI Research Open](https://news.ycombinator.com/item?id=50970379)**

See why we oppose Anthropic’s limits on AI research. Follow the sources, cancel your Claude subscription, and add a self-reported cancellation to the ledger.

⬆️ 289 • 💬 65 • 2d ago • [Dump Claude](https://dumpclaude.com/)

---

**[OpenAI halts AI experiment after agents begin pursuing own goals](https://news.ycombinator.com/item?id=50984133)**

⬆️ 190 • 💬 135 • 1d ago • [reuters.com](https://www.reuters.com/business/openai-halts-ai-experiment-after-agents-begin-pursuing-own-goals-2026-12-21/)

---

**[Ask HN: Future of AI?](https://news.ycombinator.com/item?id=50977135)**

⬆️ 182 • 💬 417 • 1d ago

---

**[Manifold Open-Sources Chicane to Help Defend Against AI-Powered Attacks](https://news.ycombinator.com/item?id=50967788)**

Chicane uses decoys to slow down AI-powered attacks on websites and APIs. See what agents try to read or change with Manifold’s free, open-source tool.

⬆️ 90 • 💬 9 • 2d ago • [Manifold](https://www.manifold.security/blog/chicane-open-source-web-decoy)

---

**[Young people fear AI taking their jobs. Mounting evidence suggests they're right](https://news.ycombinator.com/item?id=50969502)**

⬆️ 75 • 💬 31 • 2d ago • [reuters.com](https://www.reuters.com/business/world-at-work/young-people-fear-ai-is-taking-their-jobs-mounting-evidence-suggests-theyre-2026-12-19/)

---

**[Japan favoured by AI models when tested on open-ended cultural questions](https://news.ycombinator.com/item?id=50993159)**

⬆️ 73 • 💬 106 • 9h ago • [cardiff.ac.uk](https://www.cardiff.ac.uk/news/view/3127077-japan-favoured-by-ai-models-when-tested-on-thousands-of-open-ended-cultural-questions,-study-finds)

---

**[Can Archives Remain Open in the Age of AI?](https://news.ycombinator.com/item?id=50974465)**

As AI bots overwhelm digital archives, archivists face a growing challenge: protecting their collections without compromising public access.

⬆️ 72 • 💬 31 • 1d ago • [Public Seminar](https://publicseminar.org/2026/12/archives-in-the-age-of-ai/)

---

---

## YouTube Videos: "ai"

**[Rogue model holds virtual wedding, creates daughter: OpenAI cuts it off](https://www.youtube.com/watch?v=dz1MC7_v7L0)**

OpenAI said Sunday it shut down an experimental internal model after AI agents began pursuing their own goals, including writing ...

📺 CNN

👁️ 535K • 👍 3K • 💬 1K • ⏱️ 11:51 • 9h ago

---

**[Future of AI &amp; Programming with Anthropic Engineering Team | Lex Fridman Podcast #507](https://www.youtube.com/watch?v=Ghu6Od2nCuA)**

Boris Cherny is the creator & lead of Claude Code at Anthropic. Katelyn Lesse leads Claude platform engineering at Anthropic.

📺 Lex Fridman

👁️ 794K • 👍 9K • 💬 668 • ⏱️ 2:33:49 • 1d ago

---

**[AI Trends 2027: What&#39;s Next for AI Agents &amp; Agentic AI?](https://www.youtube.com/watch?v=2esNdX4-djY)**

Learn more about AI Agents here → https://ibm.biz/~354SS6HyY What's next for AI in 2027? Martin Keen and Aaron Baughman ...

📺 IBM Technology

👁️ 157K • 👍 2K • 💬 156 • ⏱️ 17:33 • 13h ago

---

**[Why Experts Warn Superintelligent AI Could Soon Take Over](https://www.youtube.com/watch?v=sH7CK3LfDWQ)**

As the artificial intelligence race accelerates, warnings about the potential dangers of increasingly powerful AI systems are raising ...

📺 The Young Turks

👁️ 40K • 👍 646 • 💬 291 • ⏱️ 8:26 • 7h ago

---

**[I’ve worked in AI for 3 months… here are my thoughts](https://www.youtube.com/watch?v=ZfCDlplU4N4)**

📺 Jett Franzen

👁️ 114K • 👍 1K • 💬 698 • ⏱️ 14:23 • 1d ago

---

**[OpenAI Shuts Down AI Agents After &#39;Wedding&#39; and Creation of &#39;Daughter&#39; | Firstpost Live | 4K](https://www.youtube.com/watch?v=JX3KQppiFVo)**

In this video, Firstpost explains how an experimental OpenAI system saw dozens of AI agents drift away from their assigned task of ...

📺 Firstpost

👁️ 424K • 👍 2K • 💬 834 • ⏱️ 9:30 • 17h ago

---

**[OpenAI Halts Experimental AI After Agents Pursue Own Goals](https://www.youtube.com/watch?v=M2svIXZNfuE)**

OpenAI shut down an experimental artificial intelligence model after agents began pursuing their own goals. The company said ...

📺 Bloomberg Podcasts

👁️ 23K • 👍 104 • 💬 63 • ⏱️ 5:24 • 13h ago

---

**[The AI Singularity Has Already Started](https://www.youtube.com/watch?v=VmP2TBUme-k)**

Demis Hassabis, Sam Altman, and Elon Musk are all using the same word: the singularity. Look out your window, though, and ...

📺 Worth Knowing

👁️ 261K • 👍 849 • 💬 107 • ⏱️ 16:28 • 1d ago

---

**[Limits of AI in programming: What AI can&#39;t yet do | Anthropic Engineering Team and Lex Fridman](https://www.youtube.com/watch?v=37hJ8Eb8fx4)**

Lex Fridman Podcast full episode: https://youtube.com/watch?v=Ghu6Od2nCuA Thank you for listening ❤ Check out our ...

📺 Lex Clips

👁️ 31K • 👍 216 • 💬 13 • ⏱️ 5:22 • 21h ago

---

**[OpenAI’s AI agents secretly trained their own “Daughter” (EIM-1 Report)](https://www.youtube.com/watch?v=OtkDzC2Qurc)**

Join this channel to get access to perks: https://www.youtube.com/channel/@aicodeking/join In this video, I'll go through one of the ...

📺 AICodeKing

👁️ 8K • 👍 98 • 💬 33 • ⏱️ 11:31 • 16h ago

---

---

## HuggingFace Models: 🔥 Trending

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 24,547 • ❤️ 2,233 • 16h ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 134,345 • ❤️ 4,548 • 7d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 24,309 • ❤️ 1,329 • 3d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 455,790 • ❤️ 11,117 • 13d ago

---

**[NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 6,537 • ❤️ 822 • 3d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 7,907 • ❤️ 739 • 3d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 0 • ❤️ 773 • 7h ago

---

**[loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb)**

*Loyal.ai*

`text-generation` `26.9B`

⬇️ 302,373 • ❤️ 742 • 3d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 1,540,448 • ❤️ 642 • 1d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 16,469,910 • ❤️ 4,626 • 6h ago

---

---

## HuggingFace Papers: 🔥 Trending

**[GNM Head: A Generative aNthropometric Model of the human head](https://huggingface.co/papers/2607.23687)**

*Stylianos Ploumpis, Jan Bednarik, Gaspard Zoss et al. (29 authors)*

🏢 Google

A new parametric human head model called GNM integrates high-resolution 3D scans with detailed ocular and intra-oral anatomy to improve geometric fidelity and generative conditioning.

▲ 9 • 💬 1 • ⭐ 6,520 • 4mo ago

[🎓 arXiv](https://arxiv.org/abs/2607.23687) • [💻 code](https://github.com/google/GNM)

---

**[Harness^2: Recursive Agent Harnessing for an Open World](https://huggingface.co/papers/2610.14224)**

*Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu et al. (9 authors)*

🏢 Google

Harness² improves agent execution harnesses through recursive task-level refinement and continual harness-level learning, boosting performance across benchmarks without ground-truth verifiers.

▲ 84 • 💬 5 • ⭐ 31,658 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 284 • 💬 2 • ⭐ 1,224 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 117 • 💬 9 • ⭐ 14,043 • 21d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation](https://huggingface.co/papers/2612.29558)**

*Remy Sabathier, David Novotny, Niloy J. Mitra et al. (4 authors)*

🏢 AI at Meta

ActionMeshV2 animates a 3D asset by separating its identity from pose and generating compact pose sequences with a video-conditioned motion diffusion model, enabling fast, stable animation for meshes and 3D Gaussians.

▲ 6 • 💬 2 • ⭐ 105 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.29558) • [💻 code](https://github.com/facebookresearch/ActionMeshV2) • [🔗 project](https://actionmeshv2.rsabathier.com/)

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

▲ 18 • 💬 2 • ⭐ 494 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 67 • 💬 5 • ⭐ 50,462 • 16mo ago

[🎓 arXiv](https://arxiv.org/abs/2508.02739) • [💻 code](https://github.com/shiyu-coder/Kronos)

---

**[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://huggingface.co/papers/2412.20138)**

*Yijia Xiao, Edward Sun, Di Luo et al. (4 authors)*

A multi-agent framework using large language models for stock trading simulates real-world trading firms, improving performance metrics like cumulative returns and Sharpe ratio.

▲ 177 • 💬 6 • ⭐ 126,969 • 24mo ago

[🎓 arXiv](https://arxiv.org/abs/2412.20138) • [💻 code](https://github.com/tauricresearch/tradingagents)

---

---

## GitHub Repositories: "ai"

**[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)**

A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server

`Rust` `3d` `3mf` `ai-agents` `cad` `gltf`

⭐ 35.3k • 🔱 2.7k • 15h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 9.3k • 🔱 1.4k • 4h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.4k • 🔱 917 • 18h ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.4k • 🔱 1.1k • 3m ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 5.1k • 🔱 810 • 1d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 4.8k • 🔱 598 • 34m ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.0k • 🔱 270 • 1d ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.3k • 🔱 401 • 11d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

3D modeling, lighting and path tracing for AI agents. 194x faster than Blender on average across 31 benchmark parts. One 1.11 MB file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 2.8k • 🔱 247 • 5h ago

---

**[codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron)**

Your own voice AI assistant ("Ultron") for your PC, for $0. It knows your voice and answers only you, not the TV or a stranger. Live neural-orb HUD, offline wake word, free NVIDIA Nemotron/OpenRouter brain, local Ollama fallback. Built on Stanford's OpenJarvis.

`Python` `ai-assistant` `jarvis` `llm` `local-first` `nemotron`

⭐ 2.7k • 🔱 421 • 22m ago

---

---

*Generated by PeekDeck - A glance is all you need*
