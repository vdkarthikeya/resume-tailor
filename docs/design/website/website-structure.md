---
name: website-structure
description: Code and page structure of the portfolio site: files, sections, siteData data model, hero and project demo code, assets, and the sync checklist across repos. Use before editing data.js, app.js, hero.js, styles.css or adding sections and content.
---

# Website Structure

Site: vdkarthikeya.github.io (GitHub Pages)
Repo: vdkarthikeya/vdkarthikeya.github.io. Live branch is main. The hybrid motion redesign (round 4) was merged into local `main` on Nov 28, 2026 by fast-forward from `design/revamp-hybrid-motion`. It is not pushed, so the live site still shows the old design until main is pushed.
Last updated: Nov 28, 2026 (round 7)

## 1. Tech and architecture

- Plain HTML, CSS and vanilla JavaScript. No framework, no build step, no dependencies. Deploys as static files.
- Code files:
  - `index.html`: shell only. It loads Geist Pixel, Geist and Geist Mono from Google Fonts, the favicons, `styles.css`, `sightline.css`, then `data.js`, `net.js`, `hero.js`, `sightline.js` and `app.js`.
  - `styles.css`: all styling. Light theme on `:root`, dark on `:root.dark`. Font tokens: `--f-display` = `--f-title` = `--f-mono` = Geist Pixel, `--f-body` = Geist (paragraphs), `--f-code` = Geist Mono (terminal demo). Color tokens: `--bg`, `--bg-2`, `--panel`, `--ink`, `--soft`, `--line`, `--line-2`, `--accent`, `--accent-ink`, `--hot`, `--on-accent`, `--on-hot`, `--btn-hover`. The hero reads `--viz-a`, `--viz-b`, `--hot`, `--ink`, `--viz-fill`, `--viz-line`, `--viz-glow`.
  - `sightline.css`: styles for the SightLine schematic inside its project card.
  - `data.js`: one `siteData` object holding all content. Edit content here only.
  - `net.js`: `window.TinyNet` (`Net`, `spirals`, `rng`). A hand-written MLP with forward, backward and Adam.
  - `hero.js`: the Live Training hero. `window.Hero` exposes `init()`, `stats()`, `reshuffle()`, plus `bench()` and `advance(n)` for debugging.
  - `sightline.js`: `window.SightLine` with `media()` (SVG markup), `attach(el)`, `play(on)` (time loop, about 12s plus a hold) and `state()`.
  - `app.js`: render functions that build every section from `siteData`, plus the tab bar scroll-spy, row toggles, `setupDemos()` (in-view playback for card demos and the Scheme `typer`), the contact copy button and reveal-on-scroll. It calls `Hero.init()` after rendering.
- Rule: never hardcode content in the HTML. Everything the site shows comes from `data.js`.
- One exception: `<title>`, the meta description and the Open Graph tags (`og.jpg` preview image) are static in `index.html`, because link previews and crawlers do not run JS. Keep them in line with `siteData.hero`.
- Theme script runs in `<head>` before paint. It adds the `dark` class unless localStorage `theme` is `light`.

## 2. Page layout

```
header.bar (fixed)       nav.tabs (4 links) | theme toggle
section.hero#top > .stage#stage
                         canvas#heroField + canvas#heroDots (background layer, full bleed)
                         .hero-band (2 columns): #heroCopy (name, line, buttons, Currently) | .hero-fig (#spot, empty, spirals center here; #lab under it, bottom right: chips + reshuffle)
main.content (max 1320px)
  section#home           About: portrait, greeting, intro, Education
  section#experience     .xtabs (role=tablist, 3 .xtab) + 3 .xpanel (role=tabpanel, one visible) with .xps rows
  section#projects       ul.pjs: one card per visible project, first is .pj-lead (spans both columns)
  section#courses        .terms list: .term rows (label | ul of .course: code, title, grade)
  section#contact        .ct-block: .ct-note, .ct-mail (large line, font-size from column width)
                         .ct-social: two .btn.btn-ico links (LinkedIn, GitHub), the hero's icon buttons
footer#credit            centered (c) year + full name
```

- A reload always starts at the top (`history.scrollRestoration = "manual"` in the head script, and `init()` clears the hash when the navigation type is `reload`). A fresh visit with a hash still jumps to that section.
- Tabs are anchor links with `data-go`. A click scrolls to the section with the bar height offset. Scroll-spy sets `.active`. `#about` maps to `#home`. Old hash links still work on load.
- Over the hero the bar is a frost on `.bar::before`: 78% page color, a 6px backdrop blur, and a mask that fades it out 30px below the bar, so the field (which now starts at the very top: `.stage` carries the bar offset as padding) shows through with no edge. 78% keeps `--soft` tab text at AA even over the mint boundary line. `app.js` adds `.solid` after the hero: plain page color and a `--line` hairline.
- Below 1180px the tabs use the short label. Below 760px the bar wraps to two rows and the tabs become a 5-column row.

## 3. Hero (`hero.js` + `net.js`)

- Model: `TinyNet.Net([2, 16, 16, 1])`, inputs scaled by 1.6, tanh hidden layers, sigmoid output, BCE, full-batch Adam. Data: `TinyNet.spirals(seed, perClass, 1.75 turns, noise 0.03)`, 110 points per class (80 under 760px).
- Schedule: points stream in over 0.85s, then 1 epoch per frame until epoch 260 and 2 after. LR 0.022 decaying with epoch; once loss is under 0.05 it drops to 0.008 and trains 1 epoch per frame while the data rotates at 0.028 rad/s. A stalled run (loss over 0.3 after 1,600 epochs) restarts the weights.
- Drawing: the logit is evaluated on a grid (8px cells, 9px on phones) with a specialized forward pass (separable first layer, tanh lookup table, alternate rows on alternate frames). Region fill goes through a small offscreen ImageData scaled up with smoothing. Contours come from marching squares. The grid coarsens by 2px (up to twice) if the work per frame averages over 14ms.
- The data plane is centered on `#spot`, an empty layout cell, so CSS decides where the spirals sit. `unit` is about half the spot height.
- Interaction: click or tap on the field adds a point of the selected class (`#clsA` / `#clsB`), at most 40 user points. `#reshuffle` or the R key (while the hero is on screen) reseeds. The cursor lens is off on touch.
- Pauses offscreen (IntersectionObserver) and on hidden tabs. With reduced motion it trains to loss under 0.015 offscreen and paints one still frame.
- The hero heading is `siteData.name`; the line comes from `siteData.hero`. `#lab` holds `.lab-stats` (`#epochVal`, `.spark` with `#sparkPath` and `#sparkDot`, `#lossVal`, `#accVal`) above `.lab-ctl`. `drawSpark()` fills them every 4 frames and on every still paint. Under reduced motion `settle()` trains to a crisp fit (loss under 0.015, 100%) and restarts the weights up to three times if a bad initialization stalls, so the still frame and its numbers are always a finished fit.

## 4. Project demos (`app.js` pjMedia / setupDemos)

- Each project has a `media` object in `data.js`. Types:
  - `video`: `src`, `poster`, `fallback`. It is muted, looped and `playsinline`, its src is set the first time it comes into view, and on error it falls back to the image.
  - `fade`: `frames` crossfade every 4.2s (no project uses it now).
  - `terminal`: `lines` as [kind, text], where kind is `$`, `>` (input, typed out) or `=` (output, shown at once). The whole session is in the markup, so reduced motion shows it complete.
  - `schematic`: SightLine's SVG from `sightline.js`.
  - `image`: `src`.
- An IntersectionObserver (threshold 0.35) calls each figure's `_play(on)`; hidden tabs pause everything. With reduced motion no demo starts.
- Recordings:
  - `assets/projects/next-step/demo.mp4` (160s, about 3 MB, 1280x720) is the demo film from the live Next Step site (`/demo/next-step-demo.mp4`, copied and recompressed Dec 11, 2026; poster is a frame from the Next Step site's `poster.jpg`). Re-copy it if the Next Step site's film changes.
  - `assets/projects/build-your-own-world/demo.mp4` (about 20s, 197 KB) is frames rendered by the game's own code (harness `DemoFrames.java` in a session scratchpad, seed 42, compiled against `~/Desktop/cs61b/sp26-proj5-g139/proj5/src` and `library-sp26`). It walks two BFS legs, then a third leg into an enemy until the game's collision check sets `inBattle`, renders `renderBattleScreen()` on a simulated clock (so its timer and passive damage match the video), types the answer into `currentAnswer`, calls `submitBattleAnswer()` and ends on the world with the enemy gone and score 20. The game's `QuestionBank` shuffles with an unseeded shuffle, so each real game draws a random first question; the harness rerolls the bank until it draws the BFS question. Run: `java core.DemoFrames 42 <outdir> 20 30 6 bfs`, then ffmpeg concat (walk 0.11s, question 1.0s, typing 0.26s per letter, end hold 2.4s).
  - `assets/projects/hindsight/demo.mp4` (16s, 419 KB) is onboarding step 1 of the live app: a demo student picks De Anza College, San Jose State and Data Science B.S. It stops there because the team backend returns 502 on `POST /profiles`. Poster is the frame with the major checked. Re-record to the Credits view once the backend works.
  - `assets/projects/sb79-transit-housing/demo.mp4` (12s, 910 KB) scrolls the public StoryMap (cover with both authors, intro, background, start of Methods), cut before the ArcGIS sign-in modal. The StoryMap is not linked.
  - All four are 1280x800 H.264 with a webp poster and the old still as `fallback`. Re-record if the site, app or game changes.

## 5. About section details

- Greeting: "Hi, I'm Karthik."
- Intro: senior at UC Berkeley studying Data Science, concentrating in Applied Mathematics, proud transfer student, course staff for both CDSS 198 seminars, Fung Fellow building Next Step, into AI/ML.
- The "Currently" list sits in the hero band, not in About.
- Education entries: logo, school, degree ("B.A. in Data Science, Conc. in Applied Mathematics", `--accent-ink`) and a GPA line (`.edu-gpa`: "GPA:" then the value in a `<b>` colored `--accent-ink`) on the left; dates over location (`.edu-when`, 12.5em wide, left-aligned, shared with `.xp-when`) on the right.

## 6. Data model (`siteData`)

- `name`, `short`, `photo`, `resume`
- `contact`: `email`, `github`, `linkedin`
- `hero`: `line` (the hero heading uses the top-level `name`; `og:description` in `index.html` mirrors the line)
- `current`: list for the Currently block
- `greeting`, `intro`: array of paragraphs (may contain `.hl` links or spans; `data-go` links jump to a section)
- `about`: `bio` paragraphs (currently unused), `education` entries, `terms` (courses by term)
- `experience`: groups `[{group, items}]` (Work Experience, Teaching, Leadership); items have `company`, `role`, `dates`, `bullets`, `logoDomain` or `logo`, optional `url`
- `projects`: `title`, `line`, `when` (left empty), `repo`, optional `site`, `hidden`, `media` (see section 4) and an optional `note` (mono line under the card text) (`label`, `summary`, `desk` [{src, alt}], `phone` {src, alt}, `steps` [{title, text}], `note`)
- `sections`: `[id, full tab label, short tab label]` in page order: home, experience, projects, courses

## 7. Components worth knowing

- `.tab` / `.tab.active`: pill links in the bar.
- `.xtabs` / `.xtab` / `.xpanel`: the Experience toggle (`setupExperienceTabs()` in `app.js`). `.xp` rows: `.xp-head` (role=button, aria-expanded) and `.xp-more` (CSS grid-rows open animation).
- `.pj` cards (`.pj-media` image, `.pj-body`; `.pj-plain` when there is no image) and `.lnk` links.
- `.sl-media` (SightLine schematic), `.term-demo` (Scheme terminal), `.lab` (hero controls: `.chip` x2 and `.shuffle`), `.ct-block` contact (`.ct-note` + large `.ct-mail`), `.ct-social` (icon row under it), `.credit` (centered). `.hero-name` runs the `pixrender` and `scanline` keyframes on load.
- `logoBadge()` in `app.js`: local logo (fills the tile), then Google favicon (padded), then lettermark.
- `.rv` elements fade up once on scroll (off with reduced motion).

## 8. Current projects on the site

Visible, in grid order: Next Step (lead, video), Hindsight (video), SightLine (schematic), Movie Genre Classification (chart), SB 79 Transit Housing Analysis (video), Scheme Interpreter (terminal), Build Your Own World (video).
Hidden: California Housing Regression, Ngordnet, Email Spam Classifier, Housing Price & Assessment Bias.

Project repo links use the `-public` naming convention.

## 9. Files and assets

- `Resume.pdf` is the ML resume. Four versions (SWE, ML, DS, PM) live in `resumes/` and are named `Dhana_Karthikeya_Ventrapragada_Resume_...`. LaTeX sources are in `resumes/src`.
- `og.jpg`: 1200 x 630 link-preview image, a capture of the dark Live Training hero (headless Chrome with `--force-prefers-reduced-motion`, so the still frame is fully trained).
- Favicons: the "DK" mark. `favicon.svg` is the source: a 15x15 grid, D and K as 7-row bitmaps downsampled from the real Geist Pixel glyphs, rects with `crispEdges`. Regenerate the others with `rsvg-convert` (32px PNG, and a 180px `apple-touch-icon.png` from a copy with the corner radius removed, since iOS rounds it itself) and Pillow for `favicon.ico` (16, 32, 48). Bump the `?v=` on the four icon links in `index.html` after any change.
- Logos: `assets/logos/*.png`, 160px squares (resized Nov 27; the originals were up to 1.6 MB).
- Project card images: `assets/projects/<slug>/card.webp`, with provenance and accuracy notes in `assets/projects/cards.json`. SightLine has no image by design.
- Next Step screenshots: `assets/projects/next-step/desk-home.webp`, `desk-letter.webp`, `phone-strip.webp` (captured from the live site Nov 27, 2026). Recapture them if the live site changes a lot.

## 10. Keeping things in sync

Any content change must be applied in all four places in one go:
1. Website repo (`data.js`, rebuilt resume PDFs, `resumes/src`)
2. resume-tailor repo (`resumes/*.tex`, `bank/*.json`, `master_doc.md`, README changelog)
3. The Master Doc (Claude Doc "Master Doc: Everything I've Done")
4. Memory
