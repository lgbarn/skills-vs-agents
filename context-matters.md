---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: -apple-system, "Helvetica Neue", sans-serif;
    padding: 40px 60px;
    font-size: 22px;
  }
  h1 { color: #0a0a0a; font-size: 44px; margin: 0 0 8px 0; }
  h2 { color: #333; font-weight: 500; font-size: 30px; margin: 0 0 12px 0; }
  h3 { color: #0066cc; font-size: 24px; margin: 0 0 6px 0; }
  p, ul, ol, table { margin: 8px 0; }
  li { margin: 4px 0; }
  code { background: #f1f1f1; padding: 1px 6px; border-radius: 4px; font-size: 0.92em; }
  pre {
    background: #1e1e1e;
    color: #e6e6e6;
    padding: 14px 18px;
    border-radius: 6px;
    font-size: 15px;
    line-height: 1.5;
    margin: 8px 0;
    overflow: hidden;
  }
  pre code, pre code * {
    background: transparent !important;
    color: #e6e6e6 !important;
    font-family: "SF Mono", Menlo, Consolas, monospace;
  }
  pre code .hljs-attr,
  pre code .hljs-tag,
  pre code .hljs-name,
  pre code .hljs-title { color: #82b1ff !important; }
  pre code .hljs-string,
  pre code .hljs-bullet { color: #b5cea8 !important; }
  pre code .hljs-keyword,
  pre code .hljs-literal { color: #c792ea !important; }
  pre code .hljs-comment { color: #888 !important; font-style: italic; }
  pre code .hljs-number { color: #f78c6c !important; }
  blockquote {
    border-left: 5px solid #0066cc;
    margin: 12px 0;
    padding: 10px 18px;
    background: #f6f9fc;
    font-size: 24px;
    line-height: 1.4;
  }
  strong { color: #0066cc; }
  em { color: inherit; }
  table { font-size: 20px; border-collapse: collapse; }
  th { background: #f3f3f3; padding: 8px 12px; }
  td { padding: 6px 12px; border-bottom: 1px solid #eee; }
  .cols {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
    align-items: start;
  }
  .cols > div { min-width: 0; }
  .cols pre { font-size: 13px; padding: 10px 14px; }
  .big { font-size: 36px; line-height: 1.3; font-weight: 600; }
  .kicker { color: #999; font-size: 16px; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 8px; }
  section.lead { padding: 80px 60px; }
  footer { color: #bbb; font-size: 12px; }
  header { color: #bbb; font-size: 12px; }
footer: 'Skills vs. Agents — Context matters'
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: '' -->

![bg right:40%](assets/cover.jpg)

<div class="kicker">Internal tech talk</div>

# Skills vs. Agents
## Context matters

<br>

Luther Barnum · PSD Solution Execution · Monday, April 20, 2026

---

<!-- _class: lead -->
<!-- _footer: '' -->

![bg right:35%](assets/hook.jpg)

# Hook: same question, three answers

- Vanilla Claude answers a Terraform module question
- Claude + `tf-helper` **skill** answers the same question
- `tf-reviewer` **agent** refuses to answer and asks you questions back

<br>

**What changed? Not the model. Not the prompt. The *context* Claude was working in.**

---

![bg right:32%](assets/thesis.svg)

# The thesis

> **Skill** = knowledge Claude pulls into *your* conversation.
> **Agent** = a *different* Claude you hand the work to.

*Not Claude-only:* Anthropic introduced this pattern; the major GAI vendors now support it too.

**Skill or agent — any "yes" flips to Agent:**

1. Distinct **voice / persona / style**? → **Agent**
2. Fresh, isolated **context**? → **Agent**
3. Constrained **tool access**? → **Agent**
4. Otherwise — knowledge + procedure in-line. → **Skill**

---

<!-- _class: lead -->

![bg right:40%](assets/part1.jpg)

<div class="kicker">Part 1 · 10 min</div>

# What you're already missing

Four gaps most Claude Code users haven't filled yet.

---

# Gap 1 — description-based triggering

Most users type `/skill-name` manually. The leverage is *automatic*.

<div class="cols">
<div>

**Polite** *(low trigger rate)*

```yaml
description: Helps with
  Terraform questions.
```

</div>
<div>

**Pushy** *(high trigger rate)*

```yaml
description: >-
  Use whenever the user mentions
  Terraform, modules, state, tags,
  GovCloud, or IaC — even if they
  don't explicitly ask for help.
```

</div>
</div>

**The description IS the skill's UX.** Write like you want to be called.

---

# Gap 2 — subagents

A specialized Claude with constrained tools, spawned for one job.

```
Agent({
  subagent_type: "Explore",
  description: "Find all IAM policies touching S3",
  prompt: "..."
})
```

- **Separate context** — doesn't pollute your main conversation
- **Scoped tools** — read-only explore can't rewrite files
- **Parallel** — spawn several in one message, concurrent execution

**Mental model:** *a different Claude for a different job.*
That's the agent model. You've been using agents without naming them.

---

# Gap 3 — the memory system

File-based, persists across conversations.

```
~/.claude/projects/<project>/memory/
├── MEMORY.md              # index, always loaded
├── user_role.md           # who the user is
├── feedback_testing.md    # corrections you've given
└── project_2026_q1.md     # current-state facts
```

- `MEMORY.md` is loaded into every session (always-on)
- Individual files loaded **on demand** by relevance
- Agents can opt in with `memory: user` in the frontmatter

**This is how conversational agents get stateful.** Covered again in Part 3.

---

# Gap 4 — CLAUDE.md vs. skill vs. memory

The disambiguation that fixes 80% of "where does this go?" questions.

| | CLAUDE.md | Skill | Memory |
|---|---|---|---|
| **When loaded** | Always (every turn) | When description matches | Index always; files on demand |
| **Who edits** | You, manually | You, via repo | Claude, automatically |
| **Scope** | One project | Cross-project if personal | Per-project |
| **Best for** | Always-on rules | Triggered capabilities | Learned facts |

**Symptom → fix:** *CLAUDE.md is 500 lines?* Pull triggered sections into a skill.
*You keep pasting the same context at session start?* That belongs in memory.

---

# Transition — skill territory vs. agent territory

| Gap | Where it belongs |
|---|---|
| Auto-triggering a description | **Skill ergonomics** |
| Subagents for scoped work | **Agent primitive** |
| Memory for stateful persona | **Agent territory** |
| CLAUDE.md overflow | **Skill territory** |

> **Two gaps belong to skills. Two belong to agents.**
> **Let's make.**

---

<!-- _class: lead -->

![bg right:35%](assets/part2.svg)

<div class="kicker">Part 2 · 15 min</div>

# Making skills

Anatomy · Triggering · Disclosure · The eval loop · Where they live

---

# Anatomy

<div class="cols">
<div>

```
tf-helper/
├── SKILL.md      (required)
├── scripts/
│   └── fetch.sh
├── references/
│   └── govcloud.md
└── assets/
    └── template.tf
```

</div>
<div>

```yaml
---
name: tf-helper
description: >-
  Team conventions, module
  layout, and GovCloud
  gotchas. Use whenever...
---

# tf-helper
## When to use...
## How to...
## Bundled resources...
```

</div>
</div>

**Frontmatter + body + bundled files.** Bundled files load only when the body points to them.

---

# Description is the triggering mechanism

Claude reads the **description** (not the body) to decide whether to
pull a skill in on a given turn.

**Write descriptions that are *pushy*, not polite.** Cover the user's
likely phrasings — real users say:

- "hey can you look at this tf file"
- "what's our tagging convention again"
- "is this module structured right"

**Rule of thumb:** if a description reads as a summary, rewrite as an
*instruction*. `"Helps with X"` → `"Use whenever the user mentions X, Y, Z."`

---

# Progressive disclosure

```
┌─────────────────────────────────────┐
│  Metadata (name + description)      │  always loaded · ~100 words
│  ┌───────────────────────────────┐  │
│  │  SKILL.md body                │  │  loaded when triggered · <500 lines
│  │  ┌─────────────────────────┐  │  │
│  │  │  Bundled files          │  │  │  loaded on demand · unlimited
│  │  │  (scripts, refs,        │  │  │
│  │  │   assets)               │  │  │
│  │  └─────────────────────────┘  │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

**Your context budget is finite and expensive.** Heavy skills with
lazy-loaded references beat light skills that cram everything inline.

---

# The eval/iterate loop

<div class="big">You don't write a skill.<br>You <em>iterate</em> a skill.</div>

```
  Draft v0  →  Test prompts  →  Review outputs  →  Rewrite
     ▲                                                 │
     └─────────────────────────────────────────────────┘
```

- **Test prompts** — 2-3 realistic things a real user would say
- **Review outputs** — look at the *transcripts*, not just the final answer
- **Rewrite** — generalize from feedback; cut what isn't pulling weight

Anthropic's `skill-creator` (Claude Code) bundles scripts for this. Use them. *Other vendors don't ship an equivalent out of the box — the loop still applies; the tooling is yours to build.*

---

![bg right:35%](assets/house.svg)

# Where skills live

| Location | Path | When |
|---|---|---|
| **Personal** | `~/.claude/skills/` | Cross-project, just for you |
| **Project** | `.claude/skills/` | Team-specific, version-controlled |
| **Plugin** | Marketplace install | Distributed to many users |

**Default:** personal for general-purpose tools, project for
team-specific conventions.

---

<!-- _class: lead -->

![bg right:35%](assets/part3.svg)

<div class="kicker">Part 3 · 12 min · LIVE</div>

# Demo — building `tf-helper`

**Plan:** `/skill-creator` → draft SKILL.md → drop a reference file → fresh session → watch it trigger → **the seam**.

**Fallbacks ready:** paste buffer, backup directory, static screenshots.

---

# The seam

<div class="cols">
<div>

**`tf-helper` — SKILL.md**

```yaml
---
name: tf-helper
description: >-
  Team conventions, module
  layout, GovCloud gotchas...
---

# tf-helper
## When to use...
## Module layout
## Tagging convention
## State backend
```

</div>
<div>

**`tf-reviewer` — agent**

```yaml
---
name: tf-reviewer
model: inherit
color: yellow
tools: Read, Grep, Glob
---

<role>Senior reviewer...</role>
<style>Socratic...</style>
<rules>Never approve
  without a concern...</rules>
```

</div>
</div>

**Same domain. Different context.** The skill *answers*. The agent *pushes back*.

---

<!-- _class: lead -->

![bg right:35%](assets/part4.jpg)

<div class="kicker">Part 4 · 13 min</div>

# Making agents

Anatomy delta · Archetypes · Tool restriction · `tf-reviewer` live · Testing

---

# Anatomy delta — what's different from a skill

<div class="cols">
<div>

**Skill body** *(procedure)*

```markdown
# tf-helper

## When to use
## How to do X
## Output format
## Bundled resources
```

</div>
<div>

**Agent body** *(persona)*

```xml
<role>
  Who you are, expertise depth.
</role>
<knowledge>
  What you know. Where you stop.
</knowledge>
<style>
  How you communicate.
</style>
<rules>
  Hard constraints, with reasons.
</rules>
```

</div>
</div>

Frontmatter adds: `tools:` (restriction), `model:`, `color:`, `memory:`,
and an `<example>`-rich `description:` for auto-delegation.

---

# Two archetypes

<div class="cols">
<div>

### Conversational

You **talk** to them.

- `tf-reviewer`
- `security-advisor`
- `go-expert`
- `interview-coach`

Minimal tools: `Read, Grep, Glob` or none.
Body: `<role>/<knowledge>/<style>/<rules>`

</div>
<div>

### Task

They **do work**.

- `tf-plan-reviewer`
- `code-reviewer`
- `test-generator`
- `deploy-helper`

Tools include `Bash`, `Write`, `Edit`.
Body: `<role>/<instructions>/<rules>`

</div>
</div>

**Decision rule:** *"Are you talking, or delegating?"*

---

# Tool restriction is a feature

The second-most-impactful design decision, after the system prompt.

- **Read-only reviewers** can't accidentally rewrite your Terraform
- **Scoped task agents** can't drift out of their lane
- **No tools at all** is valid — some agents just think + speak

**Anti-pattern that actually happens:**

```yaml
# recipe-advisor agent, wanted to chat about cooking
tools: Read, Write, Bash   # ← why did I give it Bash?
```

*User:* "what's a good weeknight pasta?"
*Agent:* **creates `pasta-recipe.md` in the working directory**

**Fix:** one frontmatter line. `tools: Read` or omit entirely.

---

# `tf-reviewer` — the promotion, fleshed out

```yaml
---
name: tf-reviewer
tools: Read, Grep, Glob        # ← read-only by design
color: yellow
---

<role>Senior Terraform reviewer. 8+ yrs production IaC. AWS,
GovCloud, federal compliance. Prefers boring.</role>

<style>Socratic. Ask the questions that surface the hidden
assumption: "What's the blast radius?" "Who depends on this?"
Answer only after.</style>

<rules>
- MUST NOT write or edit files. Read-only.
- MUST push back before approving. "Looks good" without an
  observation is a review that didn't do its job.
- Destroys → single most important item. Never let them slide.
</rules>
```

**Live:** `@tf-reviewer` review a module we built in the demo.

---

# Testing + iterating agents

Same discipline as skills. Different assertions.

- **Multi-turn scenarios** — conversations, not single prompts
- **Behavioral assertions** — graded by an LLM judge, not regex
  *("Did the agent stay in scope?" "Did it push back before approving?")*
- **Trigger evals** — measure auto-delegation across should-trigger and
  should-not-trigger queries
- **Improvement loop** — test → identify failures → rewrite prompt with
  extended thinking → re-test

`agent-creator` bundles scripts for this.
Same mindset as `skill-creator`. Same craft.

---

<!-- _class: lead -->

![bg right:35%](assets/part5.svg)

<div class="kicker">Part 5 · 3 min</div>

# Decision-tree redux

Four examples, mapped.

---

# The four leaves

| Question | Example | Type |
|---|---|---|
| **Distinct voice / persona?** | `tf-reviewer` | Conversational agent |
| **Fresh, isolated context?** | `security-advisor` | Conversational agent |
| **Constrained tools?** | `tf-plan-reviewer` | Task agent |
| **Otherwise — knowledge in-line** | `tf-helper` | Skill |

> **Skill** = knowledge Claude pulls into *your* conversation.
> **Agent** = a *different* Claude you hand the work to.

Same domain (Terraform) — three different contexts. The context is
the design decision; the domain is incidental.

---

<!-- _class: lead -->
<!-- _footer: '' -->

# Close

**We started with the same question, three answers.**
Now you know what changed. Not the model. Not the prompt. The context.

**In the `presentation/` repo if you want it:**

- `templates/` — annotated starters for skills and agents
- `examples/` — `tf-helper`, `tf-reviewer`, `tf-plan-reviewer`
- `decision-tree.pdf` — pocket reference
- `references/links.md` — full link list

**Go deeper on your own:**

- `skill-creator` — [github.com/anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/skill-creator)
- `agent-creator` — [github.com/lgbarn/agent-creator](https://github.com/lgbarn/agent-creator)
- Agent Skills standard (vendor-neutral) — [agentskills.io](https://agentskills.io)
- Anthropic engineering — [*Equipping agents for the real world with Agent Skills*](https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

**Take what's useful.**
