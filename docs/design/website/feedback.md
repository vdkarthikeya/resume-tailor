# Live Site Feedback

Source: pass over https://vdkarthikeya.github.io on Nov 27, 2026 (desktop dark, desktop light, phone ~390px light). Checked against `.claude/skills/website-rules` and design decisions. Status starts as open until we decide.

## Against standing rules

| Finding | Where | Rule | Status |
|---|---|---|---|
| DATA C8 on Courses | Courses, Fall 2025 | Bad read. Rule meant no Data 8 spotlight in bio/narrative; Courses listing is fine. Skill wording updated | closed |
| Fall 2026 courses show grade `IP` | Courses | No "In progress" tags on Courses | open (confirm whether letter grade IP counts) |

## Content / links

| Finding | Where | Notes | Status |
|---|---|---|---|
| Inline "Next Step" link goes to `#projects` on this site, not the live product | Experience, Fung Fellowship bullets | Projects tab has a working "View site" to https://next-step-2fg.pages.dev/ | open |
| Bio says "CDSS 198: Career Seminar"; Experience (Teaching) lists "CDSS 198 Careers in Data Science & Computing" | About vs Leadership | Rules prefer "CDSS 198: Career Seminar" in prose. Decide whether the Leadership org title should stay the full course name | open |
| Currently says "Fung Fellow, Health Track"; Experience says "Health + Innovation Track" | Rail vs Experience | Same role, two wordings | fixed Nov 28 on `design/revamp-hybrid-motion` (Currently now says Health + Innovation Track) |

## Round 7 (Nov 28)

| Finding | Notes | Status |
|---|---|---|
| Wanted to see the training numbers | Stats line above the chips: Epoch, Loss with sparkline, Accuracy, live from the network. Right-aligned with the controls, no jitter, one line at 375 | fixed |
| Reduced-motion still frame could be unfinished | About 1 in 9 random initializations did not fit in 1,600 epochs, so the still frame showed a half-learned boundary (now visible as "Loss 0.554, 67%"). `settle()` restarts the weights up to three times; 12 of 12 headless runs then fit | fixed |
| Degrees in Education | `--accent-ink` green in both themes, GPA value stays green | fixed |
| Refresh landed mid-page | Tab clicks write the hash and the browser restored scroll. A reload now starts at the top; a fresh `#projects` link still jumps | fixed |
| Favicon clashed (serif DV on cream; PNG and ICO still had the red bar) | DK pixel mark on the dark tile, every file regenerated from one SVG, cache-busted to v=3 | fixed |

## Round 6 (Nov 28)

| Finding | Notes | Status |
|---|---|---|
| Contact left most of the band empty on the right | Mocked four layouts (big email, spread row, centered, tightened). Chose the big email: no box, the email as one Geist Pixel line in `--accent-ink`, 48px at 1440 (under the 54px heading), sized from the column so it is one line with its arrow at 375 (24px). Left edge matches the heading; no overflow; mint underline on hover; checked dark and light | fixed |

## Round 5 (Nov 28)

Committed on local `main`. Not pushed, so not live. Checked with assets re-fetched past the cache at 1440 and 375, dark and light, with every Experience panel open; reduced motion checked in headless Chrome (`--force-prefers-reduced-motion`).

| Finding | Notes | Status |
|---|---|---|
| Dates gray, positions green | `.xp-when`, `.edu-when` and its spans are `--soft` (6.3:1 light); `.xp-role` is `--accent-ink` (7.1:1 light, 7.7:1 dark). Every row in all three panels matches in both themes | verified |
| Company hover turned green next to the green role | Hover now keeps the ink color and adds a 1.5px mint underline | verified |
| Contact card | Only "Reach out to me at" and the email; LinkedIn and GitHub icon buttons in a row under it (`.ct-social`, the hero's buttons) | verified |
| Credit centered | Text center is 0px from the viewport center at 1440 and 375; the rule stays full width | verified |
| Hero intro | Name renders in 9 stepped bands over 0.8s with a mint scanline, then the line, buttons, Currently and chips fade up by about 1.5s. Settled clip is `inset(0)`. Reduced motion shows the name and copy at first paint | verified |
| Education dates sat 50px right of Experience dates | Experience has a 30px toggle column. Education now has a matching empty track, so both date columns start at the same x (1085px at 1440) | fixed |
| Build Your Own World demo lacked the quiz battle | New 20s recording from the game's own code: two BFS walks, a walk into an enemy, the real `renderBattleScreen()` with the BFS question, "bfs" typed and submitted, then the world with 4/5 enemies and score 20. Plays in view; a frame at 14.6s shows the quiz. The question bank's first draw is unseeded in the game, so the harness rerolled it to the BFS question | verified |
| Scanline width | The scanline spans the heading box, which is a bit wider than the balanced two-line name at 1440 (575px box, about 511px of text). Reads as a render cursor | open (cosmetic) |

## Round 4 finish (Nov 28)

Merged into local `main` (fast-forward, commit 9481804). Not pushed, so not live. `assets/projects/cards.json` (internal provenance notes) is gitignored, not committed.

| Finding | Notes | Status |
|---|---|---|
| Courses back in term columns | Grade column fixed at 2.2em, left-aligned; every `.c-grade` in a term shares one left edge at 1440 and 375 | verified |
| Contact card | Fits its content (310px for 264px of content at 1440): "Reach out to me at", email, "or DM me on LinkedIn" with icon, no divider | verified |
| Education GPA and dates | "GPA:" with the value in `--accent-ink`; dates 14.5px in one left-aligned column (`.edu-when` and `.xp-when` each share one left edge) | verified |
| SB 79 demo | 12s StoryMap scroll wired as the card video. Line rewritten as co-authored; fire-hazard and displacement checks stated as team work ("we"). StoryMap still not linked (maps are sign-in gated) | fixed on branch |
| Hindsight demo | Onboarding step 1 only (16s), poster on the Data Science major step. Team backend returns 502 "Storage is unavailable" on `POST /profiles`, so the Credits view can't be recorded and the app is not linked. Re-record to Credits with `/private/tmp/claude-501/rec/hrec.js` (scratch, may be cleared) once the backend works | open (blocked by backend) |
| Degree wording | Site, meta tags and skills now say Data Science with a concentration (Conc.) in Applied Mathematics | site fixed |
| Degree wording in resume-tailor and the Master Doc | `resumes/*.tex`, `master_doc.md`, `RESUME_RULES.md`, tests/fixtures and the Master Doc Claude Doc still say "Data Science and Applied Mathematics". Changing them means rebuilding the resume PDFs (also the four in `resumes/` here) | open (Karthik's call) |
| Sticky bar should blend into the hero | Frost of the page color (78%, 6px blur) on `.bar::before`, faded out below the bar by a mask; the field now runs under it. Tab text measured 6.3 to 7.2:1 over the live field in both themes. Solid with a hairline after the hero | fixed on branch |

## Karthik's round 4 picks (Nov 28, from mockups)

| Finding | Notes | Status |
|---|---|---|
| Contact and the Experience toggle looked unstyled | Partly stale CSS in the browser. Also a real bug: orphaned `.ct-k`/`.ct-copy` lines and a stray `}` in `styles.css` swallowed the whole 400px media block. Removed | fixed on branch |
| Contact looked unfinished | Compact split card: "Reach out to me at", email, a lighter inset divider, LinkedIn label + icon. Modest 20px type | fixed on branch |
| Experience toggle | Big dimmed Geist Pixel labels, no counts, "Student Leadership" renamed "Leadership", "Work" on phones. Dim level is AA for large text | fixed on branch |
| Education rows | Dates over location on the right, "GPA 3.85 / 4.00" under the degree; big GPA number removed | fixed on branch |
| Courses | One line per course, grades in one right-hand column (every `.c-grade` right edge equal at 1440 and 375) | fixed on branch |
| Hero caption row | Only the Class A / B chips and the reshuffle icon remain, bottom right of the field; caption, sparkline and loss removed | fixed on branch |
| Hindsight and SB 79 need real demos | Both wired as in-view videos (see the round 4 finish table) | SB 79 done; Hindsight partial |

## Karthik's round 3 review (Nov 28)

| Finding | Notes | Status |
|---|---|---|
| Fonts inconsistent (Archivo, Newsreader, Fragment Mono, Geist Pixel mixed) | One Geist family: Pixel everywhere, Sans for paragraphs, Mono only in the terminal demo | fixed on branch |
| Experience should toggle, not scroll | Category toggle Work / Teaching / Leadership | fixed on branch |
| SB 79 should show the GIS map work; Hindsight should have a recorded demo | Recorded by a subagent from the public StoryMap and the live Hindsight site (see the Projects grid) | see status below |
| Contact should be one note with email plus a LinkedIn icon | Done; GitHub, Resume and Copy removed | fixed on branch |
| Remove Resume from the top bar | Done; Resume stays in the hero | fixed on branch |
| Reshuffle and the network description belong near the animation | Caption row and reshuffle icon now sit under the field | fixed on branch |

## Karthik's review of the Live Training build (Nov 28, round 2)

| Finding | Notes | Status |
|---|---|---|
| Felt "too vibe coded"; hero animation read as a separate boxed thing | Split hero: identity left, network as full-bleed background on the right, no frame or bordered caption row | fixed on branch |
| Projects spread across two pinned set pieces plus a grid | One grid; Next Step leads; real demos play in view (two recordings, crossfade, typed terminal, looping schematic) | fixed on branch |
| Experience and Leadership not merged | One Experience section: Work Experience, Teaching, Student Leadership; four tabs | fixed on branch |
| Contact section unorganized | Contact rows (Email with Copy, LinkedIn, GitHub, Resume) and a (c) year + name credit; Back to top removed | fixed on branch |
| Title font (Archivo) for subheadings, companies, project names was a letdown | Geist Pixel, picked by Karthik | fixed on branch |
| `phone-strip.webp` no longer used | Left in `assets/projects/next-step/` in case a phone demo returns | open (delete if unwanted) |

## Accuracy flags (Nov 28 card audit)

| Finding | Where | Notes | Status |
|---|---|---|---|
| Scheme line claimed tail-call optimization | Projects | Code has the TCO stub unfilled. Line now says eval/apply with lexically scoped environments, so closures and recursion work | fixed Nov 28 on branch |
| SB 79 line said 6,413 features; StoryMap captions say 6,528 and 6,493 | Projects | Count removed from the line. The StoryMap's maps need an ArcGIS sign-in, so it is not linked. resume-tailor and the Master Doc still say 6,413 | site fixed; resume and Master Doc open (Karthik's call) |
| Movie Genre Macro F1: notebook best 0.647, resume and Master Doc say 0.66 | Projects card image, resumes | Site line states no number; the card chart shows the notebook's real values. Which number is right for the resume is Karthik's call | open (resume and Master Doc) |
| SightLine showed an "In progress" status label | Projects | Against the no-tags rule. Removed; SightLine is now a set piece whose note said the pull requests were open (both merged Nov 14, so the card now says "merged") | fixed Nov 28 on branch |
| SightLine public README says "nothing to show for my part yet" | GitHub | Stale now that the embedding and scoring stages exist locally | open |

## Layout / UX

| Finding | Where | Notes | Status |
|---|---|---|---|
| Tab row overflows on phone; "Leadership & Involvement" truncates | ~390px width | scrollWidth 592 vs client ~354. Rules want every tab visible together (no hamburger). May need a shorter label or wrap | fixed on `design/revamp-hybrid-motion` (short tab labels from `sections[2]`, 5-column row under 760px, no overflow at 375px) |
| Experience and Leadership rows stay collapsed until the + is tapped | Experience, Leadership | Works as designed. Call out only if first-time readers should see one entry open by default | open |

## Checked and fine

- (Nov 27, superseded by the redesign) Black / white only; Newsreader only; no em dashes.
- Dark default and light toggle both work; theme persists.
- Profile photo loads (desktop and phone). Case-sensitive `profile.JPG` is correct.
- Leadership logos under `assets/logos/` load.
- Resume link opens `Resume.pdf`.
- Projects: Next Step has View site + View code; others have View code; no project dates.
- Education and Contact me at block present on About.

## Repo hygiene (local)

| Finding | Notes | Status |
|---|---|---|
| Nested folder `vdkarthikeya.github.io/vdkarthikeya.github.io/` | Accidental second clone inside the real project. Site files and CLAUDE.md live in the parent | open |
| `CLAUDE.md`, `.claude/`, `notes/` are untracked | Public GitHub Pages repo. Keep local / decide whether to commit or gitignore | open |

## Dec 11, 2026 content update
- Done: Fung dates end Dec 2026 with presentation and honorable mention bullet; DATA C8 UCS1 (Spring 2027) in Teaching; Open Projects Director of SWE (Education Dept) in Leadership; Next Step line and demo film refreshed from the live Next Step site.
- Done Dec 12: the award is the "Glue Award" (from the certificate), on the SightLine card note and the ML resume. "Incoming" dropped from the Spring 2027 roles on the site and all four resumes.
- Open: Confirm the exact honorable mention wording (Fung final presentation). Resume-tailor, Master Doc and memory not yet synced.
