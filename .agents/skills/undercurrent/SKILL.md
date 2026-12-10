---
name: undercurrent
description: Research, prepare, verify, and publish the Korean daily AI briefing for The Undercurrent.
---

## Check the sources before writing

- Read public X timelines on [Nitter](https://nitter.tiekoetter.is/). Start with relevant public accounts such as [Hugging Face](https://nitter.tiekoetter.is/HuggingFace), [Anthropic](https://nitter.tiekoetter.is/AnthropicAI), and [OpenAI](https://nitter.tiekoetter.is/OpenAI). Check the post timestamp and open the linked announcement when available.
- Read public Reddit discussions on [SafeReddit](https://safereddit.com/), a Redlib instance. Start with [r/LocalLLaMA](https://safereddit.com/r/LocalLLaMA/) and [r/singularity](https://safereddit.com/r/singularity/). When only the listing loads, use the visible post title and comment count. Summarize comments only after reading them.
- Read [Hacker News](https://news.ycombinator.com/) or its [official RSS feed](https://news.ycombinator.com/rss). Link directly to the Hacker News discussion when citing its reactions.
- Confirm the response contains actual posts or feed entries. If a required source cannot be read, tell the user before writing or publishing.

## Publish an edition

1. Use the date in Korea Standard Time and state the collection window. Verify news claims against linked primary sources whenever possible and attribute company-reported measurements.
2. Use the latest `_src/YYYY-MM-DD.html` as the layout template. Write fresh Korean copy and link the observed discussions. Count only observed replies or comments and label the figures as a sample. Use Hacker News as the third source.
3. Save the source as `_src/YYYY-MM-DD.html`, the rendered page as `YYYY-MM-DD.html`, and a matching 1200 × 630 share image as `YYYY-MM-DD.og.png`. Update `index.html` to match the new issue and verify the routes, source labels, and image metadata.
4. Commit and push when the user requests publication. Check that GitHub Pages serves the dated edition and the updated index.
