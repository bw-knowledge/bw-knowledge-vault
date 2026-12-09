---
aliases:
  - Agentic AI
  - AI agents
wiki_status: draft
wiki_reviewed: false
wiki_updated: 2026-12-09
---

> [!INFO] Wiki draft · Human review pending · Updated 2026-12-09

# AI Agents

## In brief
An AI agent is a system given an objective that can use tools, inspect the results and decide what to do next; the term covers a spectrum of delegated behaviours rather than one fixed capability, often sitting within the broader context of [[Generative AI]], as argued in ([[Effective context engineering for AI agents]]).

## A useful mental model
Think of an agent as a junior operator working inside a constrained playbook: it receives an assignment, uses approved tools and information, checks what happened, then continues, stops or escalates. The playbook matters because an agent's behaviour depends on its context and the actions its interface permits, as argued in ([[Effective context engineering for AI agents]]) and ([[Designing Complex UIs With AI (Without Making It Worse)]]).

## What makes AI Agents Reliable?
- **Technical:** Give the agent a clear task, relevant context and a small set of well-defined, non-overlapping tools. Reliability often depends on effective [[Context Engineering]], retrieving or compacting information as work progresses rather than assuming that a larger context window alone will make the system reliable, as argued in ([[Effective context engineering for AI agents]]).
- **Trust and authority:** Match autonomy to the consequences of the task. Set permissions and consent boundaries, make important actions reviewable or reversible, and provide a route to human oversight, often supported by strong [[Grounding]]. Regulated firms retain responsibility for compliance when using third-party agents, as argued in ([[Designing Complex UIs With AI (Without Making It Worse)]]) and ([[Our approach to Agentic AI FCA]]).
- **Content quality:** Supply accurate, structured business information and domain constraints, then check outputs against explicit acceptance criteria. An SEO-agency case study treats human expertise, quality control and guardrails as part of automation rather than optional additions, as argued in ([[Can you automate an SEO agency with AI How to build Claude skills]]).

## Business implications
Agents can shift repeatable work from people to software, but the useful unit of adoption is a bounded workflow with a measurable outcome, not an agent for its own sake. Brainlabs' customer story describes rapid adoption and proposes looking for frequently repeated tasks; because it is a vendor case study, it is an example to test rather than independent proof of productivity or return on investment, as argued in ([[Customer story Brainlabs Claude]]).

For organisations, this means redesigning processes around where the agent may act, what data it can access and where a person must approve or correct its work. This is particularly relevant as agents increasingly interface with consumers via protocols like [[Agentic Commerce Protocol (ACP)]]. The FCA's guidance makes clear that delegating activity to an AI provider does not delegate away a firm's compliance responsibility, as argued in ([[Our approach to Agentic AI FCA]]).

## Limits and open questions
An agent can act incorrectly across several steps, and weak context, tool design or oversight can make errors harder to detect. The clippings offer practical design and governance guidance, but do not establish one autonomy level or evaluation method that is reliable for every task, as argued in ([[Effective context engineering for AI agents]]) and ([[Our approach to Agentic AI FCA]]).

Reported adoption and time-saving examples are not enough to establish net business value: the SEO-agency and Brainlabs accounts are case studies, while the available clippings do not provide a controlled comparison across organisations. The business case therefore remains dependent on workflow-specific quality, operating cost, risk and human review, as argued in ([[Can you automate an SEO agency with AI How to build Claude skills]]) and ([[Customer story Brainlabs Claude]]).

## Sources
- [[Effective context engineering for AI agents]]
- [[Designing Complex UIs With AI (Without Making It Worse)]]
- [[Our approach to Agentic AI FCA]]
- [[Can you automate an SEO agency with AI How to build Claude skills]]
- [[Customer story Brainlabs Claude]]

## Resources
![[Articles.base#AI Agent]]
