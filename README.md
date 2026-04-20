# Skills vs. Agents — Context matters

A 60-minute internal tech talk for engineers already using Claude Code
who have not yet authored their own skills or agents.

> **Skill** = knowledge Claude pulls into *your* conversation.
> **Agent** = a *different* Claude you hand the work to.

The repo ships the full deck, working examples for both primitives,
starter templates, and a pocket-reference decision tree.

## Repo layout

```
.
├── README.md                  # this file
├── LICENSE                    # MIT
├── SCRIPTS.md                 # build + recording + prep scripts for presenters
│
├── context-matters.md         # Marp source for the main deck
├── context-matters.pdf        # exported PDF
├── context-matters.pptx       # PowerPoint export with presenter notes
├── context-matters.key        # Keynote export (no presenter notes on import)
│
├── decision-tree.md           # Marp source for the one-page quick reference
├── decision-tree.pdf          # printable pocket reference
│
├── templates/
│   ├── SKILL.md.template      # annotated starter skill
│   └── agent.md.template      # annotated starter agent
│
├── examples/                  # working, non-toy references
│   ├── tf-helper/             # skill — team conventions, GovCloud gotchas
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── govcloud-gotchas.md
│   ├── tf-reviewer.md         # conversational agent (persona, read-only)
│   └── tf-plan-reviewer.md    # task agent (automation, scoped tools)
│
├── assets/                    # slide-background art referenced by the deck
├── pictures/                  # rendered previews of key slides
├── scripts/
│   └── add_notes.py           # regenerate presenter notes in the pptx
└── references/
    └── links.md               # skill-creator, agent-creator, docs, standard
```

## If you attended the talk

Start here:

- **Templates** — `templates/SKILL.md.template`, `templates/agent.md.template`
- **Working examples** — `examples/tf-helper/`, `examples/tf-reviewer.md`, `examples/tf-plan-reviewer.md`
- **Decision tree** — `decision-tree.pdf`
- **Links** — `references/links.md`

Copy a template, swap the domain for yours, iterate. The examples show
what "finished enough to actually use" looks like.

## If you're giving the talk

`SCRIPTS.md` has the build commands, the recording checklist, and the
demo-fallback ladder. Start there.

## Deck structure (60 min)

| Minute | Block |
|---|---|
| 0:00–0:03 | Hook — same question, three answers |
| 0:03–0:05 | Thesis + four-question decision framework |
| 0:05–0:15 | Part 1 — gaps: auto-triggering, subagents, memory, CLAUDE.md |
| 0:15–0:30 | Part 2 — making skills: anatomy, descriptions, disclosure, eval, locations |
| 0:30–0:42 | Part 3 — live demo: build `tf-helper`, end on the seam |
| 0:42–0:55 | Part 4 — making agents: archetypes, tool restriction, `tf-reviewer`, testing |
| 0:55–0:58 | Part 5 — decision-tree redux: four examples mapped to leaves |
| 0:58–1:00 | Close |

Presenter notes are embedded in `context-matters.pptx` (PowerPoint /
Keynote presenter view). Keynote does not import pptx notes on open —
import via File → Import if you present from `.key`.

## Rendering the deck

The deck is Marp markdown. To rebuild the PDF from source:

```bash
npm install -g @marp-team/marp-cli
marp context-matters.md -o context-matters.pdf
```

Full build recipes, including the one-page decision-tree handout, live
in `SCRIPTS.md`.

## License

MIT. See `LICENSE`. Take what's useful.
