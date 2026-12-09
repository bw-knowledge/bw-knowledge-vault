---
created: 2026-12-09
---
# Research Briefing: Hermes SOUL.md and Bot Instruction Loading

### **Research Question:**
Why did the Researcher bot ignore its research-output instructions, and does that indicate the Hermes bot/profile is set up incorrectly?

## **Summary:**
Hermes documentation says each named agent has its own home and can have its own `SOUL.md`; the file is loaded as the agent's identity at session start. However, continuing sessions retain a stored system-prompt snapshot, so edits to `SOUL.md` do not reach an existing session unless its prompts are refreshed or a new session is started. Those mechanics are worth checking, but they do not establish that this bot is misconfigured. In this conversation, the Researcher role instructions were present in the active context and the assistant still failed to follow them. That is a compliance failure, not evidence by itself of a setup fault. The tool sandbox could not see the remembered host-side SOUL path, so its failed file lookup cannot establish whether Hermes loaded that file.

## **Findings:**
- **SOUL.md is intended to affect agent behavior:** Hermes describes it as the agent's primary identity, covering personality, tone and communication style, and injects it into the system prompt at session start. It is read from the active Hermes home (`$HERMES_HOME/SOUL.md`), not from the working directory. An absent, empty or unreadable file causes Hermes to use its built-in default identity [^1, ^2].
- **Named agents have separate homes:** The Agents/Bot feature is a UI over isolated Hermes homes. Each agent has its own configuration, memory, skills, chat history and `SOUL.md`. The agent creation/edit flow supports a custom SOUL file, described as its persona and standing instructions [^3, ^4].
- **A continuing Bot Chat may have stale instructions:** Hermes stores a system-prompt snapshot with a session and reuses it on subsequent turns. Changes to `SOUL.md`, skills, or project context files do not automatically update a session already in progress; restarting the gateway alone does not refresh that snapshot. The documented command is `hermes sessions refresh-prompts` (add `-p <profile>` to target a named profile), or start a new session. Refresh preserves history and session ID, with one prompt-cache miss [^5].
- **The observed failure is not proof of bad configuration:** In this exchange, the higher-priority Researcher instructions explicitly required a cited briefing saved to the Research folder. The assistant answered conversationally instead, then initially misdiagnosed the issue as an emoji/style problem. The requirement was present in the active context, so failure to act on it is consistent with model non-compliance. It does not show that SOUL.md failed to load.
- **The earlier SOUL lookup was inconclusive:** The session's tools operate inside a Docker workspace rooted at `/workspace`; the remembered `./profiles/researcher/SOUL.md` was not found there. This sandbox lookup is not a view of the Windows Hermes profile home. The prior claim that the entire filesystem had been searched, and the inference that the file was absent, were not justified by the tools used [^6].
- **Practical check:** Confirm which agent/profile the Bot Chat is connected to, then inspect that agent's own SOUL in its Hermes home (the exact location depends on that agent's configured `HERMES_HOME`). If the file was recently changed, refresh that profile's continuing sessions or test in a fresh session. This checks that the session can adopt the current prompt sources; it cannot guarantee perfect adherence on every turn [^2][^3][^5].

## **Uncertainty:**
- The active profile's actual `HERMES_HOME`, the contents of its `SOUL.md`, and whether its Bot Chat session held an old system-prompt snapshot could not be inspected from this Docker-backed tool environment.
- The prior response's release claims and omissions are visible in the conversation, but the exact runtime prompt assembled for that turn is not exposed in the available evidence.

## **Counterevidence:**
- Hermes docs explicitly state that `SOUL.md` is injected as the primary identity at session start and that agent creation supports a custom SOUL with standing instructions. Therefore, if the correct file was present in the active agent home and the session had loaded it, setup could have been correct even though the model failed to comply [^1, ^3].
- Conversely, stale session prompt snapshots or a SOUL file placed in the working directory instead of the agent's Hermes home could explain why edits were not reflected, but neither condition has been confirmed here [^2], [^5].

## **Unresolved Gaps:**
- What is the resolved `HERMES_HOME` for the agent selected in the Desktop/Webapp, and does that directory contain the expected `SOUL.md`?
- Was the failing chat the named agent's canonical persistent Bot Chat, and had it been running since before any SOUL or skill update?
- What prompt-refresh state or system-prompt snapshot was recorded for that session at the time of the miss?

## **Sources:**
[^1]: @url:https://hermesagent.com/docs/user-guide/features/personality
[^2]: @url:https://hermesagent.com/docs/user-guide/features/context-files
[^3]: @url:https://hermesagent.com/docs/user-guide/bot-mode
[^4]: @url:https://hermesagent.com/docs/user-guide/profiles
[^5]: @url:https://hermesagent.com/docs/user-guide/sessions#refresh-prompts-after-a-profile-update
[^6]: @url:https://hermesagent.com/docs/user-guide/which-file-does-what

## Technical Decisions

| Decision | Rationale |
|---|---|
| Treat the incident as a confirmed assistant compliance failure, not a confirmed configuration error | The Researcher task requirement was present in the active context; host profile state was not inspectable here. |
| Recommend inspecting the active agent home and refreshing only if prompt sources changed | Hermes stores per-session prompt snapshots and documents a targeted refresh command. |

## Issues Encountered

| Issue | Resolution |
|---|---|
| Profile SOUL file was not visible from `/workspace` | Treated the tool-sandbox lookup as inconclusive rather than proof the host profile file was missing. |

## Visual/Browser Findings
- Not applicable. Official Hermes documentation pages were extracted as text.

---

*Update this file after every 2 view/browser/search operations*