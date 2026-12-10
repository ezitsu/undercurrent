---
name: undercurrent
description: Research, prepare, verify, and publish the Korean daily AI briefing for The Undercurrent.
---

## Check the sources before writing

- Read public X timelines on [Nitter](https://nitter.tiekoetter.is/). Check the AI leader list below for every story candidate. Also check relevant official timelines such as [Hugging Face](https://nitter.tiekoetter.is/HuggingFace), [Anthropic](https://nitter.tiekoetter.is/AnthropicAI), and [OpenAI](https://nitter.tiekoetter.is/OpenAI). Check the post timestamp and open the linked announcement when available.
- Read public Reddit discussions on [SafeReddit](https://safereddit.com/), a Redlib instance. Start with [r/LocalLLaMA](https://safereddit.com/r/LocalLLaMA/) and [r/singularity](https://safereddit.com/r/singularity/). When only the listing loads, use the visible post title and comment count. Summarize comments only after reading them.
- Read [Hacker News](https://news.ycombinator.com/) or its [official RSS feed](https://news.ycombinator.com/rss). Link directly to the Hacker News discussion when citing its reactions.
- Confirm the response contains actual posts or feed entries. If a required source cannot be read, tell the user before writing or publishing.

## Check AI leaders for each story

Review all 16 public timelines during the edition's collection window. Fetch each timeline once per edition and reuse the posts across stories. For each candidate, review the posts for the people, organizations, product names, and technical terms involved. Open relevant posts to check context, especially when the post is a reply or quotes another account.

| Person | Public timeline |
| --- | --- |
| Sam Altman | [@sama](https://nitter.tiekoetter.is/sama) |
| Greg Brockman | [@gdb](https://nitter.tiekoetter.is/gdb) |
| Dario Amodei | [@DarioAmodei](https://nitter.tiekoetter.is/DarioAmodei) |
| Jack Clark | [@jackclarkSF](https://nitter.tiekoetter.is/jackclarkSF) |
| Demis Hassabis | [@demishassabis](https://nitter.tiekoetter.is/demishassabis) |
| Jeff Dean | [@JeffDean](https://nitter.tiekoetter.is/JeffDean) |
| Clément Delangue | [@ClementDelangue](https://nitter.tiekoetter.is/ClementDelangue) |
| Thomas Wolf | [@Thom_Wolf](https://nitter.tiekoetter.is/Thom_Wolf) |
| Andrej Karpathy | [@karpathy](https://nitter.tiekoetter.is/karpathy) |
| Simon Willison | [@simonw](https://nitter.tiekoetter.is/simonw) |
| Nathan Lambert | [@natolambert](https://nitter.tiekoetter.is/natolambert) |
| François Chollet | [@fchollet](https://nitter.tiekoetter.is/fchollet) |
| Yann LeCun | [@ylecun](https://nitter.tiekoetter.is/ylecun) |
| Sebastian Raschka | [@rasbt](https://nitter.tiekoetter.is/rasbt) |
| Andrew Ng | [@AndrewYNg](https://nitter.tiekoetter.is/AndrewYNg) |
| swyx | [@swyx](https://nitter.tiekoetter.is/swyx) |

For each candidate, record each account as having a relevant post, having no relevant post in the reviewed window, or being unavailable. Save the author, publication time, and direct post link for relevant posts. Use the strongest relevant posts in the article and distinguish company announcements from independent analysis, reproducibility checks, and criticism. Report gaps in coverage accurately.

## Publish an edition

1. Use the date in Korea Standard Time and state the collection window. Verify news claims against linked primary sources whenever possible and attribute company-reported measurements.
2. Use the latest `_src/YYYY-MM-DD.html` as the layout template. Write fresh Korean copy and link the observed discussions. Count only observed replies or comments and label the figures as a sample. Use Hacker News as the third source.
3. Save the source as `_src/YYYY-MM-DD.html`, the rendered page as `YYYY-MM-DD.html`, and a matching 1200 × 630 share image as `YYYY-MM-DD.og.png`. Update `index.html` to match the new issue and verify the routes, source labels, and image metadata.
4. Commit and push when the user requests publication. Check that GitHub Pages serves the dated edition and the updated index.
