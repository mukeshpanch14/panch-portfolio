---
title: "Cache Reads vs Cache Writes in Claude Code: Reading the /usage Prompt Cache Line"
seo_title: "Claude Code Cache Read vs Cache Write, Explained"
date: 2026-12-23 10:00
category: Claude Code
tags:
  - claude
  - claude-code
  - caching
  - tokens
  - developer-tools
slug: claude-code-cache-reads-vs-writes
author: Panch Mukesh
summary: What a cache read and a cache write actually are, what each costs, and how to read the new Prompt cache line in Claude Code's /usage screen.
status: published
series: Claude Code internals
---

In March I wrote about [1.83 billion cache read tokens across 1,142 Claude Code sessions]({filename}claude-code-caching.md). Since then, most people who land on that post arrive with a narrower question: what is the difference between a cache read and a cache write, and why does my bill care?

Claude Code now answers part of that on its own screen. Since v2.1.251, `/usage` shows a **Prompt cache** line for your session. This post walks through what it means, line by line.

---

## The short answer

Every turn, Claude Code re-sends your whole session to the API: the system prompt, your project context, and every message and tool result so far. Caching decides how much of that gets processed again.

- A **cache write** is the first time a chunk of that request is stored. You pay a little more than normal input for it.
- A **cache read** is every later request that reuses the stored chunk. You pay a fraction of normal input for it.

| Token type | What it is | Price vs normal input |
|------------|------------|-----------------------|
| Fresh input | Processed from scratch | 1× |
| Cache write, 5-minute lifetime | Stored for the first time | 1.25× |
| Cache write, 1-hour lifetime | Stored for the first time, kept longer | 2× |
| Cache read | Reused from the cache | 0.1×, and lower on some newer models |

So a write is a small, one-time premium, and every read after it is roughly ten times cheaper than processing the same tokens fresh. In a long session, reads should dwarf everything else. In the 65 days I tracked for the March post, the cache served 1.83 billion tokens against 2.93 million tokens I actually typed, about 625 to one.

---

## Where the numbers show up

Run `/usage` and look at the **Session** block. The "Usage by model" line splits your tokens four ways:

```text
Usage by model:
   [model]:  1.2k input, 5.3k output, 940.0k cache read, 50.0k cache write
```

My tracker from the March post predates this screen, but its numbers map onto the same columns. Take the 2 hour 57 minute session I wrote about there: 354 input tokens across 230 turns, about 162 output tokens for every input token, and 25.6 million cache read tokens. Almost everything Claude processed came from the cache.

Input is what you typed plus small per-turn overhead. Cache write is what got stored this session. Cache read is what got reused. If cache read isn't the biggest number by far, something is breaking your cache.

---

## Reading the Prompt cache line

Right under that, newer versions add one line that summarises the whole session's caching. Here's the example from Claude Code's own docs:

```text
Prompt cache (main):   14 requests · 91% of input tokens from cache · 2 misses (last 6m 10s ago, 310.2k tokens re-cached) · 1 expected rebuild (compaction or tool-result clearing) · warm (1h TTL, last activity 40s ago)
```

The closest number I have from my own sessions is the share served from cache, which I measured as cache reads divided by everything that went in. It was 94% for that 3-hour session and 97.1% for another I sampled, so both would sit at the top of the range this line shows.

Piece by piece:

1. **Requests** is how many API calls the main conversation made. Subagents aren't counted here.
2. **% of input tokens from cache** is your hit rate. Above 90% is normal for a working session.
3. **Misses** are requests that re-processed content the cache already held. Each one is a surprise write you paid for. Since v2.1.260 the line can also name a likely cause, such as "tool definitions changed".
4. **Expected rebuilds** are misses Claude Code caused on purpose, by compacting or clearing old tool results. These are fine.
5. **Warm or cold** tells you whether the cache is still alive right now, and which lifetime it's on.

The number I watch is misses. A healthy session has a few. If it keeps climbing, something in the front of your request keeps changing.

---

## What turns a read into a write

The cache matches the start of each request exactly. Claude Code orders the request so the parts that rarely change come first: system prompt and tool definitions, then project context like CLAUDE.md, then the conversation. Change anything near the front and everything after it is written again.

These actions cost you one slower, more expensive turn while the cache rebuilds:

- Switching models with `/model`, since each model has its own cache
- Changing effort level on most models
- Turning fast mode on or off
- Connecting or removing an MCP server, when its tools load upfront instead of on demand
- Compacting the conversation
- Piling up many screenshots, until older ones get dropped
- Upgrading Claude Code, which shows up as an uncached first turn after a restart

These don't touch the cache:

- Editing files Claude already read
- Editing CLAUDE.md mid-session (it only reloads after `/clear`, `/compact` or a restart)
- Changing permission mode
- Running skills and commands
- `/rewind`, which goes back to a prefix that's already cached
- Starting a subagent, which builds its own cache and leaves yours alone (more on handing work to subagents in [this post]({filename}subagent-handoff-architecture.md))

My own clearest example of a rebuild came from a reset, not a miss. At turn 80 of that 3-hour session, cache reads dropped to zero and Claude Code wrote 82,269 tokens to the cache in one go, because I had cleared the session. A model switch or an MCP change mid-task looks the same in the numbers: reads fall, and a large write follows.

---

## An update to my March post

Two things I wrote in March are now out of date, so here they are corrected.

**The cache doesn't always last 5 minutes.** On a Claude subscription, within your plan's usage, the main conversation gets a 1-hour cache. On an API key, a cloud provider, or once you're past your plan's limit, it's 5 minutes. Subagents get 5 minutes either way. You can set it yourself with the `promptCacheTtl` setting. To check which one your writes used, run:

```bash
claude -p "hello" --output-format json
```

Then look at `usage.cache_creation`: one-hour writes show under `ephemeral_1h_input_tokens` and five-minute writes under `ephemeral_5m_input_tokens`.

**The minimum cacheable size depends on the model.** I wrote 1,024 tokens. It ranges from 512 to 4,096 tokens depending on the model. With Claude Code's system prompt alone running to tens of thousands of tokens, you clear it either way.

---

## What I'd do with this

1. Pick your model and effort level at the start of a session, not halfway through a task.
2. Compact at a natural break between tasks. If you want to abandon a path, `/rewind` instead, since it reuses a cached prefix.
3. Check the misses count after a session that felt slow or expensive.
4. If you're on API billing and often step away for more than 5 minutes, try a 1-hour cache. It costs 2× on writes instead of 1.25×, so it only pays off if you actually come back after breaks.

---

## The short version

A cache write is Claude Code paying a little extra to remember your session. A cache read is it using that memory for a tenth of the price. The Prompt cache line in `/usage` now tells you how often that's working, and when it isn't, what probably broke it.

---

*Facts checked on Dec 23, 2026 against Claude Code's [prompt caching](https://code.claude.com/docs/en/prompt-caching) and [costs](https://code.claude.com/docs/en/costs) docs and the [Claude API prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) pricing.*
