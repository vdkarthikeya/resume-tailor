---
name: website-implementation
description: Plan changes to the Next Step website against my vision and a very high quality bar, using the feedback we have collected. Use when I ask to improve, redesign or implement anything on the Next Step website, work through Sabrina's or interview feedback, or decide what to build next on the site. Produces the focused brief, then hands it to goal-prompt. Does not build the site in this session.
---

# Website Implementation

I want the Next Step website to feel like a calm tool a stressed person needs, not a demo. This skill holds my vision and bar, picks the right feedback for each change, and hands one focused brief to goal-prompt. It does not write the /goal prompt itself and it does not build.

## Read first (only what the task needs)
- references/vision.md: my vision, the design bar and the rules. Always read it.
- references/current-state.md: what works and what does not on the site today, how to run it, and what has not been checked. Treat it as perishable. If it looks out of date, run the site (preview "next-step") and fix the file as part of the task.
- next-step/docs/FEEDBACK_MAP.md: which interview feedback is already built and what is still open. Read it before choosing work, so nothing finished is redone.
- context/fellowship-overview.md: the repo path, the bar for the final and the deadline.
- Feedback sources, only when a change needs them: Sabrina's Drive doc "TAC - Bet #3 Prototype Feedback", and the Bet 3 section of the Bet #3 doc and the Interviews doc (links in the canonical doc, via context/fellowship-overview.md). Re-read them from Drive. Do not paste their contents into this skill.

## Process
1. Take my request. Fix misheard words, ask if unclear.
2. Read FEEDBACK_MAP.md and the feedback the request touches. List which items it covers and which are already built.
3. Check each item against references/vision.md. Cut or defer anything that adds clutter, adds a feature before the core task works, or needs facts nobody has verified. Say what was cut and why, in one line each.
4. Group the rest into one change that makes sense on its own, small enough to finish and verify well. Prefer one excellent change over several shallow ones.
5. State the bar for this change in plain words, drawn from vision.md, plus how a new user would be able to tell it works.
6. Hand off to goal-prompt: invoke the goal-prompt skill with that brief as the input, including the repo path and the instruction to read references/vision.md in this skill folder. Deliver the prompt it writes. Nothing else.

## Rules
- Do not copy facts from other files into this skill. Point to the file.
- The live AI chat (the Desk, see vision.md) is core. Never plan a change that removes or hides it.
- Every user-facing rule, number and phone number on the site must come from public/sources.json. Never invent one.
- Letter format, legal deadlines and state rules are unverified. Flag them for expert review, do not settle them in code.
- Work lands on a branch. No push to main, no deploy, no contacting anyone, unless I say so.
- Site copy follows context/voice.md: plain, short, no emojis, no em or en dashes.
