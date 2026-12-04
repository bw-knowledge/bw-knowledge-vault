---
title: "Track competitor SEO strategy using XML sitemap snapshots"
author:
  - "Warren Hance"
platform: "LinkedIn"
created: 2026-12-04
source: "https://www.linkedin.com/posts/warren-hance-86869b122_another-unnecessarily-weird-seo-tip-use-share-7500432802899951618-rlL0/"
tags:
ContentType: "Post"
captured_via: "Telegram (pasted text)"
captured_at: "2026-12-04T17:23:14.044Z"
---

In summary, monitoring competitors' XML sitemaps for structural changes like new pages, removed pages, and directory expansion reveals their SEO strategy before ranking shifts occur, and can be automated with a simple Google Sheet and Apps Script tool.

## Suggested Topics

Competitive analysis, SEO monitoring, Technical SEO

## Matched Topics

[[Technical SEO]], [[SEO]], [[Strategy]]

## Headlines

- **Monitor competitor SEO moves by tracking XML sitemap changes weekly.** Comparing snapshots of competitor sitemaps reveals new pages, removed content, emerging categories, and content clusters that signal strategy shifts before rankings move.
- **XML sitemap lastmod dates are unreliable, but page additions and removals reveal real competitor activity.** Author notes that lastmod timestamps are often inaccurate but structural changes to sitemap contents accurately reflect competitor deployments.
- **Automated sitemap comparison tool categorises changes by directory to identify strategic patterns.** A Google Sheet and Apps Script tool categorises sitemap changes as new, removed, unchanged, or lastmod-changed, then groups results by directory to surface patterns across thousands of URLs.

## Things

- **People:** Warren Hance
- **Places:** None
- **Numbers:** 1 week; position 14 to 11
- **Things:** XML sitemap; Google Sheet; Apps Script
- **Concepts:** competitor analysis; content strategy; SEO deployment; ranking signals; directory structure; content clusters

---

## Full Post

Another unnecessarily weird SEO tip:
Use your competitor’s XML sitemap as a change log.

We spend loads of time looking at what competitors already rank for.
I’m increasingly more interested in what they’ve just shipped.

Take their XML sitemap.
Save a snapshot.
Come back a week later and compare it.

You can suddenly see:
• New pages launched
• Pages removed
• New categories appearing
• Location page rollouts
• New content clusters
• Whole directories suddenly getting a lot of attention

If a competitor adds:
/mens/linen-suits/
/mens/wedding-suits/
/summer-wedding-outfits/
/journal/what-to-wear-to-a-summer-wedding/
in the space of a week…

That’s probably more interesting to me than them moving from position 14 to 11 for a keyword.
You’re potentially seeing the strategy before the rankings follow it.

I’ve built a stupidly simple Google Sheet + Apps Script version that:
NEW
REMOVED
UNCHANGED
LASTMOD CHANGED
…and groups changes by directory so you can spot patterns rather than staring at thousands of URLs.

Set it to run once a week and you’ve basically got a little competitor deployment monitor.

Usual caveat: sitemap lastmod dates can be absolute nonsense, so I wouldn’t treat those as gospel.
But pages appearing and disappearing is much more interesting.

Your competitor’s SEO team is basically shipping in public.
I’ve put the Sheet and Apps Script in the comments if you want to nick it.
