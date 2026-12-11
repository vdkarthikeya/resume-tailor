# CLAUDE.md

Personal portfolio site for Karthik (Dhana Karthikeya Ventrapragada), live at vdkarthikeya.github.io. Plain HTML, CSS and vanilla JS on GitHub Pages. No framework, no build step. All content lives in `data.js`.

This file is only a map. Read the linked docs before making changes, and open only the ones the task needs.

## How to work

- Read `notes/running-log.md` at session start when continuing prior work.
- Say "wrap up" when a session is done. The running log is updated then (sessions are not detected automatically).
- Live-site review findings live in `notes/feedback.md`. Update status there when something is fixed or deferred.

## Where to look

These are skills in `.claude/skills/`. Load the one the task needs.

| If the task is about... | Skill |
|---|---|
| Why the site looks the way it does, colors, fonts, what was dropped | @.claude/skills/website-design-decisions/SKILL.md |
| Code layout, tabs, data model, assets, sync checklist | @.claude/skills/website-structure/SKILL.md |
| Wording, formatting, what must not appear, accuracy, process | @.claude/skills/website-rules/SKILL.md |
| Facts about Karthik: education, roles, projects, claims to keep accurate | @.claude/skills/about-karthik/SKILL.md |
| Turning a ramble into a /goal prompt for a fresh session (not building now) | @.claude/skills/goal-prompt/SKILL.md |

## Always true (details in the docs)

- Editorial look with live math (merged into local `main` Nov 28, 2026; not pushed, so not live yet): Forest palette, one font family (Geist Pixel everywhere, Geist Sans for paragraphs), light and dark modes, split hero with the Live Training network as background, one project grid with real demos that play in view, no pinned set pieces.
- Edit content in `data.js`. Never hardcode content in `index.html`.
- No em dashes, no tags, no taglines under headings, title case for tabs and headings.
- Nothing goes on the site unless Karthik can explain it in a live conversation.
- Update the repo directly. Do not hand over find-and-replace blocks.

## Key files

- `data.js`: all site content (`siteData`)
- `app.js`: render functions, tab scroll-spy, project demo playback
- `net.js`: hand-written MLP (forward, backward, Adam) and the spirals dataset
- `hero.js`: Live Training hero (the MLP learning a spiral decision boundary on canvas)
- `sightline.js`, `sightline.css`: SightLine looping schematic (card demo)
- `styles.css`: styling and theme variables
- `index.html`: shell
- `resumes/`: hosted resume PDFs and LaTeX sources (`resumes/src`)
- `Resume.pdf`: the ML resume, linked from the site
- `profile.JPG`: profile photo (case-sensitive filename)
- `notes/running-log.md`: decisions, progress, next steps (update on "wrap up")
- `notes/feedback.md`: open feedback from live reviews

## Related

- Resume source repo: `../resume-tailor` (resumes/*.tex, bank/*.json, master_doc.md)
- Full Master Doc lives at `../resume-tailor/master_doc.md`. Read it only when the about-karthik skill lacks a fact. Never copy it into this repo, which is public.
- A change to content must also be reflected in resume-tailor, the Master Doc and memory. See the sync checklist in .claude/skills/website-structure/SKILL.md.

## Keeping docs current

When a design decision or rule changes, update the matching skill in `.claude/skills/` in the same change.
