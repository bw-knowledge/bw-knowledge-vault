# Research Briefing: Quality Rater Guidelines Update and AI Mode Schema Integration

**Research Question:** What are the key changes in the December 2026 Google Search Quality Rater Guidelines, and how does Google's "AI Mode" interact with structured data (schema markup)?

**Date:** 2026-12-11

**Summary:**
Google released an updated version of its Search Quality Rater Guidelines on 10 December 2026, focusing on query interpretation, outdated content, and mildly misleading content. Simultaneously, during a Google Search Central event in Zurich, Google clarified that "AI Mode" does not read raw schema markup at the moment of a query; instead, it draws on "indexed entities" that have been cleaned and filtered from structured data during the indexing process.

## Findings

### **Part A: Search Quality Rater Guidelines Update**

**Version and Date:**
The update was released on **10 December 2026**, replacing the previous version dated 11 September 2025. [^1]

**Key Changes:**
* **Multi-part Queries:** A new dedicated section provides guidance on interpreting and satisfying searches that involve multiple distinct user intents. [^1]
* **Page Quality (PQ) Guidance:**
    * **Outdated Content:** New specific guidance on evaluating the quality of content that may no longer be accurate or relevant. [^1]
    * **Mildly Misleading Content:** A new subsection was added (expanding the Low Quality section) specifically to identify and rate "Mildly Misleading Main Content." [^1]
* **Needs Met (NM) Enhancements:**
    * **Highly Meets+ (HM+) Rating:** Introduction of a new rating tier for results that almost achieve a "Fully Meets" status but fall slightly short, particularly for queries with two strong user intents. [^1]
    * **Simplified Instructions:** Streamlined guidance for the Needs Met category. [^1]
* **Query Interpretation:** Expanded instructions for understanding user intent and distinguishing between block content and landing page value. [^1]
* **AI-Generated Content & YMYL:** The guidelines reinforce that content created with little to no effort, originality, or added value—including much automated/AI-generated text—should receive a **Lowest** rating (Section 4.6.6). For **YMYL** (Your Money or Your Life) topics, accuracy and expert consensus remain critical, and updated guidance on outdated content is particularly relevant here. [^1, ^2]

### **Part B: AI Mode and Structured Data**

**The "AI Mode" Clarification:**
At the **Search Central Live event in Zurich on 4 December 2026**, Google presented slides that addressed a common misconception. [^3]
* **The "Myth":** A Google slide explicitly labelled the statement **"AI Mode reads raw page JSON-LD directly at query time"** as a **myth**. [^3, ^4]
* **The Reality (The Entity Pipeline):** Google's pipeline involves cleaning and filtering schema.org markup into **indexed entities** during the crawling/indexing phase. AI Overviews and AI Mode then draw on these pre-built, filtered entities to support their responses, rather than reading the raw markup live at the moment of a query. [^3, ^5]

**Alignment with Official Documentation:**
This presentation aligns with Google's official "Optimising for generative AI features" guide (last updated 2 December 2026), which states that structured data "isn't required for generative AI search" and that "there's no special schema.org markup you need to add." [^2, ^3]

**Critical Schema Types and Properties for AI Mode:**
While no "special" AI schema exists, maintaining accurate existing markup is vital because it feeds the entity index used by AI Mode.
* **Key Categories:** Shopping, events, and reviews are primary beneficiaries of this entity-based approach. [^3]
* **High-Value Properties:** Precise data points are critical to prevent AI hallucinations and ensure accuracy in AI responses. Key properties include:
    * **Commerce:** Exact sale prices, currencies, taxes, and promo end dates. [^3, ^4]
    * **Product/Identity:** GTINs, SKUs, and ISO-8601 dates. [^3]
    * **Other:** License values and stable IDs for user-generated content. [^3]

## **Uncertainty**
* While the pipeline is described, the exact "cleaning and filtering" algorithms used to transform markup into entities remain proprietary and undisclosed.

## **Counterevidence**
* None identified; the event presentation and official documentation are consistent.

## **Unresolved Gaps**
* The exact threshold for how much "effort" or "originality" is required to avoid a "Lowest" rating for AI-assisted content remains subjective for raters.

## **Sources**
[^1]: [Search Engine Roundtable: Google Search Quality Raters Guidelines Updated After Almost 15 Months](https://www.seroundtable.com/google-search-quality-raters-guidelines-updated-42734.html) (Read in full).
[^2]: [Google Search Central: Optimising for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) (Read in full).
[^3]: [Search Engine Journal: Google Explains Where Structured Data Fits In AI Mode](https://www.searchenginejournal.com/google-shows-how-structured-data-reaches-ai-mode-answers/600308/) (Read in full).
[^4]: [WebVisiblity: Google says AI Mode never reads your JSON-LD live](https://www.webvisiblity.com/news/google-zurich-schema-ai-mode-index-not-json-ld) (Read in part).
[^5]: [Hingewise: Google: AI Mode Doesn't Read Raw JSON-LD at Query Time](https://hingewise.com/google-ai-mode-json-ld-structured-data/) (Read in part).

**Implementing schema for entity clarity remains the most effective way to ensure AI Mode accesses accurate and precise information about your business.**
