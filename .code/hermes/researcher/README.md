# Hermes Researcher

Draft setup for the Researcher agent. Files:
- `SOUL.md`: the agent's identity and rules. Copy to the agent's `$HERMES_HOME/SOUL.md`.
- `skills/fieldwork-vault/SKILL.md`: shared vault conventions. Copy to the agent's skills folder.
- `config.example.yaml`: model, Docker mounts and skill loading.
- Output goes to `AI Summaries/Research/` using `findings_template.md`.

After editing SOUL.md on a running agent, run `hermes sessions refresh-prompts -p <profile>` or start a new session, because continuing sessions keep an old prompt snapshot.

The agent has write access to `AI Summaries/Research/` only and opens PRs instead of pushing to `main`. `AI Summaries/` is not copied to the team site by `site/prepare.mjs`.
