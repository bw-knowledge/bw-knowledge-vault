# Research Briefing: Businesses in ChatGPT

### **Research Question:**
What are the core capabilities, eligibility, and technical requirements for the "Businesses in ChatGPT" launch, and how does it differentiate between organic discovery and paid advertising?

## **Summary:**
OpenAI launched "Businesses in ChatGPT" in beta on **10 November 2026**. The ecosystem allows companies to claim their presence, manage information, and deploy "Business Agents" to interact with users. The system is built on the **Agentic Commerce Protocol (ACP)**, an open standard developed with Stripe to facilitate AI-native commerce. While "Business Hub" (for management and insights) is broadly available, full "Shopping" and "Business Agent" features are currently primarily focused on the U.S. and eligible ecommerce/online-service businesses, with expansion planned.

## **Findings:**

### **OpenAI States**

#### **Business Hub & Profile Management**
- **Function:** A central administrative interface where businesses can claim their profile, undergo verification, manage information, and view engagement insights (e.g., mentions, website clicks, and "discovery topics"). [^1]
- **Claiming:** Businesses must verify their identity/ownership. Once claimed, a **blue check** appears on the profile. [^1]
- **Insights:** Provides aggregate measures of how a business appears in ChatGPT, including conversation themes (topics) where the business was cited. [^1]

#### **Business Agents**
- **Capability:** Specialised, clearly labelled chat assistants that answer customer questions using business-provided context, product information, and specific guidelines controlled by the owner. [^1]
- **Sharing:** Owners can generate a direct, shareable link for their Business Agent via the Business Hub to use on their own websites or social channels. [^1]
- **Eligibility:** Initially available to eligible ecommerce and online service businesses in the U.S., with expansion to more types and regions ongoing. [^1]

#### **Product Discovery & Feeds**
- **Mechanism:** Built on the **Agentic Commerce Protocol (ACP)**, an open-source infrastructure designed to standardise programmatic commerce between agents and businesses. [^1, ^2]
- **Integration:** Supports common formats and integrations including **SFTP, APIs**, and direct connections with platforms like **Shopify and Etsy**. [^1]
- **Data Fields:** Requires detailed information such as product descriptions, imagery, pricing, availability, and reviews to improve accuracy. [^1]
- **Conversion Model:** Prioritises "discovery" over "instant checkout." Users typically complete purchases on **merchant-owned websites or apps**. [^1]
- **Fees:** There are no fees for purchases that originate in ChatGPT. [^1]

#### **Advertising vs. Organic Discovery**
- **Distinct Tracks:** OpenAI explicitly states that **product results in search/discovery are not ads**. [^3]

### **Independent Observations**
- **Google Parallel:** TechCrunch notes that the Business Hub functionality closely resembles Google's business profiles and local search listings. [^2]
- **Verification:** Verification methods for Business Hub are not publicly detailed by OpenAI as they vary by business type. [^2]
- **Paid Placement:** Connecting a product feed does *not* guarantee sponsored or higher placement; paid advertising is a separate, distinct mechanism. [^4]

### **Not Found**
- **Specific Feed Schema:** While "common formats" (SFTP/API) are mentioned, a specific file schema (e.g., JSON/XML) was not explicitly detailed in the primary documentation.
- **Explicit UK Availability for Shopping:** While the Business Hub is available in ChatGPT-supported countries, the specific "Shopping/Product Discovery" feature is currently noted as live in the U.S.

## **Uncertainty:**
- **Verification Specifics:** The exact criteria and process for business verification remain opaque.
- **Pricing/Subscription:** It is unclear if access to the Business Hub or advanced Agent features will require a paid OpenAI subscription for businesses.

## **Counterevidence:**
- While the "Business Agent" is the main interaction point, OpenAI notes that ChatGPT may still surface business information through independent organic recommendations even if a business has not yet deployed an agent.

## **Unresolved Gaps:**
- **Fee Structure for Advanced Features:** Potential future costs for high-volume API/ACP integrations.
- **Ad Integration:** How "ChatGPT Ads" will eventually interleave with organic "Agentic Commerce" results.
- **Technical Documentation:** Detailed developer documentation for the ACP implementation.

## **Sources:**
[^1]: [OpenAI: Introducing Businesses in ChatGPT](https://openai.com/index/introducing-businesses-chatgpt/) (Read in full)
[^2]: [TechCrunch: OpenAI rolls out new business profiles, making ChatGPT just a little bit more like Google](https://techcrunch.com/2026/11/10/openai-rolls-out-new-business-profiles-making-chatgpt-just-a-little-bit-more-like-google/) (Read in full)
[^3]: [OpenAI Help Center: Shopping with ChatGPT Search](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search) (Read in full)
[^4]: [Kopa.ai: ChatGPT shopping product feeds vs. ChatGPT ads: November 2026 guide](https://kopa.ai/blog/chatgpt-shopping-product-feeds-vs-chatgpt-ads-ecommerce-guide) (Read in full)
[^5]: [Agentic Commerce Protocol (ACP) Official Site](https://www.agenticcommerce.dev/) (Read in full)
