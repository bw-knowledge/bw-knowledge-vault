---
title: "The 10 Skill Rules - a RoboNuggets guide"
created: 2026-12-04
source: "PDF upload: The 10 SKILL Rules.pdf"
tags:
ContentType: "Report"
captured_via: "Telegram (PDF)"
captured_at: "2026-12-04T17:48:28.793Z"
---

In summary, effective Claude skills require thirteen specific structural and content rules derived from Anthropic's official guidance, covering everything from file organization and content depth to model-specific testing and feedback mechanisms, with an auditable prompt that checks all rules across a skill folder and suggests fixes before applying them.

## Suggested Topics

Prompt Engineering, Claude Skills, AI System Design

## Matched Topics

[[Prompt Engineering]], [[Large Language Models (LLMs)]]

## Headlines

- **Thirteen rules govern effective Claude skill design, from file structure to testing on specific models.** Progressive disclosure keeps main skill files under 500 lines with linked reference files one level deep; Anthropic's official guides define best practices for content lists, degrees of freedom, and model-specific optimization, with newer Claude models like Fable 5 requiring removal of overly prescriptive instructions.
- **Feedback loops and verification are critical for quality-dependent work.** Skills must implement check-fix-repeat cycles with specific error messages that name problems, particularly for client-facing content, documents, and data work where a single mistake carries high cost.
- **Build skills for shareability by explicitly naming all dependencies and using forward slashes in paths.** A skill must list every package with its installation command (e.g., `pip install pypdf`) and reference files within the skill folder rather than user-specific machine paths, ensuring teammates and users can run the same skill across different systems.
- **Test skills against the baseline model performance before writing extensive instructions.** Run three real tasks without the skill first, establish a baseline, then create the minimum skill content needed to close identified gaps, avoiding the trap of documenting imagined rather than actual problems.
- **Rules that must never be broken belong in hooks, not in prose instructions.** Claude Code hooks run at specified events (such as before each file edit) every single time, independent of whether Claude is following the skill, making them the right choice for high-stakes constraints like spending limits or security checks.

## Things

- **People:** None
- **Places:** claude.ai, GitHub (github.com/robonuggets/skill-creator-plus), RoboNuggets (skool.com/robonuggets)
- **Numbers:** 500 lines (SKILL.md body limit); 100 lines (threshold for contents lists); 10,000 dollars (example invoice threshold); 5,000 tokens (amount of skill retained after Claude Code chat compaction); 46 rules (checked by skill-creator-plus validator); 3 test prompts (minimum per skill); 3 October 2026 (date quotes checked from Anthropic pages); 5 October 2026 (date skill-creator last checked); March 2026 (last update to Anthropic's official skill-creator); 13 rules total (10 from video, 3 additional from Anthropic guides)
- **Things:** Claude (AI model); Claude Code (development environment); Claude Fable 5, Claude Opus 5.5, Claude Sonnet 5.5 (model versions); SKILL.md (primary skill file); hooks (Claude Code execution mechanism); skill-creator-plus (free audit and generation skill); validators and verification scripts; checklists; templates; conditional workflows; progressive disclosure patterns; retrieval-augmented generation through linked reference files
- **Concepts:** Progressive disclosure; Content lists; Degrees of freedom; Model-specific testing; Context window efficiency; Feedback loops; Verification and validation; Hooks for must-hold rules; Skill shareability; Conditional workflows; Template patterns; Third-person description writing; One-level-deep file linking; Error message specificity; Reasoning extraction refusal (on newer models)
