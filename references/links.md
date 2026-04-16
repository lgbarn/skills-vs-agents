# Links

Canonical resources referenced in the talk, plus follow-ups for the
audience.

## The two tools the talk is built on

- **[skill-creator](https://github.com/anthropics/skills)** — Anthropic's
  skill for creating skills. Test → review → iterate loop, description
  optimization, eval viewer. The workflow used during the live demo.
- **[agent-creator](https://github.com/lgbarn/agent-creator)** — Plugin
  for building, testing, and iterating on custom agents. Trigger eval,
  behavior grading, automated improvement loop.

## Claude Code docs

- [Claude Code documentation](https://docs.claude.com/en/docs/claude-code)
- [Skills overview](https://docs.claude.com/en/docs/agents-and-tools/agent-skills)
- [Subagents / Task tool](https://docs.claude.com/en/docs/claude-code/sub-agents)
- [Slash commands](https://docs.claude.com/en/docs/claude-code/slash-commands)
- [Hooks](https://docs.claude.com/en/docs/claude-code/hooks)
- [MCP servers](https://docs.claude.com/en/docs/claude-code/mcp)

## Skill and agent ecosystems

- [awesome-claude-skills](https://github.com/lgbarn/awesome-claude-skills) —
  curated marketplace of skills and plugins.
- [Anthropic's skills repo](https://github.com/anthropics/skills) —
  official skills, including skill-creator itself.

## Deeper reading

- *Progressive disclosure* — the three-level context loading model for
  skills. See `skill-creator/references/schemas.md` in your local copy,
  or the "Anatomy of a Skill" section of its SKILL.md.
- *System prompt patterns* — how to structure `<role>/<knowledge>/
  <style>/<rules>` for conversational agents. See
  `agent-creator/references/system-prompt-patterns.md`.
- *Behavioral assertions* — how to test that an agent stays in scope.
  See `agent-creator/references/schemas.md`.

## Tooling used for this talk

- [Marp](https://marp.app) — markdown slide authoring.
- [Marp CLI](https://github.com/marp-team/marp-cli) — export slides to
  PDF: `marp context-matters.md -o context-matters.pdf`.
- [OBS](https://obsproject.com) — recommended for recording the backup
  MP4 and the final talk.

## This repo

- `templates/SKILL.md.template` — start here for your first skill.
- `templates/agent.md.template` — start here for your first agent.
- `examples/tf-helper/` — working skill from the demo.
- `examples/tf-reviewer.md` — conversational agent from the seam.
- `examples/tf-plan-reviewer.md` — task agent from the redux.

## If you want to start one

Template: `templates/SKILL.md.template` (skill) or
`templates/agent.md.template` (agent). Working examples in
`examples/`. The decision tree at `decision-tree.pdf` covers which
to reach for.
