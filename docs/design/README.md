# Design rules for the Resume Tailor UI

Copied on Dec 11, 2026 from the portfolio site (`vdkarthikeya.github.io`) and the Fung Fellowship / Next Step project, so a session here never has to ask for them again. Read the relevant files before changing `static/index.html` or any user-facing text.

## Folders

- `website/`: the portfolio site's rules and decisions.
  - `website-rules.md`: standing rules (look, text formatting, banned elements, ordering, writing style, accuracy, process).
  - `website-design-decisions.md`: why the site looks the way it does, superseded options and guardrails.
  - `website-structure.md`, `about-karthik.md`, `goal-prompt.md`, `CLAUDE.md`, `feedback.md`, `running-log.md`, `design-resources-from-reels.md`: structure, bio facts, prompt template, session brief, QA log, history, reel research.
- `fung-next-step/`: Next Step (Fung Fellowship) design, voice, vision and documentation rules.

## Decision for this tool (Dec 11, 2026)

Karthik asked for a palette and font different from the site's Forest + Geist, tried amber and violet, and settled on classic black and white. So for `static/index.html` only:

- Palette: classic black and white (neutral grays, no hue). Only the status colors (ok, warn, bad) carry hue. Defined as CSS variables at the top of the stylesheet.
- Fonts: Outfit for headings, labels and buttons; DM Sans for reading text.
- Everything else in `website/website-rules.md` and the guardrails in `website/website-design-decisions.md` section 5 still applies. In particular: no filler, no taglines or subtitles under headings, no decorative or floating text, no em dashes, no emoji, no glassmorphism, no gradient washes, no cream paper (keep light mode cool), title case headings, plain direct wording, AA contrast in both modes, reduced-motion fallbacks, nothing overflowing at 375px.
- Rules that are about the portfolio's content (Experience toggle, Contact, project accuracy) do not apply to the tool's UI, but the accuracy rules still apply to any resume wording.
