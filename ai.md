---
title: Artificial Intelligence Dashboard
description: AI news, discussions, and developments
category: tech
page_id: ai
updated: '2026-12-22T08:43:12.784921+00:00'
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

**Summary (as of Dec 22, 2026 08:43 UTC):** Top headline: "AI could ‘blow £110bn hole’ in Britain’s public finances by 2036, impact study shows" (The Guardian).

**Last Updated:** December 22, 2026 at 08:43 UTC  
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

**[AI could ‘blow £110bn hole’ in Britain’s public finances by 2036, impact study shows](https://www.theguardian.com/technology/2026/dec/22/ai-britain-public-finances-2036)**

US-based AI companies could extract hundreds of millions of pounds in fees from UK businesses without paying tax

The Guardian • 8h ago

---

**[US Congress passes AI chip export restrictions in wake of Nvidia scandal](https://www.bbc.com/news/articles/ckq66r34m9z0o)**

China and the European Commission criticised the bill, with Beijing's Commerce Ministry warning it would take countermeasures if the US presses ahead.

BBC • 1h ago

---

**[US lawmakers vote for sweeping controls on AI chip exports to China](https://www.ft.com/content/e517cb5f-6522-4c66-af47-6707fc99d8ae?syn-25a6b1a6=1)**

Financial Times • 11h ago

---

**[China Threatens Retaliation After Congress Passes Sweeping AI Chip Export Curbs](https://www.forbes.com/sites/siladityaray/2026/12/22/china-threatens-retaliation-after-congress-passes-sweeping-ai-chip-export-curbs/)**

Forbes • 52m ago

---

**[SAP looks to catch up in AI with Pigment deal. Source puts price at $3 billion](https://www.cnbc.com/2026/12/22/sap-agrees-to-buy-ai-business-planning-startup-pigment.html)**

After spending tens of billions of dollars to build up a cloud portfolio, SAP is now opening its wallet in an attempt to play a bigger role in AI.

CNBC • 1h ago

---

**[Moonshot Unveils New AI Model With Focus on Speed, Affordability](https://www.bloomberg.com/news/articles/2026-12-22/moonshot-unveils-new-ai-model-with-focus-on-speed-affordability-mxy2v6q2)**

Bloomberg.com • 4h ago

---

**[China’s Moonshot AI Launches Cheaper, Faster AI Model](https://news.google.com/rss/articles/CBMikgFBVV95cUxNVjduZVdTa0ViRjZETFBzZFVFQ0J0ZmlCNnpLWmE4YkN4azZzQl83TGFSSkJwLUx6amd6SFp3Mkthbk5GdGJHbTlmaXlMUkRuSDNGdmZjbjB1LWdMTzVnbTRNaFN1clhPSTN0eE4tbEhCR0tZY0FOTkVsSmtSbk5nMjJmVF9YTThGRVVaQkRTVXc3Zw?oc=5)**

WSJ • 1h ago

---

**[Moonshot Unveils New AI Model With Focus on Speed, Affordability](https://finance.yahoo.com/technology/ai/articles/moonshot-unveils-ai-model-focus-022130728.html)**

China’s Moonshot AI unveiled a new flash artificial intelligence model, the company’s first release following US moves to further limit China’s AI development by restricting the country’s remote access to Nvidia Corp. chips.

Yahoo Finance • 6h ago

---

**[photographs of gray, windowless data center facades across northern virginia examine AI’s physical footprint](https://www.designboom.com/art/photographs-gray-windowless-data-center-facades-northern-virginia-ai-physical-footprint-every-past-and-tomorrow-stephen-voss/)**

in every past and tomorrow, photographer stephen voss documents the architecture of data centers across northern virginia.

Designboom • 1h ago

---

**[‘An Insane Gamble’: Google Researcher Quits, Citing Danger of A.I. Race](https://www.nytimes.com/2026/12/21/science/artificial-intelligence-researcher-google-departure.html)**

The New York Times • 13h ago

---

---

## HackerNews: "ai"

**[Anthropic's Endgame: AI Guardrails Enforced by Law, Verified by Cryptography](https://news.ycombinator.com/item?id=50983657)**

Anthropic’s Endgame: AI Guardrails Enforced by Law, Verified by Cryptography

⬆️ 600 • 💬 218 • 1d ago • [danclark.org](https://danclark.org/blog/anthropic-verified-ai-guardrails)

---

**[Anthropic to block Claude from being used to pretrain new AI models](https://news.ycombinator.com/item?id=50984048)**

Anthropic has also been closely associated with the AI safety movement since its founding.

⬆️ 565 • 💬 130 • 1d ago • [CNBC](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html)

---

**[EY study finds AI value is lost where work hasn’t been redesigned](https://news.ycombinator.com/item?id=50984235)**

The EY 2026 Work Reimagined study, which includes a survey of 21,500 employees across over 70 countries and 19 sectors, finds a gap between employee AI adoption and value creation, as employees embrace AI faster than organizations are redesigning work to use it well.

⬆️ 324 • 💬 221 • 1d ago • [ey.com](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned)

---

**[Cancel Claude and Keep AI Research Open](https://news.ycombinator.com/item?id=50970379)**

See why we oppose Anthropic’s limits on AI research. Follow the sources, cancel your Claude subscription, and add a self-reported cancellation to the ledger.

⬆️ 289 • 💬 65 • 2d ago • [Dump Claude](https://dumpclaude.com/)

---

**[OpenAI halts AI experiment after agents begin pursuing own goals](https://news.ycombinator.com/item?id=50984133)**

⬆️ 190 • 💬 136 • 1d ago • [reuters.com](https://www.reuters.com/business/openai-halts-ai-experiment-after-agents-begin-pursuing-own-goals-2026-12-21/)

---

**[Ask HN: Future of AI?](https://news.ycombinator.com/item?id=50977135)**

⬆️ 182 • 💬 421 • 1d ago

---

**[Manifold Open-Sources Chicane to Help Defend Against AI-Powered Attacks](https://news.ycombinator.com/item?id=50967788)**

Chicane uses decoys to slow down AI-powered attacks on websites and APIs. See what agents try to read or change with Manifold’s free, open-source tool.

⬆️ 90 • 💬 9 • 2d ago • [Manifold](https://www.manifold.security/blog/chicane-open-source-web-decoy)

---

**[Japan favoured by AI models when tested on open-ended cultural questions](https://news.ycombinator.com/item?id=50993159)**

⬆️ 86 • 💬 110 • 15h ago • [cardiff.ac.uk](https://www.cardiff.ac.uk/news/view/3127077-japan-favoured-by-ai-models-when-tested-on-thousands-of-open-ended-cultural-questions,-study-finds)

---

**[IACR Board Statement on AI and the Future of Open Cryptographic Research](https://news.ycombinator.com/item?id=50998800)**

⬆️ 84 • 💬 18 • 9h ago • [iacr.org](https://iacr.org/policy/ai_statement.html)

---

**[Young people fear AI taking their jobs. Mounting evidence suggests they're right](https://news.ycombinator.com/item?id=50969502)**

⬆️ 75 • 💬 32 • 2d ago • [reuters.com](https://www.reuters.com/business/world-at-work/young-people-fear-ai-is-taking-their-jobs-mounting-evidence-suggests-theyre-2026-12-19/)

---

---

## YouTube Videos: "ai"

**[The reason OpenAI just shut down its latest model | BBC News](https://www.youtube.com/watch?v=p6Dua-2c4XY)**

OpenAI has halted an experiment after agents it created engaged in unexpected behaviours including building a virtual world for ...

📺 BBC News

👁️ 1.3M • 👍 9K • 💬 3K • ⏱️ 10:29 • 11h ago

---

**[OpenAI Pulled the Plug After AI Agents Built a &quot;Daughter&quot;](https://www.youtube.com/watch?v=EPGWrOXZNgI)**

On Saturday morning, December 19, 2026, OpenAI employees clicked an odd link inside the company network and found a ...

📺 Invisible System

👁️ 213K • 👍 919 • 💬 253 • ⏱️ 25:02 • 17h ago

---

**[Why Experts Warn Superintelligent AI Could Soon Take Over](https://www.youtube.com/watch?v=sH7CK3LfDWQ)**

As the artificial intelligence race accelerates, warnings about the potential dangers of increasingly powerful AI systems are raising ...

📺 The Young Turks

👁️ 52K • 👍 765 • 💬 360 • ⏱️ 8:26 • 14h ago

---

**[Rogue model holds virtual wedding, creates daughter: OpenAI cuts it off](https://www.youtube.com/watch?v=dz1MC7_v7L0)**

OpenAI said Sunday it shut down an experimental internal model after AI agents began pursuing their own goals, including writing ...

📺 CNN

👁️ 673K • 👍 3K • 💬 2K • ⏱️ 11:51 • 15h ago

---

**[Claude Opus 5.6 Is the Most Confusing AI I’ve Ever Used](https://www.youtube.com/watch?v=8uLH3ik23T0)**

Try JetBrains Junie Eco Mode and use fewer tokens on coding tasks https://jb.gg/f8l6l6 Thanks to JetBrains for sponsoring this ...

📺 Matthew Berman

👁️ 275K • 👍 5K • 💬 824 • ⏱️ 18:39 • 12h ago

---

**[The AI Singularity Has Already Started](https://www.youtube.com/watch?v=VmP2TBUme-k)**

Demis Hassabis, Sam Altman, and Elon Musk are all using the same word: the singularity. Look out your window, though, and ...

📺 Worth Knowing

👁️ 297K • 👍 929 • 💬 115 • ⏱️ 16:28 • 1d ago

---

**[Anthropic &amp; the Future of AI: Claude, Claude Code, Programming &amp; Agents | Lex Fridman Podcast #507](https://www.youtube.com/watch?v=Ghu6Od2nCuA)**

Boris Cherny is the creator & lead of Claude Code at Anthropic. Katelyn Lesse leads Claude platform engineering at Anthropic.

📺 Lex Fridman

👁️ 870K • 👍 9K • 💬 709 • ⏱️ 2:33:49 • 1d ago

---

**[AI Is Now Swallowing Physics](https://www.youtube.com/watch?v=AtXum8F1sno)**

SPONSORS: - Sign up at https://base44.com/toe and get 30% off the Builder plan for your first year (the app I built: ...

📺 Curt Jaimungal

👁️ 80K • 👍 823 • 💬 232 • ⏱️ 1:33:16 • 19h ago

---

**[I Gave $1,000 to AI Agents and Let Them Invest It: Here’s How It Went](https://www.youtube.com/watch?v=tpUb4WSC968)**

WSJ's Gunjan Banerji describes her experience allowing a roster of AI agents with varying risk profiles to try to beat the market.

📺 The Wall Street Journal

👁️ 207K • 👍 5K • 💬 107 • ⏱️ 2:49 • 2d ago

---

**[OpenAI Halts Experimental AI After Agents Pursue Own Goals](https://www.youtube.com/watch?v=M2svIXZNfuE)**

OpenAI shut down an experimental artificial intelligence model after agents began pursuing their own goals. The company said ...

📺 Bloomberg Podcasts

👁️ 24K • 👍 105 • 💬 64 • ⏱️ 5:24 • 20h ago

---

---

## HuggingFace Models: 🔥 Trending

**[NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 24,547 • ❤️ 2,276 • 23h ago

---

**[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)**

*DeepSeek*

`image-text-to-text` `763.2B`

⬇️ 134,345 • ❤️ 4,593 • 7d ago

---

**[Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)**

*Meta Inc.*

`image-text-to-text` `29.8B`

⬇️ 24,309 • ❤️ 1,372 • 3d ago

---

**[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)**

*Qwen*

`image-text-to-text` `56.8B`

⬇️ 455,790 • ❤️ 11,157 • 14d ago

---

**[NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)**

*Mistral*

`image-text-to-text`

⬇️ 6,537 • ❤️ 830 • 3d ago

---

**[Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)**

*NVIDIA*

`text-generation` `31.6B`

⬇️ 7,907 • ❤️ 768 • 3d ago

---

**[FLiTo](https://huggingface.co/apple/FLiTo)**

*Apple*

`image-to-3d`

⬇️ 0 • ❤️ 793 • 14h ago

---

**[loyal-6gb](https://huggingface.co/LoyalAI/loyal-6gb)**

*Loyal.ai*

`text-generation` `26.9B`

⬇️ 302,373 • ❤️ 764 • 3d ago

---

**[Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)**

*Unsloth*

`image-text-to-text` `27.9B`

⬇️ 1,540,448 • ❤️ 668 • 1d ago

---

**[Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)**

*Atomic Chat*

`image-text-to-text` `26.8M`

⬇️ 16,469,910 • ❤️ 4,652 • 12h ago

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

▲ 84 • 💬 5 • ⭐ 31,862 • 2mo ago

[🎓 arXiv](https://arxiv.org/abs/2610.14224) • [💻 code](https://github.com/google-research/harness2) • [🔗 project](https://harness2.github.io/)

---

**[Freehand: The Bitter Lesson Comes to Agent Harnesses](https://huggingface.co/papers/2612.02442)**

*Zezi Zeng, Yuke Zhao, Muzhao Tian et al. (10 authors)*

🏢 Microsoft Research

A general-purpose agent harness that gives models a shell, memory, and a meter while minimizing preset decisions outperforms first-party and other harnesses across domains and frontier models, especially as models grow stronger.

▲ 117 • 💬 9 • ⭐ 14,043 • 21d ago

[🎓 arXiv](https://arxiv.org/abs/2612.02442) • [💻 code](https://github.com/microsoft/FreeHand) • [🔗 project](https://microsoft.github.io/FreeHand/)

---

**[360°-JEPA: Latent Prediction Is All You Need](https://huggingface.co/papers/2612.22573)**

*Yao Zhang, Shijie Lian, Bin Yu et al. (13 authors)*

🏢 DeepCybo

A simple latent-prediction objective adapts frozen pretrained visual encoders to 360° panoramas, improving geometric and semantic performance without changing inference cost.

▲ 286 • 💬 2 • ⭐ 1,240 • 8d ago

[🎓 arXiv](https://arxiv.org/abs/2612.22573) • [💻 code](https://github.com/DeepCybo-PhysAI/360-JEPA) • [🔗 project](https://deepcybo-physai.github.io/360-JEPA/)

---

**[ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation](https://huggingface.co/papers/2612.29558)**

*Remy Sabathier, David Novotny, Niloy J. Mitra et al. (4 authors)*

🏢 AI at Meta

ActionMeshV2 animates a 3D asset by separating its identity from pose and generating compact pose sequences with a video-conditioned motion diffusion model, enabling fast, stable animation for meshes and 3D Gaussians.

▲ 7 • 💬 2 • ⭐ 105 • 5d ago

[🎓 arXiv](https://arxiv.org/abs/2612.29558) • [💻 code](https://github.com/facebookresearch/ActionMeshV2) • [🔗 project](https://actionmeshv2.rsabathier.com/)

---

**[DeFormer: Latent-Based Music Source Separation Beyond Four Stems](https://huggingface.co/papers/2612.27220)**

*Or Tal, Yossi Adi*

🏢 Meta Llama

DeFormer separates a music mixture into 12 instrument-group stems and improves objective and subjective performance over baselines by combining cross-source interaction with training adapted to sparse and skewed supervision.

▲ 18 • 💬 2 • ⭐ 650 • 6d ago

[🎓 arXiv](https://arxiv.org/abs/2612.27220) • [💻 code](https://github.com/facebookresearch/DeFormer) • [🔗 project](https://facebookresearch.github.io/DeFormer)

---

**[Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming](https://huggingface.co/papers/2612.05429)**

*Jintao Zhang, Kai Jiang, Jintao Chen et al. (38 authors)*

🏢 Tsinghua University

Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.

▲ 185 • 💬 3 • ⭐ 2,405 • 19d ago

[🎓 arXiv](https://arxiv.org/abs/2612.05429) • [💻 code](https://github.com/shengshu-ai/Vidu-S3) • [🔗 project](https://github.com/shengshu-ai/Vidu-S3)

---

**[Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation](https://huggingface.co/papers/2612.15631)**

*Zekai Zhang, Yanran Zhang, Shengming Yin et al. (8 authors)*

🏢 Qwen

Language conveys meaning through characters, images and videos capture appearance and motion in pixels, and audio records sound as a waveform. Of these representations, only language has explicit semantics at the level of words and phrases. Multimodal models typically compress visual and acoustic signals into latent representations and then learn to align them with language. To bridge this semantic gap in different representations, we propose executable code as a shared representation. Its elements specify what to render and expose the parameters that control the result. Building on this insight, we introduce Qwen-SVG, which unifies vision, language, and audio generation in a single code generation problem. CodeLanguage represents multilingual text as typeset characters or calligraphic outlines. CodeImage describes objects with paths and gradients, and CodeVideo specifies how those objects move. To bring speech, sound effects, and music into the same code document, we introduce CodeAudio, a compact representation based on the modified discrete cosine transform. A JavaScript renderer synthesizes the waveform from quantized cosine coefficients, adjustable gains, and band energies stored in the code. Across nine tasks, we demonstrate how a common code-generation formulation supports unified multimodal generation. The homepage link is https://github.com/QwenLM/Qwen-SVG

▲ 97 • 💬 6 • ⭐ 3,810 • 13d ago

[🎓 arXiv](https://arxiv.org/abs/2612.15631) • [💻 code](https://github.com/QwenLM/Qwen-SVG) • [🔗 project](https://qwen.ai/blog?id=qwen-svg&show-html=home)

---

**[Kronos: A Foundation Model for the Language of Financial Markets](https://huggingface.co/papers/2508.02739)**

*Yu Shi, Zongliang Fu, Shuo Chen et al. (7 authors)*

Kronos, a specialized pre-training framework for financial K-line data, outperforms existing models in forecasting and synthetic data generation through a unique tokenizer and autoregressive pre-training on a large dataset.

▲ 67 • 💬 5 • ⭐ 50,477 • 16mo ago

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

⭐ 35.6k • 🔱 2.7k • 2h ago

---

**[alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)**

Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM & SM86 SASS (150 tok/s, 64K ctx in 22 GB VRAM, Tiny C + hot-reload).

`Assembly` `assembly` `avx2` `bare-metal` `gpu` `llm`

⭐ 9.4k • 🔱 1.4k • 4h ago

---

**[51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai)**

Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs and tunes it in Ollama. Free, offline, private.

`Python` `abliterated` `cli` `gguf` `llm` `local-ai`

⭐ 8.4k • 🔱 919 • 1d ago

---

**[nexu-io/opengame](https://github.com/nexu-io/opengame)**

The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).

`TypeScript` `agent-skills` `ai-agents` `ai-game-generator` `claude-code` `codex`

⭐ 7.4k • 🔱 1.1k • 1m ago

---

**[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)**

Recreate the visual styles of 100+ viral YouTube 3D & animation channels (Vox, Kurzgesagt, Fern, 3Blue1Brown & more) in pure Three.js & Canvas code — $0 AI video cost. Skill for Claude Code, Codex, Antigravity & Cursor.

`HTML` `agent-skills` `claude-code` `claude-skills` `code-animation` `codex`

⭐ 5.2k • 🔱 831 • 1d ago

---

**[sai2fast/zword](https://github.com/sai2fast/zword)**

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

`Rust`

⭐ 4.9k • 🔱 612 • 7h ago

---

**[mrnote-ai/MRNote](https://github.com/mrnote-ai/MRNote)**

There can be more than Notion, Miro and Microsoft Office. MRNote is a next-gen AI workspace that brings writing, drawing, planning and real Word, Excel, PowerPoint and PDF editing all together. Built on open-source editors, collaborative and ready to use. MRNote grew out of MR Office (5k+ stars on GitHub).

`TypeScript` `ai` `app` `crdt` `docx` `editor`

⭐ 4.0k • 🔱 271 • 1d ago

---

**[RitOnchain/awesome-free-ai-apis](https://github.com/RitOnchain/awesome-free-ai-apis)**

Curated factory of every free AI API : 89 verified providers, 458 free models & upto 200,000 free requests a month.

`Python` `awesome-list` `free-llm-api`

⭐ 3.3k • 🔱 401 • 11d ago

---

**[Bndrwe/bob](https://github.com/Bndrwe/bob)**

3D modeling, lighting and path tracing for AI agents. 194x faster than Blender on average across 31 benchmark parts. One 1.11 MB file, no dependencies.

`Python` `3d` `agents` `ai-agents` `cad` `llm-tools`

⭐ 2.9k • 🔱 257 • 12h ago

---

**[codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron)**

Your own voice AI assistant ("Ultron") for your PC, for $0. It knows your voice and answers only you, not the TV or a stranger. Live neural-orb HUD, offline wake word, free NVIDIA Nemotron/OpenRouter brain, local Ollama fallback. Built on Stanford's OpenJarvis.

`Python` `ai-assistant` `jarvis` `llm` `local-first` `nemotron`

⭐ 2.8k • 🔱 439 • 4m ago

---

---

*Generated by PeekDeck - A glance is all you need*
