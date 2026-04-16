---
marp: true
size: letter
paginate: false
theme: default
style: |
  section {
    font-family: -apple-system, "Helvetica Neue", sans-serif;
    padding: 60px;
    background: #fafafa;
  }
  h1 { color: #1a1a1a; font-size: 44px; margin-bottom: 0; }
  h2 { color: #444; font-weight: 400; font-size: 24px; margin-top: 8px; }
  .framework {
    background: white;
    border-left: 6px solid #0066cc;
    padding: 24px 28px;
    margin: 32px 0;
    font-size: 26px;
  }
  .framework strong { color: #0066cc; }
  .tree { font-size: 24px; line-height: 1.8; }
  .tree .q { font-weight: 600; }
  .tree .a { color: #0066cc; font-weight: 600; }
  .footline {
    margin-top: 32px;
    padding-top: 12px;
    border-top: 1px solid #ddd;
    font-size: 16px;
    color: #666;
  }
---

# Skills vs. Agents
## Context matters

<div class="framework">

**Skill** = knowledge Claude pulls into *your* conversation.
**Agent** = a *different* Claude you hand the work to.

</div>

<div class="tree">

**Skill or agent — any "yes" flips to Agent:**

1. Does the work need a distinct **voice / persona / style**? &nbsp;→ &nbsp;<span class="a">Agent</span>
2. Does the work need a **fresh, isolated context**? &nbsp;→ &nbsp;<span class="a">Agent</span>
3. Does the work need **constrained tool access** (read-only, scoped)? &nbsp;→ &nbsp;<span class="a">Agent</span>
4. Otherwise — knowledge + procedure applied in-line. &nbsp;→ &nbsp;<span class="a">Skill</span>

</div>

<div class="footline">

`presentation/` — templates, examples, and the full talk. &nbsp;&nbsp;&nbsp; Start: `templates/SKILL.md.template`

</div>
