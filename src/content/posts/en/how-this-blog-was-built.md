---
title: "How This Blog Was Built"
description: "A construction log: what I kept from the Atrom template, what I rebuilt, and how this Astro blog actually works."
pubDate: 2026-12-18
lang: en
category: building
issue: "04"
coverTheme: indigo
tags: ["Astro", "Blogging", "Building"]
---

This is the first "construction log" on this blog. It is not an Astro tutorial — just a record of the choices made while building the site, so I can look back at them later and perhaps help someone else who wants a blog of their own.

## The starting point: a good-looking template

The first thing I chose was [astro-art-template](https://github.com/webvs2/astro-art-template) on GitHub. It is maintained by webvs2, and the design is clean: generous white space, a pill-shaped navigation bar, black text with italic serif accents, and a soft pink glow.

When I opened it, though, I found that it was essentially a landing-page template: four pages — home, product, value, stories — filled with demo copy about "intelligent technology". There was no article system, and Cloudflare was the default deployment target.

So my job was not to change a few words. It was to keep the visual language and rebuild everything else.

## What I kept

- **The mood**: a warm off-white background, black-and-white contrast, a rounded pill navigation.
- **The typographic contrast**: sans-serif body copy paired with italic serif as an emotional pause in the headings.
- **The soft colour**: the coral glow behind the portrait area, a reminder that restraint does not have to mean coldness.

## What I rebuilt

**1. Information architecture**

The pages became a real blog structure:

- Home: who I am and what I have been writing lately;
- Writing: browse by category or open a single note;
- About: a place to answer "who are you?";
- RSS: for people who prefer to follow along in a reader.

**2. The content system**

Posts are managed with Astro's Content Collections, and every post is a Markdown file. Chinese and English each keep their own copy with the same structure; to add a new note, I only need to place one file in `src/content/posts/zh` and one in `en`.

**3. The deployment**

I removed the Cloudflare adapter and Wrangler configuration, switched to a static build, and let GitHub hold the code and Vercel host the site. With no server-side logic, there is also less to maintain.

**4. A bilingual voice, not just bilingual labels**

Writing in two languages is more than swapping Chinese characters for English words. Headlines, buttons, date formats, RSS feeds, and page descriptions were each written separately. The language switch tries to keep the reader on the same article instead of sending them back to the home page.

## About "my content"

There is no "intelligent technology" copy from the template left on this site. The avatar is my GitHub avatar; the introduction, location, and work status come from my GitHub profile; the four notes are opening pieces written around those facts.

I have to be honest: these texts were drafted, translated, and assembled with the help of an AI assistant. The ideas, and whatever finally stays here, still need to be claimed by me through reading and revising them over time. That process itself will probably become part of the blog.

## Technical list

- **Framework**: Astro 6, static output;
- **Content**: Markdown + Content Collections;
- **Styling**: plain CSS, no UI framework;
- **Hosting**: GitHub + Vercel;
- **Feeds**: RSS (Chinese / English);
- **Template**: webvs2/astro-art-template (MIT).

## What comes next

First, make writing a habit. Then, bit by bit, turn this codebase into something I genuinely understand. Maybe I will change the theme, add comments, or connect a newsletter later — or maybe I will add nothing at all. For now, it can simply sit here quietly and wait for the next note.
