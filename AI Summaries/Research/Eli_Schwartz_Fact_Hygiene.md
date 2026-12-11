# Research Briefing: Eli Schwartz 'Fact Hygiene' Method

### **Research Question:**
What is the 'Fact Hygiene' method for correcting brand misinformation in LLMs, how does it compare to industry findings (e.s. Ahrefs), and what are the practical steps for implementation?

## **Summary:**
The 'Fact Hygiene' method, developed by Eli Schwartz, is a systematic approach to identifying and correcting incorrect or outdated information about a brand within Large Language Model (LLM) outputs. The core premise is that most brand-related AI errors are not "hallucinations" in the sense of total fabrication, but rather the result of the model retrieving **stale or contradictory data** from the web. The method focuses on fixing the "information substrate" (the sources) rather than attempting to influence the model itself.

## **Findings:**

### **The 'Fact Hygiene' Method (Confirmed via Post)**
1.  **Agree on a Fact List:** Collaborate with sales and product teams to define non-negotiable facts (e.g., pricing, features, contract terms, certifications, leadership, and company locations).
2.  **Conduct a Stress Test:** Use **blunt, yes/no questions** (e.g., *"Does Company X offer a free trial?"*) rather than open-ended ones to minimise model "flair" and bias.
3.  **Environment Control:** Always use **fresh, logged-out sessions** to ensure results reflect a real prospect's experience and are not biased by personal chat history.
4.  **Log and Trace:** Record every incorrect answer and its cited URL. Trace the error back to one of three root causes:
    *   **Owned Surfaces:** Outdated content on the company website, old PDFs, or "zombie" assets (e.g., legacy press releases).
    *   **Managed External Sources:** Outdated information on trusted platforms like LinkedIn, Crunchbase, Wikipedia, or Google Business Profile.
    *   **Unmanaged Third-Party Sources:** Information on Reddit, G2, competitor comparison sites, or industry forums.
5.  **Execute Corrections:**
    *   **Internal:** Update the website, use clear/unambiguous language, and implement Schema markup. Delete or `noindex` outdated assets.
    *   **Controlled External:** Update profiles on managed platforms.
    *   **Uncontrolled/Third-Party:** Post helpful, official updates on relevant threads (e.g., Reddit/forums) or contact publishers to request corrections.
6.  **Rerun Regularly:** Perform audits at least **quarterly** to catch new errors or shifts in model training/retrieval.

### **Industry Context & Comparison**
*   **Ahrefs (Digest #297):** Provides empirical support for the method, noting that approximately **19% of 217 AI answers regarding Ahrefs contained a false claim** (47 errors). [^1]
*   **Independent Frameworks (e.g., 10Louder):** Broaden the scope from mere accuracy to a full "Brand Visibility Audit," which includes measuring brand recognition, tone/positioning, and category-level awareness (appearing in results even when the brand isn't named). [^2]

### **Key Distinction**
The central claim is that brand errors are primarily **stale data** rather than pure hallucinations. Therefore, the solution is information management (cleaning the web) rather than prompt engineering or model training.

## **Implementation Tools**

### **Brand Fact Hygiene Checklist**
- [ ] **Identify Facts:** Have we consulted Sales/Product for the latest "Fact Bible"?
- [ ] **Setup Audit:** Are we using logged-out, incognito sessions?
- [ ] **Stress Test:** Are prompts blunt and binary (Yes/No) where possible?
- [ ] **Root Cause Analysis:** For every error, have we identified if the source is Owned, Managed, or Unmanaged?
- [ ] **Correction:** Have we updated the source *and* checked if it requires re-indexing?
- [ ] **Schedule:** Is a quarterly re-audit on the calendar?

### **Audit Log Template**

| Fact | Prompt | Engine | Logged-out? | Answer | Correct? | Cited URL | Root Cause | Fix Applied | Date |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

## **Uncertainty:**
- The exact speed at which "fixes" propagate through LLM retrieval (RAG) versus training data is unknown.
- The effectiveness of "unmanaged" corrections (e.g., Reddit updates) is anecdotal.

## **Counterevidence:**
- Some experts argue that "hallucination" is still the primary driver for many errors, particularly in reasoning-heavy tasks, which Fact Hygiene (focused on data substrate) may not address.

## **Unresolved Gaps:**
- Determining the optimal frequency for audits (monthly vs. quarterly) for fast-moving industries.
- Quantifying the "ROI" of fact hygiene in terms of improved conversion or reduced customer friction.

## **Sources:**
[^1]: Ahrefs Digest #297 (via handoff).
[^2]: [10Louder: How to Audit Your Brand's Visibility on LLMs](https://10louder.com/how-to-audit-your-brands-visibility-on-llms/) (Read in part).
[^3]: Schwartz, E. "Don't ignore wrong facts about you in LLMs." [Product Led SEO](https://www.productledseo.com/p/how-to-fact-check-what-llms-say-about) (Read in full).
