---
name: website-design-decisions
description: Why the portfolio site looks the way it does: the hybrid editorial shell, the Live Training neural-network hero, the project demo grid, Forest palette, type, layout, design history and dropped options. Use before changing visual design, colors, fonts, motion or layout.
---

# Website Design Decisions

Site: vdkarthikeya.github.io
Last updated: Nov 28, 2026, round 7 (hero stats line, green degrees, reload to top, DK favicon; round 6: Contact email as one large line, no box; round 5: gray dates and green positions, Contact card plus an icon row, centered credit, pixel-render hero intro, Build Your Own World demo with a real quiz battle; round 4: Contact split card, big-label Experience toggle, Education and Courses rows, chip-only hero controls, Hindsight and SB 79 recordings; round 3: one Geist font family, Experience toggle; earlier in round 2: split background hero, merged Experience, one project grid with real demos, Contact section; merged into local `main` Nov 28, not pushed or live yet)
Where a later decision replaced an earlier one, the later one wins and the old one is listed under "Superseded".

## 1. Where the design ended up

An editorial site with live math in the background: a split hero, one Experience section grouped by category, one project grid with real demos, and a real Contact section. Calm and scannable for internship recruiting.

- Goal: a recruiter or fellowship reader meets an AI/ML-interested Data Science student (concentration in Applied Mathematics) at Berkeley who feels hireable and a little crazy, not a designer carnival, and nothing reads as vibe coded.
- One long page with a sticky bar of four tabs plus the theme toggle (no Resume in the bar), in this order: Hero, About, Experience (category toggle), Projects (one grid), Courses, then a compact Contact card and a credit line.
- Forest palette: near-black green and a cool green-gray light mode, with wall green (`--accent`, sampled from the portrait photo) and one brighter mint highlight (`--hot`). Light and dark modes, dark by default.
- Type: one family. Geist Pixel for everything, Geist Sans only for paragraphs, Geist Mono only inside the Scheme terminal demo.
- Motion lives in the background layer. The hero field bleeds to the edges and fades into the page; project demos play only while in view. Everything else gets at most a short fade-up on scroll.
- Must not look AI-generated. Every visual has to be explainable by Karthik in a live conversation.
- Favicon: "DK" as Geist Pixel squares in `--ink` on the dark `--bg` tile with a mint bar, so the tab icon matches the page. Drawn as rects, not text, because favicons cannot load web fonts.

## 2. Why each choice was made

**Hero: split, with Live Training as the background**
- Karthik's review (Nov 28, round 2): a centered band with a framed figure and a caption row under it read as "a separate thingie". Now identity sits in the left column (name, line, buttons, Currently) and the network's spirals sit in the right half as part of the background. A linear scrim from the left keeps text AA. A long bottom gradient melts the field into the page. Nothing frames it.
- Round 4: the only thing under the field is a small row at its bottom right with the Class A / Class B chips and a reshuffle icon. Karthik dropped the caption sentence, the loss sparkline and the loss number.
- Round 7: Karthik wanted to see the training happen, so the numbers came back on their own line above the chips, right-aligned with them: "Epoch 1,240   Loss [sparkline] 0.041   Accuracy 99%" in 12px Geist Pixel, labels `--soft`, values `--ink` with tabular figures and fixed widths so nothing jitters, the log-scale loss sparkline in `--hot`. It updates every 4 frames from the real network (`drawSpark()`), shows final values under reduced motion, and fits one line at 375 (tighter gaps and a 46px sparkline under 400px). Labels measure 5.0:1 light and 5.3:1 dark on the typical field, about 4.4:1 at the busiest 5% (same as the Class B chip); values 12:1 or better. No caption sentence came back.
- It is his field, not decoration. `net.js` is a hand-written MLP: 2 inputs, two tanh hidden layers of 16 units, one sigmoid output, binary cross-entropy loss, full-batch Adam. It trains live on two interleaved spirals.
- Round 5 intro (pixel render): the name draws in top to bottom in 9 stepped bands over 0.8s (`clip-path` with `steps(9)`), with a 2px mint scanline riding the edge and fading out. The line, buttons, Currently and the chips then fade up at 0.75s, 0.9s, 1.05s and 1.2s, while the field's 0.85s point stream-in runs underneath, so the page "renders" in about 1.5s. It won over other mocks because it matches the pixel face and reads as the page rendering, with no random glyphs or scrambled letters. Reduced motion turns animations off, so the name shows at once with no clip.
- On load the points stream in, the boundary bends from almost a line into a full spiral in about 4 to 6 seconds, then the data slowly rotates (a real distribution shift) and the model keeps re-learning, so it never freezes.
- What is drawn: a soft two-tone probability fill, equal-confidence contours by marching squares, p = 0.2 and 0.8 lines in faint mint, and the p = 0.5 boundary in bright mint. Class A points are filled and class B hollow; a ring shows the model's confidence on each point; misclassified points pulse.
- Click or tap the field to add a point of the chosen class. The field brightens near the cursor. Reshuffle or the R key reseeds.
- Performance: specialized grid forward pass, tanh table, interlaced rows (about 4 to 7ms per frame at 1440px), automatic coarsening, pause offscreen. Reduced motion trains offscreen and paints one still frame.
- Phones: the copy comes first and the spirals sit below it in the same background layer.

**Experience: one section, three real categories, one toggle**
- Experience and Leadership used to be separate tabs. Karthik asked to merge them and cluster by what the work actually is: Work Experience (Fung Fellowship, IDX Exchange, Guang Labs, Kirsch Center), Teaching (Computer Science Mentors, CDSS 198 Transfer Seminar, CDSS 198 Careers, CS 61A, Mentors at De Anza), Leadership (CDSS Dean's Cabinet, Boundary.0, De Anza Student Government, Indian Students Association). Round 3: a toggle shows one group at a time instead of one long scroll, and arrow keys move between tabs. Round 4: the toggle is big Geist Pixel labels (30px desktop, 20px phones) with no box and no counts, "Student Leadership" is renamed "Leadership", and phones show "Work". Inactive labels are dimmed to a 70% mix of soft into the background (3.2:1 light, 4.1:1 dark, AA for large text); on phones, where 20px is not large text, they use full soft. The active label is ink with a short mint underline. Rows still expand for bullets. Round 5: the role line under each company is `--accent-ink` green and every date is soft gray, so the eye reads company, then position, then dates; a hovered company link gets a mint underline instead of turning green next to the green role.

**Projects: one grid with real demos**
- Two pinned scroll set pieces (Next Step, SightLine) plus a grid split projects across three places. Now every project is one card in one grid, and the demos play inside the cards:
  - Next Step (lead card, spans both columns): the demo film from the live Next Step site (160s, 3 MB, `assets/projects/next-step/demo.mp4`, swapped in Dec 11, 2026; it replaced the 14s recording of the older letter-only demo).
  - Build Your Own World: about 20s of frames rendered by the game's own code via a reflection harness (`demo.mp4`, 197 KB): world generation, two BFS walks with enemies chasing, then a walk into an enemy, so the game's own collision check starts a quiz battle. The battle frames are the game's `renderBattleScreen()`; the answer is typed into its `currentAnswer` and submitted through its `submitBattleAnswer()`, so the enemy count drops and the score goes up. The poster stays the dungeon.
  - Hindsight: 16s of the live app's onboarding (a demo student picks a college, San Jose State and the Data Science major). It stops at step 1 because the team backend fails on profile save, so the app is not linked.
  - Scheme Interpreter: a terminal that types out the real session (same inputs and outputs as the captured run).
  - SightLine: the pipeline schematic looping on time (windows, CLIP embedding clusters, 0.5/0.2/0.3 score bars, 12-slot 60s recap), since its real footage shows identifiable classmates.
  - SB 79: a 12s scroll of the real co-authored StoryMap, cut before the ArcGIS sign-in wall.
  - Movie Genre: its real chart, still.
- Videos are muted, looped, `playsinline`, loaded only when first in view, and paused when out of view or on hidden tabs. Reduced motion shows posters and the finished terminal and schematic.

**Contact and credit**
- Round 6: no box. A small "Reach out to me at" line in soft gray, then the email as one large Geist Pixel line in `--accent-ink` with a small arrow and a mint underline on hover. It is sized from the column width (`min(48px, (100vw - 2 * pad) / 13.9)`), so it stays under the 54px section heading and the email plus arrow always fit one line on phones. Karthik found the boxed card left most of the 1320px band empty; the big line reads as one more editorial heading and keeps the shared left edge (a centered card was mocked and rejected because it only split the empty space). Under it, 24px down, the hero's LinkedIn and GitHub icon buttons in a row. Then a thin full-width rule and a centered "(c) year + full name" like a watermark. No Resume or Copy rows. No Back to top.

**Palette: Forest (CSS variables in `styles.css`)**
- Dark (default): bg #0A120E, bg-2 #101A16, ink #E8EEEC, soft #94A39E, line #1A2621, accent (wall green, button fill) #0F3C38, accent-ink #5FB3A9, hot (mint) #6FD3C2, viz-a #4FB8A8, viz-b #B4C6BE.
- Light: bg #EEF2F1 (cool green-gray, deliberately not cream), bg-2 #E2E8E6, ink #0A120E, soft #4A5C57, line #CFD8D5, accent #0C322E, accent-ink #0F5A53, hot #0E8274, viz-a #0F5A53, viz-b #5A6E67.
- Why Forest: the wall green comes from Karthik's own portrait photo, it is rarer than orange among creative-developer portfolios, and two-class teal and sage reads as "model" rather than "fire". Orange's reason (heat = lowest loss) belonged to the gradient-descent hero, which is gone. The weak spot of Forest is a dull dark accent, so `--hot` adds one brighter mint for the decision boundary, Currently bullets, the sparkline, focus rings, set piece picks and progress lines, and the primary button hover. Never a background wash or gradient.
- Contrast (WCAG, checked Nov 28): every text pair passes AA in both modes. Lowest text pairs: light soft 6.3:1, dark soft 7.2:1, accent-ink 7.1:1 light and 7.7:1 dark. Light `--hot` is 4.2:1 on bg and is used only for graphics, never text. Button text is 12:1 or better; the button hover is mint with dark text in dark mode and deep green with white text in light mode.

**Type**
- One family, Geist, everywhere (round 3). Karthik found the mix of Archivo, Newsreader, Fragment Mono and Geist Pixel ugly and inconsistent and asked for the same font A to Z.
- Geist Pixel (Vercel's pixel typeface, Google Fonts, one weight) for every non-paragraph element: hero name, nav tabs, buttons, chips, Currently, section and group headings, companies, schools, dates, GPA, course rows, project titles and notes, the SightLine labels, contact and credit. `font-synthesis: none` keeps it crisp, so emphasis is size only. No negative tracking or width axes.
- Geist Sans for paragraphs only: the hero line, intro, role lines, bullets and project lines. It is the same family's text face, so long reading stays comfortable.
- Geist Mono only inside the Scheme terminal demo, because that shows real program output.

**Layout**
- One page with a sticky bar of four tabs (About, Experience, Projects, Courses), always visible together. It highlights the current section and jumps on click. Old `#leadership` links land on Experience. Below 860px the tabs use short labels in one row.
- The bar blends into the hero (round 4 finish): Karthik wanted it to sit more subtly on the animation. Over the hero it is a light frost of the page color with a small blur, and its bottom edge fades out instead of ending on a line, so the network reads as continuing under it. 78% opacity is the floor that keeps soft tab text AA over the bright mint boundary. After the hero it turns solid with a hairline, so reading sections never have text behind the tabs.
- Editorial section heads: a big wide heading and a hairline. No section numbers and no tagline under any heading.
- Every piece of text sits in the reading column or a clear row. No small labels floating in corners, gutters or over the hero field.
- About: full-color portrait, greeting, intro and the education rows: logo, school, degree in `--accent-ink` green (round 7, mirroring the green Experience positions) and a small "GPA: 3.85 / 4.00" line (value also `--accent-ink`; Karthik wants both highlighted) on the left, and dates over location on the right in one fixed-width, left-aligned column at 14.5px that lines up with the Experience dates (under the degree on phones). Education carries an empty 30px grid track to mirror the Experience toggle column, so both date columns start at the same x.
- Courses: term columns (Karthik reverted the one-list layout). Each course shows its code over its full title, with the grade in a fixed 2.2em left-aligned column, so A and A- start at the same x.

**Rows with toggles (Experience)**
- The organization, role and dates are always visible. A plus button on the right reveals the bullets. The whole row tints on hover.
- Logos sit in 44px white tiles. Local logos are 160px squares that fill the tile. Remote favicons get padding.

**No build step**
- Plain HTML, CSS and vanilla JS, so it stays a static GitHub Pages site. The motion needed no Vite or library: the MLP and its drawing are hand-written canvas 2D, and both scroll drivers are a few lines of JS writing CSS variables or SVG attributes.

## 3. How the look evolved (short history)

1. **May 31:** First build in charcoal and gold with Fraunces. You said it looked too AI-generated and disliked the font. Rebuilt with Schibsted Grotesk, no glows or noise, projects as a plain list.
2. **Jun 1:** Fraunces + Hanken Grotesk, warm off-white and sage accent, hash-based routes for full-page views.
3. **Jun 11:** Editorial two-column rail layout adopted (sticky narrow left column, content on the right) to stop empty half-cards.
4. **Jun 14:** Full rebuild to a research-lab look: Inter + IBM Plex Mono, slate and navy. "Recently Watched" removed. Unverified frameworks moved to a "currently learning" column.
5. **Jun 15-16:** Compared concepts (Index, Stone, Grid, Nocturne). You asked about pure black and white and whether it could be made classy.
6. **Jul:** Vollkorn + Karla + IBM Plex Mono on cream with terracotta accent. Lowercase everywhere, education timeline, rectangular photo.
7. **Aug:** Logo system, card-style experience entries, in-content tab bar replacing the floating pill nav.
8. **Oct-Nov:** Black and white, Newsreader only, title case, no taglines, no tags, photo rail plus tabs.
9. **Nov 27:** Hybrid motion redesign. Single page with sticky tabs, gradient-descent WebGL hero, Next Step device set piece, signal-orange accent, Archivo + Newsreader + Fragment Mono. Built on `design/revamp-hybrid-motion`.
10. **Nov 28 (round 1):** Live Training hero (a real MLP learning a two-spiral decision boundary) replaced gradient descent, Forest replaced signal orange, project cards with real artifact images replaced plain rows, and a SightLine pipeline schematic became the third motion moment. The hero became one centered band with the figure under it. Same branch, not merged.

11. **Nov 28 (round 2):** Karthik said round 1 felt vibe coded. The hero became a split with the network as background, Experience and Leadership merged into three real categories, the two pinned set pieces became one project grid with real demos (screen recording, game recording, crossfade, typed terminal, looping schematic), the footer became a Contact section with a (c) credit line, and Geist Pixel became the title font.

12. **Nov 28 (round 3):** one Geist family everywhere (Pixel + Sans for paragraphs), Experience category toggle, Hindsight and SB 79 recordings, a one-line Contact with a LinkedIn icon, no Resume in the bar, and the hero caption and a reshuffle icon moved under the field.

13. **Nov 28 (round 4):** Contact became a compact split card, the Experience toggle became big dimmed Pixel labels with "Leadership" renamed, Education moved the dates into one left-aligned column and the GPA under the degree (value in green), Courses went back to term columns with one grade column, the hero kept only the chips and reshuffle, Hindsight and SB 79 got real recordings (SB 79 reworded as co-authored), the degree became "Data Science, concentration in Applied Mathematics", and the sticky bar became a soft frost that fades into the hero.

14. **Nov 28 (round 5):** dates went soft gray everywhere and Experience positions went `--accent-ink` green, the company-link hover became a mint underline, the Contact card kept only the email with LinkedIn and GitHub icon buttons under it, the credit was centered, the hero name got a pixel-render intro, the Education date column was aligned with Experience's, and the Build Your Own World recording gained a real quiz battle.

15. **Nov 28 (round 6):** Contact dropped its box. The email became one large Geist Pixel line sized from the column width, with the icons under it, after mocks of a big line, a spread row, a centered card and a tightened card.

16. **Nov 28 (round 7):** the hero stats line came back on its own row (epoch, loss sparkline, accuracy), Education degrees went green, a reload always starts at the top, and the favicon became a DK mark (Dhana Karthikeya, ending on the K people know) drawn as Geist Pixel squares on the dark Forest tile with a mint bar.

## 4. Superseded decisions (do not bring back)

- The serif "DV" favicon on a cream tile, with a green or red bar (replaced in round 7 by the DK pixel mark on the dark Forest tile).

- The boxed Contact card (round 5), and a centered Contact card (mocked in round 6, rejected): replaced by the large email line.

- Archivo, Newsreader and Fragment Mono (replaced in round 3 by the Geist family; mixing families read as inconsistent).
- The "or DM me on LinkedIn" line inside the Contact card (round 4), and ink-mixed dates (replaced in round 5 by the card plus an icon row, and soft gray dates).
- Company names turning green on hover.
- Contact rows for Email, LinkedIn, GitHub, Resume with a Copy button, and the one-line 36px Contact with a LinkedIn icon on the same row (replaced in round 4 by the compact card).
- The segmented, boxed Experience toggle, and the "Student Leadership" label.
- The big GPA number column in Education, and the one-list course layout with right-aligned grades.
- The Contact card's divider and separate "LinkedIn" label row.
- An opaque sticky bar over the hero, and "Data Science and Applied Mathematics" as the degree name.
- The hero caption sentence under the field. (The loss sparkline and numbers came back in round 7 as their own stats line.)
- Resume in the sticky bar.
- The hero caption row in the left column, and a text "Reshuffle" button (now a plain row under the field with an icon).
- Experience groups stacked in one long scroll (replaced by the category toggle).

- Pinned scroll set pieces (the Next Step browser and phone mockup, the SightLine scroll-scrubbed schematic) and any scroll-jacking (replaced Nov 28 round 2 by demos inside one project grid).
- A centered hero band with a framed figure and a bordered caption row under it (replaced by the split hero with the field as background).
- Separate Experience and Leadership tabs, and the "Experience and Leadership never share a subsection" rule (replaced by one Experience section with three groups).
- The one-sentence "Contact me at ... or find me on LinkedIn." footer and the Back to top link (replaced by the Contact section and credit line).
- Archivo for company names, project titles and subheadings (replaced by Geist Pixel).
- Rejected title fonts: Newsreader semibold, Instrument Sans, Geist, Instrument Serif, Bricolage Grotesque, Gloock, Young Serif, Bodoni Moda, DM Serif Display, Funnel Display, Mona Sans, Syne, Gabarito.

- Signal orange (#FF5B1F / #C2410C) as the accent, and the gradient-descent (Langevin) hero with WebGL contours (both replaced Nov 28 by Forest and Live Training).
- The `?p=` palette switcher and the other concept palettes (navy, burgundy, crimson and the rest).
- Projects as plain text rows, and a striped "diagram coming" placeholder card.
- A Currently list inside About (it now sits in the hero's left column).
- A "Contact me at" footer with the email alone.

- Black, white and gray only with no accent (replaced by one signal-orange accent on Nov 27).
- Newsreader as the only font (replaced by the type roles above).
- The sticky photo rail on the left, and tab buttons that swap whole pages.
- Cream or warm paper background and the serif-plus-cream look (you called it an obvious AI tell). The light bg must stay cool and neutral.
- Accent red (#A6362F), terracotta, sage, navy, gold.
- Vollkorn, Karla, IBM Plex Mono, Fraunces, Hanken Grotesk, Inter.
- Lowercase section text and uppercase tab labels.
- A "Recently Watched" section.
- A Skills section and a "currently learning" toolkit.
- Short-bullets-only for Experience. Experience bullets are now fuller (see the rules file). Leadership stays short.
- A floating pill nav and any hamburger or drawer menu.
- "Show all details" button, "Current" tags, "In progress" tags, status dots.
- Stat numbers on every line.
- The giant hero name: "Karthik" at up to 268px, width 125%, weight 800, stretching in from 62% on load, in a 100vh hero (replaced Nov 27 by the calm full-name heading because it felt loud).
- Floating text at random spots: the hero stats readout and corner caption, the mono name kicker, gutter section numbers, "01 / Featured Project" labels and project index numbers (all removed Nov 27).

## 5. Guardrails for future visual changes

- Motion lives in the background layer: no frames, boxes or captions around an animation. Only the hero field and in-view project demos move. Do not add marquees, custom cursors, parallax, pinned sections or scroll-jacking.
- No purple or blue neon, no mesh-gradient blobs, no glassmorphism cards, no 3D icon packs, no emoji, no stock illustrations.
- Any new visual must be explainable as real math or a real project artifact. Decorative particles with no meaning are out.
- Project demos are real only: recordings of the real thing, real screenshots, real program output, or a schematic of the real mechanism. Never mock up screens that do not exist.
- Every motion needs a reduced-motion path and must not cause horizontal overflow at 375px.
