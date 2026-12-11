# Hermes Researcher

Draft setup for the Researcher agent. Files:
- `SOUL.md`: the agent's identity and rules. Copy to the agent's `$HERMES_HOME/SOUL.md`.
- `skills/fieldwork-vault/SKILL.md`: shared vault conventions. Copy to the agent's skills folder.
- `config.example.yaml`: model, Docker mounts, skill loading and memory approval (Windows paths from the live setup).

After changing `docker_volumes`, delete the Hermes container (`container_persistent: true` keeps the old one) so it is recreated with the new mounts.
- Output goes to `AI Summaries/Research/` using `findings_template.md`.

After editing SOUL.md on a running agent, run `hermes sessions refresh-prompts -p <profile>` or start a new session, because continuing sessions keep an old prompt snapshot.

The agent can write to `AI Summaries/Research/` only, enforced by the Docker mounts (the rest of the vault is read-only, including `.git`). It never runs git: Obsidian Git on the host commits and pushes its files. `AI Summaries/` is not copied to the team site by `site/prepare.mjs`.
