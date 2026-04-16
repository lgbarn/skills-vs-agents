# Build + prep scripts

Everything you need to go from source to ready-to-present.

## One-time setup

```bash
# Install the Marp CLI (requires Node)
npm install -g @marp-team/marp-cli

# Verify
marp --version
```

## Build the main deck

```bash
# From the presentation/ directory
marp context-matters.md -o context-matters.pdf

# Or with live preview while authoring
marp --preview context-matters.md

# With speaker notes visible (during rehearsal)
marp --preview --bespoke context-matters.md
```

## Build the one-page decision-tree handout

```bash
# Letter-size portrait, single slide
marp decision-tree.md -o decision-tree.pdf
```

Print it. Pin it to the wall. Slack-pin it. This is the artifact
that survives the talk.

## Record the backup demo MP4

The live demo is the highest-risk segment. The MP4 is insurance.

**What to record:**
A full, clean walkthrough of building `tf-helper` — `/skill-creator`
kickoff through the seam where you show `tf-reviewer.md`. ~10 minutes.

**How to record:**

```bash
# Recommended: OBS Studio. Free, reliable, tunable.
# Source: Display Capture (full screen) or Window Capture (terminal + editor).
# Audio: your mic — narrate while you record, since the recording is
#   your fallback narration too. If live fails and you play the MP4,
#   the audience hears your pre-recorded voice.

# Save to:
/Users/lgbarn/Personal/presentation/assets/demo-backup.mp4
```

**Test it:** play it end-to-end before the talk. If there's no sound,
you'll find out on the day — too late.

## Record the hook clips

Three ~20-second clips, concatenated into one `assets/hook-clips.mp4`.

**What to record, in order:**

1. Vanilla Claude (no skills) answering "how should I structure a
   Terraform module for our project?" — expect a generic, textbook
   answer.
2. Claude with `tf-helper` installed, same question — expect team-
   specific answer citing module layout and GovCloud quirks.
3. `@tf-reviewer` invoked with the same question — expect it to not
   answer directly, but push back with Socratic questions.

Concat with ffmpeg:

```bash
# Put the three clips in assets/raw/clip1.mp4, clip2.mp4, clip3.mp4
cd assets/raw
cat > concat.txt <<EOF
file 'clip1.mp4'
file 'clip2.mp4'
file 'clip3.mp4'
EOF
ffmpeg -f concat -safe 0 -i concat.txt -c copy ../hook-clips.mp4
```

## Pre-talk checklist (T–1 day)

- [ ] `context-matters.pdf` built and visually reviewed end-to-end
- [ ] `decision-tree.pdf` built and legible when printed
- [ ] `assets/demo-backup.mp4` recorded, confirmed playable with sound
- [ ] `assets/hook-clips.mp4` recorded, confirmed playable with sound
- [ ] QR code on freeze-frame slide points at the `presentation/` repo
- [ ] One full dry-run of the 12-minute demo on actual hardware
- [ ] External display / projector resolution verified
- [ ] VPN / API key / token budget verified
- [ ] `~/.claude/skills/tf-helper/` absent (so you can create it live)
- [ ] Backup copy of `tf-helper/` stashed at `assets/tf-helper.backup/`
- [ ] Finished `SKILL.md` in a paste buffer (Maccy, or copy to clipboard
      and note not to overwrite)
- [ ] `examples/tf-reviewer.md` open in a second editor pane (hidden
      behind the terminal, ready for the seam)

## T–2 hour checklist (morning of)

- [ ] Laptop fully charged; charger in bag
- [ ] Water at the lectern
- [ ] Phone on silent, Do Not Disturb on laptop
- [ ] Slack, email, iMessage fully closed (not minimized)
- [ ] Backup MP4 open in a background window, window-switcher-accessible
- [ ] Network + API quota re-verified
- [ ] One last dry-run of just the demo (~10 min)

## After the talk

- [ ] Upload recording to your team's platform
- [ ] Generate a transcript with Whisper or similar:

```bash
# If you installed whisper.cpp or OpenAI Whisper
whisper talk-recording.mp4 --model medium --output_format txt
```

- [ ] Pin the `presentation/` repo URL in the team channel

## Day-of demo fallback reference

| Stage | Symptom | Fallback |
|---|---|---|
| Draft SKILL.md | Slow Claude / typo under pressure | Paste finished SKILL.md from clipboard, keep narrating |
| Invoke + trigger | Auto-trigger fails | Fall back to explicit `/tf-helper`; if that fails, show a screenshot |
| The seam | Editor freezes | Open `examples/tf-reviewer.md` in Marp preview pane |
| Catastrophic | API down, network down | Hotkey the `assets/demo-backup.mp4`, say *"Claude's being finicky — let me roll the tape"*, and narrate along with the recording |
