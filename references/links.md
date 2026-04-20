# Links

Canonical resources referenced in the talk, plus follow-ups for the
audience.

## The two tools the talk is built on

- **[skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)** —
  Anthropic's skill for creating skills. Test → review → iterate loop,
  description optimization, eval viewer. The workflow used during the
  live demo. Lives inside the [`anthropics/skills`](https://github.com/anthropics/skills)
  repo. *Claude Code / Claude.ai feature — not shipped by other vendors
  out of the box.*
- **[agent-creator](https://github.com/lgbarn/agent-creator)** — Claude
  Code plugin for building, testing, and iterating on custom agents.
  Covers the design → test → iterate loop, trigger evals, behavioral
  assertions graded by an LLM judge, and an automated prompt-rewrite
  loop with extended thinking.

  Install: `claude plugin marketplace add lgbarn/agent-creator` then
  `claude plugin install agent-creator@agent-creator`.

## Anthropic documentation & writing

- [Claude Code documentation](https://docs.claude.com/en/docs/claude-code)
- [Skills overview](https://docs.claude.com/en/docs/agents-and-tools/agent-skills)
- [Subagents / Task tool](https://docs.claude.com/en/docs/claude-code/sub-agents)
- [Slash commands](https://docs.claude.com/en/docs/claude-code/slash-commands)
- [Hooks](https://docs.claude.com/en/docs/claude-code/hooks)
- [MCP servers](https://docs.claude.com/en/docs/claude-code/mcp)
- [Skills API Quickstart](https://docs.claude.com/en/api/skills-guide#creating-a-skill)
- Engineering blog — [*Equipping agents for the real world with Agent Skills*](https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- Support — [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills) ·
  [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) ·
  [Creating custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)

## The standard (vendor-neutral)

- **[agentskills.io](https://agentskills.io)** — the Agent Skills
  standard. Skills originated at Anthropic; the spec is now adopted
  by other GAI vendors. Start here if you're curious how portable
  the patterns in this talk are.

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
- [OBS](https://obsproject.com) — recommended if you need to record the
  talk itself for later distribution.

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
