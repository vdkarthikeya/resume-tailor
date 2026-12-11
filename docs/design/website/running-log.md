# Running Log

Newest entry on top. Each entry: date, decisions, progress, next steps.

Say "wrap up" when a session is done. The log is updated then (sessions are not detected automatically).

## 2026-12-11 (Fung finish, spring roles, Next Step film)
- Decisions:
  - Fung ended Dec 2026. Honorable mention is the first Fung bullet: judges gave 3 teams one; praised slide and website design, which Karthik designed. Pushed and live.
  - Next Step card: the 160s demo film from the live Next Step site replaced the 14s recording (3 MB). Card text now covers every exchange with the insurer.
  - Spring 2027 roles: DATA C8 UCS1 (hired Dec 11, under Professors DeNero and Sridharan) and Open Projects Director of SWE, Education Department, both shown as "Incoming Spring 2027" with logos (Data 8 logo, Open Projects OP mark, CS 61A lambda). CDSS 198 Transfer Seminar tutor ends Dec 2026; Career Seminar Reader continues (hired, offer letter due Dec 16).
  - Resumes: DATA C8 replaces the CDSS 198 entry on all four (a separate entry pushed ML to 2 pages). ML and PM carry the honorable mention; ML carries the glue award. Open Projects director stays off resumes until January.
  - SightLine glue award (received at the end-of-semester banquet, for showing up to every meeting and being social) is on the card and the ML resume. Exact award name still unknown.
  - Courses: Spring 2027 column added (CDSS 94 full title, CS 161, IEOR 160, INTEGBI 35AC, EECS 127 still waitlisted, counted at Karthik's request).
- Progress: resume-tailor tests 78 of 79 pass with pymupdf (test_track_local fails only because Google mode is on here). All four PDFs checked: one page, no em dashes.
- Open:
  - Everything is pushed in both repos and live (checked the Courses column and the Incoming Spring 2027 dates on the live data.js).
  - Live Claude Doc Master Doc not synced (no link). Local master_doc.md is edited but uncommitted on purpose: resume-tailor is public and that file holds private notes. Consider untracking it.
  - Fall 2026 grades, the exact glue award name, EECS 127 waitlist.
  - Karthik's own deadlines: Meta assessments and CDSS 198 Reader letter by Dec 16, UCPath direct deposit and TRS timesheets.
- Next: January, add real bullets under DATA C8 and Open Projects and decide on the PM resume; drop "Incoming" once they start. Fill Fall 2026 grades when posted.

## 2026-11-28 (rounds 5 to 7 built and live)
- Decisions:
  - Round 5: dates are soft gray, Experience positions are `--accent-ink`, and a hovered company link gets a mint underline. The credit is centered, the hero name renders in with stepped pixel bands, and the Build Your Own World demo shows a real quiz battle rendered by the game's own code (the harness rerolls the unseeded question bank to the BFS question).
  - Round 6: Contact has no box. The email is one large Geist Pixel line sized from the column width (48px max, one line with its arrow at 375). Picked over a spread row, a centered card and a tightened card, after mocks.
  - Round 7:
    - The hero stats line is back as its own row above the chips (epoch, log-loss sparkline, accuracy). This reverses round 4's removal.
    - Education degrees are green, and the GPA value stays green; Karthik wants both highlighted.
    - A reload always starts at the top; a fresh `#section` link still jumps.
    - Favicon: "DK" (Dhana Karthikeya; dropping the last name is normal for personal marks, and the full name is next to it everywhere), drawn as Geist Pixel squares on the dark tile with a mint bar.
- Progress:
  - Commits pushed to main and live: 1a6a3b5 (round 5), f8c0d40 (round 6), 3d0cfae (round 7). Each was checked at 1440 and 375, dark and light, with no overflow, no em dashes and no console errors.
  - Fixed along the way: Education dates now share Experience's date column. Reduced-motion `settle()` restarts the weights up to 3 times, because about 1 in 9 initializations stalled and painted a half-learned still frame.
  - Skills, the .agents mirror and feedback.md were updated for each round.
  - Pushing uses `gh` as the credential helper (`git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push`), since git has no stored HTTPS login.
- Open:
  - The hero scanline is a bit wider than the name at 1440 (cosmetic).
  - Stats labels dip to about 4.4:1 over the busiest 5% of the field (same as the Class B chip).
  - Carried over: the degree wording in resume-tailor, the Master Doc and the resume PDFs; the Hindsight re-record once its backend works; the skills and notes are not on GitHub.
- Next: review the live site on a phone (hard refresh, or a private window for the favicon). Decide whether the resume and Master Doc degree wording should be synced.

## 2026-11-28 (round 4 finished, merged and live; round 5 planned)
- Decisions:
  - SB 79 is co-authored (Salvador Regla). The line says "With a co-author" and treats the fire-hazard and displacement checks as team work ("we").
  - Hindsight uses the partial onboarding clip, with no app link while its backend returns 502 on profile save.
  - The degree is "Data Science, with a concentration (Conc.) in Applied Mathematics", never "Data Science and Applied Mathematics".
  - The sticky bar is a 78% frost of the page color with a 6px blur, faded out by a mask below the bar. The field now runs under it. It turns solid after the hero.
  - `cards.json` is internal and gitignored.
  - Round 5 picks:
    - Dates gray everywhere; Experience positions in `--accent-ink`; company-link hover becomes a mint underline.
    - The Contact card keeps only the email; LinkedIn and GitHub icon buttons go under it.
    - The credit is centered.
    - Hero intro is a pixel render, picked by Claude after Karthik left it open; he saw mocks of pixel render, decode and typewriter.
    - The Build Your Own World demo must show a real quiz battle.
- Progress:
  - Round 4 built and verified in 4 headless passes (1440 and 375, dark and light, with and without reduced motion, cache off): no overflow, no em dashes, no errors; bar text 6.3 to 7.2:1; all four videos play in view and pause out of view.
  - og.jpg recaptured.
  - Skills, the .agents/AGENTS.md mirror and feedback.md updated.
  - Committed 9481804, fast-forward merged into main and pushed. Pages built and the live site was smoke-tested.
  - Round 5 plan at `~/.claude/plans/should-we-color-the-validated-ripple-of-4f976bb7-8faa-4190-bebc-06172ca51bf4.md`; goal prompt saved at `notes/goal-prompt-round5.md`.
- Open:
  - Resume-tailor, the Master Doc and the resume PDFs and LaTeX here still say "Data Science and Applied Mathematics" (Karthik's call).
  - The Hindsight demo needs a re-record to Credits once the backend works.
  - The game source exists only at `~/Desktop/cs61b/sp26-proj5-g139/proj5`. The public repo is a README only, so a cloud session can't record the battle. Check the CS 61B policy before putting the source on GitHub, even privately.
  - The skills, CLAUDE.md and notes are not on GitHub, so cloud sessions can't read them.
- Next:
  - Run `notes/goal-prompt-round5.md` locally (laptop open or plugged in with `sudo pmset -a disablesleep 1`, undone afterwards).
  - Or split it: the cloud does the CSS/JS items with the rules inlined in its prompt, and the game recording plus doc updates run locally.
  - Review before pushing main.

## 2026-11-28 (Live Training promoted, rounds 1 to 3, round 4 handed off)
- Decisions: Live Training hero (a real MLP learning two spirals) and Forest palette are on the branch. Round 2: split hero with the network as background, Experience and Leadership merged into one section with a category toggle (Work Experience, Teaching, Leadership), one project grid with real demos that play only in view (Next Step recording, Build Your Own World game recording, SightLine looping schematic, Scheme typed terminal, Hindsight crossfade), no pinned set pieces. Round 3: one font family (Geist Pixel everywhere, Geist Sans for paragraphs, Geist Mono only in the terminal demo), Resume removed from the bar, Contact cut to email + LinkedIn. Accuracy: Scheme no tail-call claim, SB 79 no feature count, no F1 number on the site, no "In progress" tag. Karthik approved one fictional Alex Rivera demo profile on the Hindsight team backend for a recording.
- Progress: all of rounds 1 to 3 built and checked at 1440 and 375, dark and light, reduced motion (shim). Skills, CLAUDE.md, notes/feedback.md updated; the .agents/AGENTS.md mirror has round 2 but not all round 3 edits. og.jpg recaptured. Nothing committed.
- Open: Hindsight and SB 79 recordings not made (Hindsight needs the demo profile; SB 79 StoryMap not yet checked). Resume-tailor and Master Doc still say Macro F1 0.66, SB 79 6,413 and Scheme tail-call (Karthik's call). favicon.ico/png still have the old red bar. phone-strip.webp unused.
- Next: paste the round 4 /goal prompt (Contact split card, big-label Experience toggle without counts and "Leadership" rename, Education dates right with GPA under the degree, one-line Courses with aligned grades, hero chips + reshuffle only, Hindsight and SB 79 recordings). Hard-reload when reviewing; stale CSS made round 3 look unstyled.

## 2026-11-28 (hero + palette decided, goal prompt written)
- Decisions: Live Training hero (MLP learning a two-spiral decision boundary) replaces the gradient-descent hero. Forest replaces signal orange, with a brighter mint highlight (`--hot`) for the boundary line and marks. Orange's meaning ("heat = lowest loss") belonged to the old hero. A third motion moment is allowed: a scroll-scrubbed SightLine pipeline schematic (CLIP windows, three scores, recap strip). Projects become cards with real screenshots from `assets/projects/cards.json`.
- Progress: compared the current and Live Training heroes side by side on `localhost:8765`. Wrote the plan (promote the concept into root, animation refinements, cards, SightLine set piece, skill updates) and a /goal prompt at `notes/goal-prompt-live-training.md`. No site files changed. Nothing committed.
- Still binding: fix the accuracy flags before cards go live (Movie Genre Macro F1 0.6473 vs 0.66, no Scheme tail-call claim, no sign-in-gated SB 79 links or mismatched counts). The design, rules and structure skills still describe orange + gradient descent until the build lands.
- Next: paste `notes/goal-prompt-live-training.md` into a fresh /goal session on `design/revamp-hybrid-motion`. Review the result, then decide on commit and merge. No deploy.

## 2026-11-28 (concept polish, not promoted)
- Decisions (concept only, `concepts/v2/training/`, not root / not live): Forest is the locked palette (near-black `#0a120e`, wall green `#0f3c38` sampled from the interior photo). Navy and burgundy stay as `?p=` only; the palette picker is gone. Hero default is flat and centered (name, line, buttons as one band; Currently as a centered row). `?hero=left` keeps the split column. Contact footer is one sentence: email and LinkedIn, no icon row. About no longer says "from Vijayawada, through De Anza" in one line. Education is a real subheading. Leadership org stays Archivo; the role line is Newsreader. Root design skill is unchanged (signal orange + gradient-descent hero) until this concept is promoted.
- Decisions (heroes): Gradient descent still the stronger first impression for a broad ML reader. MCMC mock is the better specialist signal among the five new mocks, not a replacement yet. Live Training stays the concept page under test.
- Progress: Live Training page at `concepts/v2/training/` with forest default, project cards from `assets/projects/` (SightLine still a placeholder), quieter course labels, icon hero CTAs, rewritten hero line (no course-staff brag). Five mocks at `concepts/v2/mocks/` (MCMC, PCA, Kalman, confusion matrix, factor graph). Local server `localhost:8765`. Nothing committed.
- Accuracy flags before any promote: Scheme interpreter does not do tail-call optimization (card line already muted). SB 79 StoryMap maps are sign-in gated; feature counts disagree with the site. Movie Genre notebook Macro F1 is 0.6473, skill says 0.66.
- Next: Karthik picks the hero (gradient descent vs Live Training vs MCMC) and whether flat-center stays. Then promote into root on `design/revamp-hybrid-motion`, fix the accuracy flags, add a SightLine diagram, and commit only when asked. No merge, no deploy.

## 2026-11-27 (redesign / goal-prompt)
- Decisions: Hybrid editorial (C) + motion hero/set piece (B). Old B&W / Newsreader / flat-rail locks are superseded for the upcoming redesign; accuracy and anti-AI-slop rules still bind. Work lands on branch `design/revamp-hybrid-motion` (not main / live). Vite allowed only if needed for static GitHub Pages.
- Progress: gathered Facebook reel resources into `notes/design-resources-from-reels.md`; wrote goal prompt at `notes/goal-prompt-design-revamp.md`; skills readiness for creating/editing website skills confirmed earlier in session.
- Next: paste the goal prompt into a fresh Claude Code /goal session to build the redesign on the branch; review the result before merge/deploy.

## 2026-11-27 (goal-prompt skill)
- Progress: copied Fung Fellowship's goal-prompt skill and adapted it for this portfolio at `.claude/skills/goal-prompt/SKILL.md`. Linked it from CLAUDE.md.
- Decision: goal prompts target vdkarthikeya.github.io; read this repo's skills and notes/feedback.md; verify dark/light and desktop/~375px; edit data.js; no push to live Pages by default; running log only on "wrap up".
- Next: use /goal-prompt when something should run in a fresh session. Still open: pick fixes from notes/feedback.md; remove nested clone when ready.

## 2026-11-27 (session log + live review)
- Progress: set the portfolio folder up like Fung Fellowship. Added notes/running-log.md and notes/feedback.md. CLAUDE.md now says to read the log at session start and update it on "wrap up".
- Progress: browsed the live site (About, Experience, Leadership, Projects, Courses; dark and light; desktop and ~390px phone). Wrote findings into notes/feedback.md.
- Decision: same wrap-up habit as Fung. Log updates only when Karthik says "wrap up".
- Decision: workspace root is the parent folder with CLAUDE.md, not the nested `vdkarthikeya.github.io/` clone.
- Decision: Data 8 rule was over-read. Listing DATA C8 on Courses is fine. Skill now says not to spotlight Data 8 in the bio or narrative. Feedback item closed.
- Open feedback still: IP grades on Courses; Next Step Experience link → `#projects`; Career Seminar vs full course title; Health Track vs Health + Innovation Track; phone tab overflow; nested clone; whether to commit or gitignore notes/CLAUDE/.claude.
- Next: pick what to fix from notes/feedback.md. Remove the nested clone when ready.
