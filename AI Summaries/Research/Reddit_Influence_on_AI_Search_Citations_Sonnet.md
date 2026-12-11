---
created: 2026-12-11
type: research-briefing
status: draft
agent: researcher
research_question: "How much does Reddit influence which sources AI search engines cite, and what does that mean for brands?"
matched_topics:
  - "[[Reddit]]"
  - "[[SEO]]"
  - "[[Generative Engine Optimisation (GEO)]]"
  - "[[Large Language Models (LLMs)]]"
  - "[[Digital PR]]"
  - "[[Reviews]]"
---
# Research Briefing: Reddit's influence on AI search citations

### **Research Question:**
How much does Reddit influence which sources AI search engines cite, and what does that mean for brands?

## **Summary:**
Reddit's influence depends on the engine: it is a major citation source in Google's AI surfaces and a minor, volatile one in ChatGPT, Copilot and (in some tests) Perplexity. Published figures disagree widely because studies differ in engine, prompt set, date and metric, so no single "Reddit share" is reliable. For brands, Reddit is worth treating as a Google-facing and customer-insight channel, not a guaranteed route into ChatGPT. The vault's own clippings assert Reddit's importance but contain no measured data; all numbers below are web-sourced.

## **Findings:**
- **Google AI Overviews cite Reddit most consistently.** In one tracker's October data, Reddit was 8.5% of AI Overviews citations, 4.6% of AI Mode, 4.3% of Gemini, 3.0% of Perplexity, 1.0% of ChatGPT and 0.3% of Copilot.[^1] A separate September 2026 snapshot found Reddit was 7.8% of AI Overviews citations on shopping questions (13 of 166, a small sample) against 1.1% across five API-queried assistants.[^2] A 14-day test on 96 B2B SaaS buying questions found Reddit cited in 23.4% of AI Overviews answers and in none of 1,344 ChatGPT or 1,344 Perplexity answers.[^3]
- **Pooled studies still rank Reddit near the top.** Profound's analysis of more than 4 billion citations (August 2024 to late October 2025) put Reddit first overall at 3.11% of citations, ahead of YouTube (2.13%) and Wikipedia (1.35%). It ranked first on Perplexity, second on ChatGPT, third on AI Mode and 31st on Copilot.[^4]
- **ChatGPT's use of Reddit has swung sharply.** Semrush reported ChatGPT sharply cutting Reddit and Wikipedia citations in September 2025, with a disputed cause (Google removing the `num=100` parameter versus an attempt to avoid over-citing single sites).[^5] A tracker reported Reddit's share of ChatGPT citations falling from 6.8% to 0.7% across a fixed prompt set.[^1] Semrush later cited provisional Promptwatch data of a fall from 3.8% to 0.5% in August 2026.[^6] Profound separately reported ChatGPT fan-outs explicitly adding Reddit rising from 0.15% to 3.68% between January and late May 2026.[^4]
- **Citation is not the same as retrieval.** One documented case showed ChatGPT retrieving 84 Reddit threads without citing any, and Perplexity listed Reddit pages in its sources 44 times without linking them.[^3] [^6] Citation counts therefore understate how far Reddit shapes answers.
- **What gets cited is not simply the most-upvoted content.** Semrush reported that 80% of cited Reddit posts had fewer than 20 upvotes.[^6] Profound found that cited material tended to be question-and-answer in structure, gave a direct recommendation and admitted trade-offs; the average cited post was about a year old; negative brand sentiment was cited slightly more often (6.1%) than positive (5.0%).[^4]
- **Vault clippings assert influence without measuring it.** The Drum states that LLMs "increasingly cite Reddit discussions as credible sources" and advises Reddit monitoring and AMAs.[^7] Maitrics says creator content, reviews and Reddit threads "feed what AI assistants say about a brand".[^8] A Growth Memo-derived clipping advises testing whether third-party sites "like reddit and G2" earn citations in your category.[^9]
- **Implication for brands (author's inference from the above).** Check which engines cite Reddit for your category's buying prompts before investing; treat Reddit as insight into customer language and sentiment; contribute disclosed, useful answers rather than promotion. Semrush's own guidance is "You don't need a Reddit strategy. You need a customer strategy", and it scaled back its own Reddit focus in May 2026 because of volatile citation share.[^6] Moderators are also pushing back: r/Biohackers restricted posting after companies targeted it for answer engine optimisation.[^6]

## **Uncertainty:**
- Metrics are not comparable: "share of citations", "share of answers citing Reddit" and "share of prompts" are mixed across sources. Semrush's "roughly 60% to 10% of ChatGPT responses" is an answer-level figure and is not comparable to the 6.8% to 0.7% citation-share figure.[^5] [^1] [^6]
- Several figures reached me second-hand. The Promptwatch, Meltwater and Tinuiti numbers are quoted from a Semrush article and not checked at source; Promptwatch is described there as provisional.[^6]
- The Search Engine Land article is dated 8 December 2026 but gives months without years ("May to October"). I assumed the 2026 tracking window but did not confirm it.[^1]
- The PeakMetrics study queried models through APIs with search enabled, which may not match consumer apps, and its AI Overviews sample is small (93 overviews).[^2]
- Several sources are vendors with products to sell (Semrush, PeakMetrics, LoudFace, Profound). Profound's Reddit study was done in collaboration with Reddit.[^4]

## **Counterevidence:**
- Reddit is close to absent from ChatGPT and Perplexity in the LoudFace B2B SaaS test, and under 1% of assistant citations in the PeakMetrics sample.[^2] [^3] This contradicts the vault's general claim that LLMs "increasingly cite" Reddit.[^7]
- Reddit was second to YouTube in AI Overviews in the B2B SaaS test (4.8% of cited sources against YouTube's 10.3%), so it is not the largest community source there.[^3]
- Gemini's Reddit citations were reported to fall 88% between two half-months of October 2026, and Claude never cited Reddit in the PeakMetrics sample.[^6] [^2]
- Engines behave differently from one another: the same tracker shows Reddit at 8.5% of AI Overviews citations but 1.0% of ChatGPT in October, so results for one engine do not transfer.[^1]
- One dataset cited by Semrush found Reddit occupied about 27% of ChatGPT's search slots during query processing but only 0.35% of visible ChatGPT citations, which suggests visible citations understate Reddit's role in retrieval.[^6]

## **Unresolved Gaps:**
- No independent, reproducible dataset isolating the causal effect of brand activity on Reddit upon AI recommendations. Existing studies measure what is cited, not whether a brand's participation changed an answer.
- Not tested: UK-specific prompts and UK sectors relevant to the agency's clients.
- Original Promptwatch, Meltwater, Tinuiti and Profound reports not read in full.
- Reddit Answers (Reddit's own AI product) and Reddit's data-licensing deals with AI companies were not investigated.
- The vault has no measured Reddit citation data; `Topics/Reddit.md` is a stub.

## **Sources:**
[^1]: Search Engine Land, "5 unexpected findings from a year of tracking AI answers", 8 December 2026 (read in part): https://searchengineland.com/tracking-ai-answers-year-unexpected-findings-503814
[^2]: PeakMetrics, "Reddit dominates Google's AI Overviews. The assistants barely cite it.", measured 30 September 2026 (read in part): https://www.peakmetrics.com/free-tools/ai-perceptions/citation-sources
[^3]: LoudFace, "Reddit SEO for B2B SaaS: We Read 4,032 AI Answers", 13 November 2026 (read in part): https://www.loudface.co/blog/reddit-seo
[^4]: Josh Blyskal and Sartaj Rajpal, summarising Profound's Reddit and AI search analysis, updated 2 September 2026 (read in part; web-sourced secondary write-up): https://www.joshblyskal.com/research/reddit-ai-search-data
[^5]: Semrush, "The Most-Cited Domains in AI: A 3-Month Study" (read in part): https://www.semrush.com/blog/most-cited-domains-ai/
[^6]: Semrush, "Reddit strategy for AI visibility: What's changed for 2027?" (read in part; contains second-hand Promptwatch, Meltwater, Tinuiti and Inc. figures): https://www.semrush.com/blog/reddit-strategy-for-ai-visibility/
[^7]: Vault: `Clippings/Telegram/Digital PR is the way to win over LLMs The Drum.md` (read in part; lines 27, 99-109). Cites https://www.vogue.com/article/men-are-using-reddit-to-shop-what-does-it-mean-for-brands
[^8]: Vault: `Clippings/Telegram/Every CMO in New York this week was describing the same problem Maitrics.md` (read in part; line 91)
[^9]: Vault: `Clippings/Telegram/How to build an AI SEO strategy that outlasts tactics.md` (read in part; line 147). Source URL: https://www.growth-memo.com/p/how-to-build-an-ai-seo-strategy-that

## Technical Decisions

| Decision | Rationale |
|---|---|
| Reported figures by engine, not as one blended number | Studies show the engines behave very differently, and blended figures mostly reflect the heaviest citer |
| Labelled second-hand figures | Several numbers come via Semrush and were not checked at source |

## Issues Encountered

| Issue | Resolution |
|---|---|
| Vault clippings contain claims but no data | Used web sources for figures and labelled them as web-sourced |
| Conflicting ChatGPT figures across studies | Reported each with its metric and window, and listed the conflict under Uncertainty |

## Visual/Browser Findings
- None. All sources were read as extracted text.

---

*Update this file after every 2 view/browser/search operations*
