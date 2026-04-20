"""Write presenter notes into context-matters.pptx.

Idempotent: running it replaces the notes on every slide with the
strings in NOTES below. Edit NOTES, re-run, and the deck is updated.

Run with uv (recommended) or any Python that has python-pptx:

    uv run --with python-pptx python3 scripts/add_notes.py
    # or
    pip install python-pptx
    python3 scripts/add_notes.py

Resolves the pptx path relative to this file, so it works from any cwd.
"""

from pathlib import Path
from pptx import Presentation

REPO_ROOT = Path(__file__).resolve().parent.parent
PPTX = REPO_ROOT / "context-matters.pptx"

NOTES = [
    # 1 — Cover
    """Welcome. 60-minute internal tech talk — Skills vs. Agents, Context matters.
Who I am: Luther, PSD Solution Execution. Audience: anyone writing Claude Code workflows.
Goal by the end: nobody on our team should ever confuse a skill and an agent.
Timing: 5 parts (10 / 15 / 12 / 13 / 3), plus hook + thesis + close. Q&A at end.""",

    # 2 — Hook
    """Three live or pre-captured screenshots: the same Terraform module question, three different setups.
Vanilla Claude: a generic, correct answer.
Claude + tf-helper skill: the SAME answer, but with OUR conventions, OUR GovCloud gotchas.
tf-reviewer agent: refuses to answer. Asks "what's the blast radius? who depends on this?"
Pause. Let silence land. Then the punchline: "What changed? Not the model. Not the prompt. The context."
That's the whole talk in 90 seconds.""",

    # 3 — Thesis
    """Read the two definitions aloud, slowly. Don't rush this slide.
Skill = knowledge pulled INTO your conversation. Agent = a DIFFERENT Claude you hand the work to.
Call out vendor-neutrality: Anthropic introduced the pattern; agentskills.io is now the cross-vendor standard.
The 4-question filter: any "yes" flips to Agent. We'll return to this exact slide at the close.""",

    # 4 — Part 1 lead
    """Part 1, 10 minutes. Four gaps most Claude Code users haven't filled yet.
These aren't hypothetical — these are gaps I watched on our team.
Set the hook: two of these belong to skills, two belong to agents. We'll map them at the end of Part 1.""",

    # 5 — Gap 1 — description-based triggering
    """Ask the room: "how many of you type /skill-name manually?" — most hands go up. That's the bottom 10% of the value.
The description is a PROMPT TO CLAUDE about when to load this skill. Polite descriptions don't get picked up. Pushy ones do.
Rewrite test: if your description reads like a summary, it's wrong. Rewrite as an INSTRUCTION.
Anecdote: tf-helper trigger rate jumped from ~20% to ~80% just by rewriting the description — no body change.""",

    # 6 — Gap 2 — subagents
    """You've already used agents — Explore, Plan, the review subagents that ship in Claude Code.
Three properties that matter: separate context, scoped tools, parallel execution.
Parallel is the superpower: spawn three in one message, go read email, come back with three answers.
Repeat the mental model twice: "a different Claude for a different job." That's it. That's the primitive.""",

    # 7 — Gap 3 — memory system
    """Memory is file-based. Not RAG. Not a vector DB. Markdown files on disk under ~/.claude/projects/<project>/memory/.
MEMORY.md is the index — always loaded into every session. Keep it under ~200 lines or it gets truncated.
Individual files load ON DEMAND by description/relevance — same progressive-disclosure pattern as skills.
Agents opt in via `memory: user` in frontmatter. This is how a conversational agent gets stateful across sessions.
We'll show a real memory tree in Part 4 when we build tf-reviewer.""",

    # 8 — Gap 4 — CLAUDE.md vs. skill vs. memory
    """This table fixes 80% of "where does this go?" questions on our team.
Walk it row by row. Emphasize the "who edits" row — CLAUDE.md is you, manually; memory is Claude, automatically.
Symptoms to watch for: CLAUDE.md over 500 lines → pull triggered sections into a skill.
You keep pasting the same context at session start → that belongs in memory, not CLAUDE.md.""",

    # 9 — Transition — skill vs agent territory
    """Read the four-row table aloud.
Two gaps belong to skills (auto-triggering, CLAUDE.md overflow). Two belong to agents (subagents, memory-backed persona).
That's the map for the rest of the talk.
Transition line: "Let's make.""",

    # 10 — Part 2 lead — Making skills
    """Part 2, 15 minutes — the longest section.
Five beats: anatomy, triggering, progressive disclosure, the eval loop, where skills live.
At the end of Part 2 we move into the live demo (Part 3), so make sure laptop is unlocked and tf-helper scaffolding is open in a second window.""",

    # 11 — Anatomy
    """Every skill is a directory with SKILL.md at the root. That's the contract.
Frontmatter (YAML) + body (markdown) + optional bundled files in scripts/ references/ assets/.
Bundled files only load when the body references them — lazy by design.
Team norm at PSD: put team-specific skills in .claude/skills/ and commit them. Personal skills stay in ~/.claude/skills/.""",

    # 12 — Description is the triggering mechanism
    """Claude reads only the DESCRIPTION (not the body) to decide whether to pull a skill in on a given turn.
The body is 500 lines; the description is ~100 words. Only the description is in every turn's metadata.
Pushy not polite. Cover the real phrasings: "hey can you look at this tf file", "what's our tagging convention again".
Your first description is always wrong. Version 3 is usually right. That's what the eval loop is for.""",

    # 13 — Progressive disclosure
    """Walk the nesting diagram: metadata (always loaded) → body (loaded when triggered) → bundled files (on demand).
Context budget is real. Every token is money and latency.
Design rule: heavy skill + lazy references beats light skill that crams everything inline.
Put the 80% case in the body; put the 20% edge cases in references/ and link from the body when needed.""",

    # 14 — The eval/iterate loop
    """Read the big-text line aloud: "You don't write a skill. You iterate a skill."
The loop: draft v0 → test with 2–3 realistic prompts → review the TRANSCRIPTS (not just the final answer) → rewrite → repeat.
Cut what isn't pulling weight. A skill that doesn't trigger isn't a skill — it's a file.
Anthropic's skill-creator (in Claude Code) bundles scripts for this. Other vendors don't ship an equivalent; the loop still applies, the tooling is yours to build.""",

    # 15 — Where skills live
    """Three locations. Choose by scope, not convenience.
Personal (~/.claude/skills/) — cross-project, just for you. Great for personal workflow helpers.
Project (.claude/skills/) — team-specific, version-controlled, part of the repo. This is where team conventions live.
Plugin (marketplace) — distributed to many users. Only when a skill is mature and reusable.
Default: personal for general-purpose; project for team-specific conventions.""",

    # 16 — Part 3 lead — Demo
    """Part 3: LIVE demo of building tf-helper. 12 minutes.
Plan: run /skill-creator → draft SKILL.md → drop a reference file → open a fresh session → watch it auto-trigger on a real phrasing.
THEN reveal "the seam" slide — same domain, two different shapes.
Fallbacks ready (see SCRIPTS.md): paste buffer with the final SKILL.md, backup directory, static screenshots. Use them without apology if the live demo misbehaves.""",

    # 17 — The seam
    """This is the turning point of the talk. Pace up.
Same domain (Terraform). Same team conventions. TWO DIFFERENT THINGS.
Left: skill — frontmatter + a PROCEDURE body (When to use / How / Output).
Right: agent — frontmatter + a PERSONA body (role / style / rules).
Read the punchline: "Same domain. Different context. The skill answers. The agent pushes back."
Transition into Part 4.""",

    # 18 — Part 4 lead — Making agents
    """Part 4: Making agents. 13 minutes.
Five beats: anatomy delta, two archetypes, tool restriction, tf-reviewer fleshed out (live), testing.
Remind the audience: the agent IS a different Claude. Fresh context. Different system prompt. Scoped tools.""",

    # 19 — Anatomy delta — what's different from a skill
    """Skill body = procedure. Agent body = persona. That's the delta.
XML-style tags for agents: <role>, <knowledge>, <style>, <rules>. Claude was trained on these — use them.
Frontmatter adds: tools (restriction), model, color, memory, and a description rich with <example> blocks for auto-delegation.
Call out: auto-delegation is the parent Claude choosing to spawn this agent without the user typing the name.""",

    # 20 — Two archetypes
    """Conversational — you TALK to them. Minimal tools (Read, Grep, Glob or none). Body is role/knowledge/style/rules.
Examples: tf-reviewer, security-advisor, go-expert, interview-coach.
Task — they DO work. Tools include Bash, Write, Edit. Body is role/instructions/rules.
Examples: tf-plan-reviewer, code-reviewer, test-generator, deploy-helper.
Decision rule (say this out loud): "Are you talking, or delegating?" That picks the archetype.""",

    # 21 — Tool restriction is a feature
    """Second-most-impactful design decision after the system prompt.
Read-only reviewers literally CAN'T rewrite your Terraform. The tool list enforces it.
No tools at all is valid — some agents just think and speak.
Tell the recipe-advisor story. I gave it Bash because "why not." Asked for a weeknight pasta. It created pasta-recipe.md in my working directory.
Fix is one frontmatter line: tools: Read, or omit tools entirely. Blast radius = zero.""",

    # 22 — tf-reviewer live
    """Walk the YAML top-down. tools: Read, Grep, Glob — read-only by design, not by policy.
<role>: 8+ years production IaC, AWS, GovCloud, federal. "Prefers boring" — one line that sets the whole stance.
<style>: Socratic. Ask the questions that surface the hidden assumption before answering.
<rules>: never approve without an observation; destroys are the single most important item.
Live step: @tf-reviewer on the tf-helper module we built in Part 3. Watch it push back before approving. Let the room see the difference.""",

    # 23 — Testing + iterating agents
    """Same discipline as skills. Different assertions.
Multi-turn — conversations, not single prompts. A good agent holds line across 4–5 exchanges.
Behavioral assertions graded by an LLM judge (not regex): "Did it stay in scope?" "Did it push back before approving?"
Trigger evals: measure auto-delegation on should-trigger AND should-not-trigger queries. Both matter.
Improvement loop: test → identify failures → rewrite prompt with extended thinking → re-test. agent-creator bundles scripts for exactly this.""",

    # 24 — Part 5 lead — Decision-tree redux
    """Part 5, 3 minutes. The close.
One table that maps four examples to the four leaves of the decision tree from slide 3.
Then the final callback to the hook.""",

    # 25 — The four leaves
    """Walk the table. Same domain (Terraform), four different shapes.
tf-reviewer → distinct voice → conversational agent.
security-advisor → isolated context → conversational agent.
tf-plan-reviewer → constrained tools, does work → task agent.
tf-helper → knowledge inline → skill.
Repeat the thesis line. Then the punchline: "The context is the design decision. The domain is incidental.""",

    # 26 — Close
    """Callback to the hook: same question, three answers. Now you know what changed. Not the model. Not the prompt. The context.
Point at the repo: templates/, examples/ (tf-helper, tf-reviewer, tf-plan-reviewer), decision-tree.pdf, references/links.md.
"Go deeper" list is on the slide — skill-creator, agent-creator, agentskills.io, Anthropic engineering post.
Last line: "Take what's useful." Then: questions.""",
]


def set_notes(slide, text: str) -> None:
    tf = slide.notes_slide.notes_text_frame
    tf.clear()
    lines = text.strip().splitlines()
    tf.paragraphs[0].text = lines[0]
    for line in lines[1:]:
        p = tf.add_paragraph()
        p.text = line


def main() -> None:
    prs = Presentation(PPTX)
    if len(prs.slides) != len(NOTES):
        raise SystemExit(
            f"slide count {len(prs.slides)} != notes count {len(NOTES)} — "
            f"update NOTES to match the deck or vice versa"
        )
    for slide, note in zip(prs.slides, NOTES):
        set_notes(slide, note)
    prs.save(PPTX)
    print(f"wrote notes to {len(NOTES)} slides in {PPTX.name}")


if __name__ == "__main__":
    main()
