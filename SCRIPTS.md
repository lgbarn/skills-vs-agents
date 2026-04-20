# Build + prep scripts

Everything a presenter needs to go from source to ready-to-present.

## One-time setup

```bash
# Install the Marp CLI (requires Node)
npm install -g @marp-team/marp-cli

# Verify
marp --version
```

## Build the main deck

```bash
# From the repo root
marp context-matters.md -o context-matters.pdf

# Or with live preview while authoring
marp --preview context-matters.md

# With speaker notes visible during rehearsal
marp --preview --bespoke context-matters.md
```

Presenter notes live in `context-matters.pptx` (not in the Marp
source). If you re-export the pptx from the md source, the notes are
lost — regenerate them with `scripts/add_notes.py`, or edit them in
PowerPoint directly.

```bash
# Regenerate notes from source (requires python-pptx)
uv run --with python-pptx python3 scripts/add_notes.py
```

## Build the one-page decision-tree handout

```bash
# Letter-size portrait, single slide
marp decision-tree.md -o decision-tree.pdf
```

Print it. Pin it to the wall. Slack-pin it. This is the artifact that
survives the talk.

## Prep the live demo

The demo (Part 3) is the highest-risk segment. No pre-recorded video
fallback by design — instead, keep three progressively-degrading
fallbacks ready:

1. **Paste buffer** — the finished `tf-helper/SKILL.md` in your
   clipboard or in a clipboard-history tool (Maccy, Raycast, etc.) so
   you can paste it wholesale if live authoring stalls.
2. **Backup directory** — a known-good copy of `tf-helper/` in a
   sibling path (for example `~/claude-demo-backup/tf-helper/`) so you
   can `cp -R` it into place if the session gets wedged.
3. **Static screenshots** — pre-captured screenshots of the seam
   (SKILL.md side-by-side with the agent markdown) to project if the
   editor itself fails.

Rehearse all three. The point of having fallbacks is not losing thirty
seconds switching to them — that's where the credibility goes.

## Pre-talk checklist (T–1 day)

- [ ] `context-matters.pdf` rebuilt from source, reviewed end-to-end
- [ ] `context-matters.pptx` opens cleanly and shows presenter notes
- [ ] `decision-tree.pdf` rebuilt and legible when printed
- [ ] One full dry-run of the 12-minute demo on actual hardware
- [ ] External display / projector resolution verified
- [ ] VPN / API key / token budget verified
- [ ] `~/.claude/skills/tf-helper/` absent (so you build it live)
- [ ] Backup copy of a working `tf-helper/` stashed outside the working directory
- [ ] Finished `SKILL.md` in a paste buffer
- [ ] `examples/tf-reviewer.md` open in a second editor pane (hidden
      behind the terminal, ready for the seam)

## T–2 hour checklist (morning of)

- [ ] Laptop fully charged; charger in bag
- [ ] Water at the lectern
- [ ] Phone on silent, Do Not Disturb on laptop
- [ ] Slack, email, iMessage fully closed (not minimized)
- [ ] Network + API quota re-verified
- [ ] One last dry-run of just the demo (~10 min)

## After the talk

- [ ] Upload recording to the team's platform (if recorded)
- [ ] Generate a transcript with Whisper or similar (any audio/video
      format Whisper accepts; substitute your own filename):

```bash
# OpenAI Whisper or whisper.cpp
whisper your-recording --model medium --output_format txt
```

- [ ] Pin this repo's URL in the team channel

## Day-of demo fallback ladder

| Stage | Symptom | Fallback |
|---|---|---|
| Draft SKILL.md | Slow Claude / typo under pressure | Paste finished SKILL.md from clipboard, keep narrating |
| Invoke + trigger | Auto-trigger fails | Fall back to explicit `/tf-helper`; if that fails, show a screenshot |
| The seam | Editor freezes | Open `examples/tf-reviewer.md` in the Marp preview pane |
| Catastrophic | API down, network down | Walk through `examples/tf-helper/SKILL.md` and `examples/tf-reviewer.md` read-aloud, using the `pictures/` renders to anchor each beat |
