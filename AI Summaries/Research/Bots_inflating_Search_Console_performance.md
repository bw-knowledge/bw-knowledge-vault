# Research Briefing: Bots inflating Search Console performance reports

### **Research Question:**
How are bots impacting Google Search Console (GSC) performance reports, and what are the key findings from Morningscore's recent investigation?

## **Summary:**
Morningscore's investigation (published 10 Dec 2026) revealed a massive discrepancy between Google Search Console click data and actual website visits (via Plausible analytics) for specific pages, suggesting that automated bot activity is being recorded as legitimate user clicks in GSC. The anomaly appears to have intensified around 31 October 2026. Corroborating research from Marie Haynes (published 5 Nov 2026) confirms widespread click spikes during the same period, though the impression patterns vary across different datasets.

## **Findings:**

### **Measured Data (Morningscore Investigation)**
|- **Scope:** Comparison of GSC clicks vs. Plausible analytics visits from Google for the period 10 November to 9 December 2026. [^1]
|- **Sample:** Data from one site (morningscore.io). [^1]
|- **Metrics & Discrepancies:**
    - **Normal Pages (14):** GSC clicks (2,350) and analytics visits (2,318) matched at **99%**. [^1]
    - **Bot-targeted Pages (28):** GSC reported **2,106 clicks**, while analytics recorded only **95 visits**, resulting in a **95% non-arrival rate**. [^1]
    - **Year-on-Year (YoY) Distortion:** 
        - GSC reported a **22% increase** in clicks (6,306 in 2025 to 7,717 in 2026). [^1]
        - Plausible recorded a **43% decline** in Google visits (7,254 to 4,139). [^1]
    - **Impression Anomaly:**
        - A single query accounted for **491.7m impressions**, representing **83.6% of reported impressions**, but only **190 clicks**. [^1]

### **Corroborating Industry Data (Marie Haynes/SEJ)**
|- **Scope:** Analysis of multiple websites across different industries monitored by Marie Haynes. [^3]
|- **Timeline:** Significant spikes identified between **31 October and 2 November 2026**. [^3]
|- **Key Pattern:** Sudden vertical spikes in Search Console clicks (2x to 6.5x) while **impressions and rankings remained flat**. [^3]
|- **Demographics:** Concentrated on **Desktop** users in the **United States** and **Canada**. [^3]
|- **Targeting:** Highly elevated CTRs (45% to 100%) on "deep" ranking pages (Positions 11 to 55, or Pages 2 to 6). [^3]

### **Suspected Bot Activity & Detection Signs**
|- **Timeline:** Sudden spike in activity starting around **31 October 2026**. [^1]
|- **Click Patterns:** 
    - Affected queries jumped from **0–4 clicks/day** (for ten months) to **38 clicks on 31 October** and **139 clicks on 2 November**. [^1]
|- **Detection Signs:**
    - **Impossible CTRs:** Reported CTRs of **11% at position 44**, and up to **89 clicks from 100 impressions** in a single day. [^1]
    - **Targeted Content:** The discrepancy was concentrated on competitor alternatives, free SEO tools, and course pages. [^2]
    - **No Correlation:** Activity occurred without corresponding ranking improvements, content updates, or marketing campaigns. [^1]
    - **Proxies:** Potential use of **non-US proxies** to bypass Google's bot filters. [^1]
|- **Attribution:** Sources suggest automated searches, scrapers, or AI bots are clicking results. [^1]

### **Google's Stance**
|- No official statement regarding the October 2026 anomaly.
|- **Historical Context:** John Mueller (Google) noted in 2021 that GSC does not filter out all bot traffic. [^1]

### **Diagnostic Guidance (Generic Check)**
Before diagnosing a sudden rise in impressions or clicks, verify:
1. **Ranking Changes:** Did positions significantly improve?
2. **Seasonality/Trends:** Is this a known seasonal pattern?
3. **Technical Tracking:** Is there a discrepancy between GSC and your site's analytics (e.g., GA4, Plausible)?
4. **Traffic Source/Location:** Are clicks coming from unexpected countries or non-user-agent patterns?

## **Uncertainty:**
|- The exact mechanism/tooling used by the bots (e.g., specific AI models or scraper configurations) is not confirmed.
|- **Data Divergence:** A significant discrepancy exists between the Morningscore report (noting a massive impression anomaly) and the SEJ report (noting flat impressions despite the click spike). The cause of this divergence is unknown.
|- The scale of the issue beyond `morningscore.io` is unknown as it rests on a single-site investigation.
|- Lack of server-log confirmation from Morningscore.

## **Counterevidence:**
|- The "normal" pages (14) showed a 99% correlation, suggesting the issue is not a universal GSC tracking bug but is targeted towards specific types of pages.

## **Unresolved Gaps:**
|- Confirmation of whether `num=100` queries are a factor.
|- Official acknowledgement or mitigation steps from Google.
|- Identifying if there is a broader industry-wide trend or if this is unique to certain page types.
|- **Impression Behavior:** Determining whether bot activity is characterised by "impression bloating" (as seen in the Morningscore data) or "impression-less clicks" (as seen in the SEJ data).

## **Sources:**
[^1]: [Search Engine Roundtable: Bots Impacting Google Search Console Performance Reports](https://www.seroundtable.com/google-search-console-performance-reports-bots-42730.html) (Read in full)
[^2]: [TechnSEO: Bot Clicks Inflated Search Console by 95% on 28 Pages: Morningscore](https://technseo.com/news/search-console-bot-clicks-95-percent-28-pages-morningscore) (Read in full)
[^3]: [Search Engine Journal: November Click Spikes In Google Search Console Are Bot Traffic – How To Filter Your Reports](https://www.searchenginejournal.com/november-click-spikes-in-google-search-console-are-bot-traffic-how-to-filter-your-reports/595834/) (Read in full)

## **Technical Decisions**

| Decision | Rationale |
|---|---|
| Used Plausible/GSC discrepancy as primary evidence | Core finding of the Morningscore research. |

## **Issues Encountered**

| Issue | Resolution |
|---|---|
| No direct link to `num=100` in primary sources | Noted as an unresolved gap/area for further investigation. |
