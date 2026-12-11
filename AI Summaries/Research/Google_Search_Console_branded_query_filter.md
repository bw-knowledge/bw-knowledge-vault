# Research Briefing: Google Search Console Branded Query Filter Update

**Research Question:** What was the Google Search Console branded query filter change on 5 December 2026, and how does it affect reporting?

**Date:** 2026-12-11

**Summary:**
On 5 December 2026, Google implemented "precision improvements" to how branded queries are classified within Google Search Console (GSC). This change caused a visible shift in reported data: queries previously classified as "branded" were reclassified as "non-branded" if they did not strictly meet the new, tighter criteria. This is an internal reporting change and does not reflect any change in actual Google Search traffic or user behavior.

## Findings

### **Official Google Statement**
Google's Search Status Dashboard (Data Anomalies page) states:
> "Due to precision improvements in branded query classification, you may see a decrease in clicks and impressions when filtering to branded queries starting from December 5, 2026. This change is internal to Search Console and doesn't affect Search." [^1]

### **Scope and Implementation**
* **User Interface (UI):** The change is immediately visible in the GSC Performance report when applying the "Branded" or "Non-branded" filters.
* **Search Analytics API:** Contrary to some reports suggesting it is UI-only, the official Google API documentation confirms that `brandedClassification` is a supported dimension (with values `BRANDED` and `NON_BRANDED`) and has been available since 16 November 2026. [^2]
* **Looker Studio & Third-Party Tools:** While the API supports the dimension, support in Looker Studio connectors and other third-party tools may vary. Users of these tools may still need to rely on regex-based brand filters until their connectors are updated to support the new `brandedClassification` field. [^3]

### **Retroactivity and Data History**
There is conflicting information regarding how far back this classification applies:
* **Official API/Help:** The Search Analytics API documentation states branded data is available starting from **21 February 2026**. [^2]
* **Historical Availability:** GSC Help indicates the filter provides a 16-month history dating back to its introduction in March 2025. [^4]
* **Note on Retroactivity:** Some sources suggest the classification was applied retroactively to existing data, while others caution that for periods prior to early 2026, regex remains the only reliable method. [^5]

### **Independent Coverage & Caveats**
Industry experts (including Marie Haynes and Search Engine Roundtable) have confirmed the shift. 
* **Key Caveat:** A drop in "branded" clicks does not mean a drop in brand interest. It simply means those queries have moved into the "non-branded" bucket.
* **Validation:** To verify that data has not been lost, analysts should compare the **unfiltered total** clicks/impressions against the sum of the **branded** and **non-branded** totals. If the sum matches the unfiltered total, the change is purely a reclassification. [^6]

## **Practical Advice**
When comparing performance periods that straddle 5 December 2026, **always annotate the date** in your reports. To avoid misleading conclusions about brand demand, compare the "unfiltered" total for both periods rather than relying solely on the branded filter. For data prior to February 2026, continue using regex-based brand filters for consistency.

## **Uncertainty**
* The exact threshold or logic used by the "precision improvements" to reclassify queries is not disclosed by Google.

## **Counterevidence**
* None identified; the consensus across official and independent sources is consistent regarding the nature of the change.

## **Unresolved Gaps**
* The precise timeline for when all Looker Studio and third-party connector providers will natively support the `brandedClassification` API dimension.

## **Sources**
[^1]: [Google Search Status Dashboard: Data anomalies in Search Console](https://support.google.com/webmasters/answer/6211453?hl=en) (Read in full).
[^2]: [Google for Developers: Search Analytics API Reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) (Read in full).
[^3]: [The Search Post: The Search Console API Now Splits Branded Traffic...](https://thesearchpost.com/search-console-api-branded-queries) (Read in full).
[^4]: [Google Search Console Help: Performance report dimensions](https://support.google.com/webmasters/answer/17011259?hl=en) (Read in part).
[^5]: [Performance Marketing Hub: Branded vs Non-Branded Queries](https://performancemarketinghub.com/seo/search-console-branded-queries/) (Read in part).
[^6]: [Search Engine Roundtable: Google Search Console Precision Improvements...](https://www.seroundtable.com/google-search-console-improvements-in-branded-query-classification-42704.html) (Read in full).
