# Hermes Brief Writer

Draft setup for the Brief Writer agent. It turns a request into a handoff brief for the Researcher. It does no research and writes nothing to the vault.

Files:
- `SOUL.md`: the agent's identity and rules. Copy to the agent's `$HERMES_HOME/SOUL.md`. After editing on a running agent, run `hermes sessions refresh-prompts -p <profile>` or start a new session.

Setup notes:
- Tools: none by default. Optional read-only vault access, only to confirm clipping paths exist.
- No git write, web search or Monday.com write in v1. A person pastes the brief onto the task card.
- Model: try a local Gemma 4 first, because the job is a fixed template. Move up to a stronger OpenRouter model if it drops the OUTPUT spec or claims a source was read when it was not.
- Output shape follows the research-subagent section of the `handoff` skill.

Test plan:
1. Give it the raw sources behind the six 11 Dec 2026 SEO Automations briefs (ChatGPT businesses, Search Console bots, Fact Hygiene, December Google updates, branded filter, Quality Rater Guidelines).
2. Compare with the human-written briefs: all blocks present, word cap kept, "read in full / not opened" honest, no client names.

Not yet installed or run in Hermes. Check the Hermes skill format before porting more of the handoff skill.
