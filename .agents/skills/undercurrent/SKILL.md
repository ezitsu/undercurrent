---
name: undercurrent
description: Research, prepare, verify, and publish the Korean daily AI briefing for The Undercurrent.
---

## Check the sources before writing

- Read public X timelines on [Nitter](https://nitter.tiekoetter.is/). Check the AI leader list below for every story candidate. Also check relevant official timelines such as [Hugging Face](https://nitter.tiekoetter.is/HuggingFace), [Anthropic](https://nitter.tiekoetter.is/AnthropicAI), and [OpenAI](https://nitter.tiekoetter.is/OpenAI). Open the relevant announcement and leader post threads, and read the visible replies as well as the original posts. Check timestamps and follow links to the announcements when available.
- Read public Reddit discussions on [SafeReddit](https://safereddit.com/), a Redlib instance. Start with [r/LocalLLaMA](https://safereddit.com/r/LocalLLaMA/) and [r/singularity](https://safereddit.com/r/singularity/). Read the body of each post or comment before citing its opinion. Listing counts may inform the edition's activity chart.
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

For each candidate, record each account as having a relevant post, having no relevant post in the reviewed window, or being unavailable in the research notes. Save the author, publication time, and direct post link for relevant posts. Keep account-by-account check results in the research notes.

## Find the X posts driving each discussion

- Use the issue's product names, people, and technical terms to find the original announcement, independently written posts, and quote posts. Look across the watchlist, public search when available, and related posts, quotes, and replies surfaced by the sources. A heavily discussed post can lead to another relevant thread.
- Prioritize posts directly about the issue that draw substantive replies, reposts, or quotes. Use likes and views as additional context when available, accounting for how recently the post was published. Read prominent replies and include evidence-based counterarguments that bring a distinct point to the discussion.
- Follow the strongest relevant threads until the main claims and disagreements are covered. Let the available discussion determine the sample size. Record which threads were reviewed and describe the coverage as what was visible through the sources consulted.

## Write industry voices and Person of the Day

- In each article's 업계의 목소리 section, summarize the claims people made, the reasons or evidence they gave, and where they disagreed. Attribute each summary and link the posts or comments it draws on. Identify whether the view comes from an announcement author, a practitioner, or an independent commentator when that matters.
- Use a source panel only when it contains a substantive, attributable view. Leave out empty panels, missing-opinion notices, and engagement totals from the summaries. Keep those totals in the edition's activity chart.
- Add a 반응 온도 chart under 업계의 목소리 when the public replies and comments support it. Use the issue's principal X discussions and a documented sample per story and platform. Use one opinion per author and skip duplicates, self-replies, promotional posts, and unrelated or context-free reactions. Classify explicit support or praise as positive, criticism or concern as negative, and questions, clarification, or mixed assessments as neutral. Count each classified opinion once and show percentages with the number analyzed. Link the reviewed threads and classified posts. Keep very small samples in the qualitative summaries and describe the percentages as observations about the sample.
- Close each edition with 오늘의 인물. Include age as of the edition date, nationality, education, and major professional milestones. Verify age and nationality in reliable public profiles. Identify the school, degree, and whether the person completed the program when the record establishes those details. State any material uncertainty in the public record. Build a dated career timeline around consequential roles, projects, or achievements and link each entry to its source. For researchers, include influential papers with original links and explain their impact on later research or practice.
- Explain why the person matters to the day's story. Put the relevant public statement and its context in a separate part of the profile, with a short sourced quote and a faithful Korean translation when applicable. Verify the full profile appears at the end of the edition.

## Add charts, videos, and a podcast appendix

- Add interactive charts inside articles when verified measurements help explain the story. Label units, benchmark conditions, and the primary source. Keep values visible and make comparisons usable by keyboard. Chart reported, comparable measurements and explain meaningful differences in scope.
- Include a relevant video when it demonstrates the product, experiment, or workflow better than text alone. Verify the title and publisher, label what to look for, and include a direct playback link. Use an official embed when available.
- Check the [Latent Space feed](https://www.latent.space/feed) and other relevant podcasts for recent episodes. When a worthwhile episode has a public transcript, read the relevant passages and add an appendix with the episode, guest, date, and specific takeaways grounded in what was said. Link the transcript and playback, and include time ranges where available. Distinguish the guest's claims from corroborated facts.

## Publish an edition

1. Use the date in Korea Standard Time and state the collection window. Verify news claims against linked primary sources whenever possible and attribute company-reported measurements.
2. Use the latest `_src/YYYY-MM-DD.html` as the layout template. Write fresh Korean copy and link the observed discussions. Count only observed replies or comments and label the figures as a sample. Use Hacker News as the third source.
3. Save the source as `_src/YYYY-MM-DD.html` and the matching 1200 × 630 share image as `YYYY-MM-DD.og.png`. Run `python3 scripts/build_editions.py YYYY-MM-DD` to build the dated edition, update `index.html`, and refresh the footer links to editions published during the seven calendar days ending on the latest edition date. Verify the routes, archive links, source labels, image metadata, and closing person section.
4. Commit and push when the user requests publication. Check that GitHub Pages serves the dated edition and the updated index.
