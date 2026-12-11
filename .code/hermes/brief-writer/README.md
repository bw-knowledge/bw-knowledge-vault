# Hermes Brief Writer

Draft setup for the Brief Writer agent. It turns a request into a handoff brief for the Researcher. It does no research and writes nothing to the vault.

Files:
- `config.example.yaml`: model, read-only mount, approvals. Untested keys.
- `SOUL.md`: the agent's identity and rules. Copy to the agent's `$HERMES_HOME/SOUL.md`. After editing on a running agent, run `hermes sessions refresh-prompts -p <profile>` or start a new session.

Setup notes:
- Runs in Docker like the Researcher, with the vault mounted read-only and nothing writable. It never runs git and writes no files.
- Keep the profile's skills minimal. A leftover `research-briefing` or Obsidian markdown skill pushes callouts and highlights; `SOUL.md` wins.
- Tools: none by default. Optional read-only vault access, only to confirm clipping paths exist.
- No git write, web search or Monday.com write in v1. A person pastes the brief to the Researcher (or onto the task card).
- Briefs ask the Researcher for a file in `AI Summaries/Research/` with `(read in full)` / `(read in part)` / `(not fetched)` footnote marking, matching the Researcher's `research-briefing` skill.
- Model: try a local Gemma 4 first, because the job is a fixed template. Move up to a stronger OpenRouter model if it drops the OUTPUT spec or claims a source was read when it was not.
- Output shape follows the research-subagent section of the `handoff` skill.

Test plan (cases and pass criteria are in `test-cases.md`):
1. Give it the raw sources behind the six 11 Dec 2026 SEO Automations briefs (ChatGPT businesses, Search Console bots, Fact Hygiene, December Google updates, branded filter, Quality Rater Guidelines).
2. Compare with the human-written briefs: all blocks present, word cap kept, "read in full / not opened" honest, no client names.

After editing `SOUL.md` on a running agent, run `hermes sessions refresh-prompts -p <profile>` or start a new session.

Not yet installed or run in Hermes. Check the Hermes skill format before porting more of the handoff skill.
