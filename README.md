# Skills vs. Agents — Context Matters

A 1-hour internal talk for engineers already using Claude Code who have not yet authored their own skills or agents.

**Thesis:** skill or agent — pick by what the task actually needs.

> **Skill** = knowledge Claude pulls into *your* conversation.
> **Agent** = a *different* Claude you hand the work to.

## Repo layout

```
presentation/
├── README.md              # this file
├── SCRIPTS.md             # how to build the PDFs, record the MP4s
├── context-matters.md              # Marp source for the main deck
├── context-matters.pdf             # (generated) the exported deck
├── decision-tree.md       # Marp source for the one-page quick-reference
├── decision-tree.pdf      # (generated) printable pocket reference
├── assets/
│   ├── demo-backup.mp4    # (you record) fallback for the live demo
│   └── hook-clips.mp4     # (you record) three-answers opener
├── templates/
│   ├── SKILL.md.template  # annotated starter skill
│   └── agent.md.template  # annotated starter agent
├── examples/
│   ├── tf-helper/         # the demo skill (working reference)
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── govcloud-gotchas.md
│   ├── tf-reviewer.md     # conversational agent (persona, read-only)
│   └── tf-plan-reviewer.md # task agent (automation, scoped tools)
└── references/
    └── links.md           # skill-creator, agent-creator, Anthropic docs
```

## How to use this repo

**Presenter:** see `SCRIPTS.md` for build commands. Start with `context-matters.md`.

**Audience:** see `templates/` to scaffold your first skill or agent. The `examples/` show working, non-toy versions from the demo. The `decision-tree.pdf` is a pocket reference.

## Where to start

If this talk sparked something, the resources are here:

- **Templates** — `templates/SKILL.md.template`, `templates/agent.md.template`
- **Working examples** — `examples/tf-helper/`, `examples/tf-reviewer.md`, `examples/tf-plan-reviewer.md`
- **Decision tree** — `decision-tree.pdf` (printable pocket reference)
- **Links** — `references/links.md`

Take what's useful.

## Plan of record

**Time allocation (60 min):**

| Min | Block |
|---|---|
| 0:00–0:03 | Hook — same question, three answers (pre-recorded clips) |
| 0:03–0:05 | Thesis + framework slide |
| 0:05–0:15 | Using gaps — auto-triggering, subagents, memory, CLAUDE.md disambiguation |
| 0:15–0:30 | Making skills — anatomy, pushy descriptions, progressive disclosure, eval loop, locations |
| 0:30–0:42 | **Live demo** — build `tf-helper`, end on the seam |
| 0:42–0:55 | Making agents — anatomy delta, archetypes, tool restriction, `tf-reviewer`, testing |
| 0:55–0:58 | Decision-tree redux — four examples mapped to leaves |
| 0:58–1:00 | 3-beat close → freeze-frame |

**Demo sub-arc with fallbacks:** see `SCRIPTS.md` for the three-stage demo plan and independent degrade paths.

**Prep:** one demo dry-run at T–1 day, stopwatch skim of slides, T–2 hour equipment checklist.
