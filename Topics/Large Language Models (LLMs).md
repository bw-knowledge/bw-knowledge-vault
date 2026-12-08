---
aliases:
  - LLM
  - LLMs
  - Large Language Models
  - Large Language Model
wiki_status: draft
wiki_reviewed: false
wiki_updated: 2026-12-08
---

> **Wiki draft · Human review pending · Updated 8 December 2026**  
> This page synthesizes selected Fieldwork clippings. It is a business-facing overview, not a technical survey of model architectures.

## In brief

Large language models (LLMs) are [[Machine Learning]] models that process and generate language. They power many chat, writing, coding, and agent products, and are one important branch of [[Generative AI]]. An LLM can produce a plausible answer from learned patterns, but that alone does not establish that the answer is current, complete, or supported by evidence.

## What shapes their usefulness

### Context and retrieval

An LLM’s output depends on the instructions and information available for the task. [[Anthropic]]’s [[Effective context engineering for AI agents]] recommends providing focused, high-signal context and retrieving information as needed instead of filling the model’s context indiscriminately. For business knowledge that changes or must be traceable, [[Retrieval Augmented Generation (RAG)|RAG]] is one approach: retrieve relevant source material at answer time, then ask the model to use it.

### Workflow design

LLMs tend to be more useful when placed inside a clear workflow with the right data, constraints, and review steps. [[Can you automate an SEO agency with AI How to build Claude skills]] describes skills, connectors, and guardrails around agency tasks; [[Designing Complex UIs With AI (Without Making It Worse)]] similarly argues for guided systems that respect user context. These are practitioner examples, not proof that the same implementation will work for every team.

### Reliability and evidence

Fluency is not the same as correctness. [[The AI Slop Loop - Lily Ray]] describes false information being repeated by AI search systems, while [[Zombie Stats Where the Numbers AI Quotes Come From Trakkr Research]] traces the sources behind AI-provided statistics and reports gaps in that sample. Those clippings support a practical rule: verify important claims against the cited evidence, especially figures, current facts, and advice with business consequences. This connects to [[Grounding]], [[AI Citations]], and [[AI Hallucinations]].

## Business implications

Treat LLM adoption as a set of workflow decisions, not a single company-wide productivity claim. Define the task, source material, acceptable error rate, human review, and the time and cost of checking the output. [[AI Costs More Than The People It Replaced]] raises a cost challenge, while the agency automation case study reports efficiency opportunities; both are source perspectives that need validation against Fieldwork’s own work.

For internal use, protect client and company information, assign an owner to consequential output, and make source checking easy. The clippings do not provide a complete security or procurement framework, so this page should not be used as one.

LLMs also underpin many [[Generative Engine Optimisation (GEO)|AI Search]] experiences, but [[AI Visibility]] and [[AI Citations]] strategy belong on [[Generative Engine Optimisation (GEO)|GEO]]. The distinction helps separate how models generate language from how products find and choose source material.

## Limits and open questions

- This clipping set is weighted toward marketing and AI search, with little primary technical material about training, inference, or model evaluation.
- Product capabilities, model behaviour, and costs change quickly; source dates matter.
- Which Fieldwork tasks benefit after measuring review and rework, not just generation speed?
- What data can each tool access, and who approves outputs that affect clients?

## Resources

![[Articles.base#Large Language Models]]
