# Design Resources From Reels

Collected Nov 27–29, 2026 from seven Facebook Reels Karthik shared as research for a portfolio redesign.

**Status:** reels 1–5 were used for the Nov 27 hybrid motion redesign on `design/revamp-hybrid-motion`. What carried over: Supahero / ScrollTide thinking for one cinematic first viewport, the Shaders idea (hand-written WebGL contours, no library), LS Graphics / ContentCore device-mockup energy for the Next Step set piece (CSS device frames with real screenshots), and Footer gallery typographic footers. Grainient-style gradient blobs, 3D icons and heavy template looks were left out on purpose. The black-and-white lock it mentions below is superseded. See `.claude/skills/website-design-decisions/SKILL.md`.

Reel 6 (Nov 28) is a different kind of list: ten coding-agent design skills, not visual sites. Nothing from it has been installed or applied.

Reel 7 (Nov 29) is three UI libraries: iOS app motion references and two copy-paste component libraries. Nothing from it has been applied.

**How this was built:** each reel was downloaded, frames extracted, on-screen overlays and captions transcribed, then URLs verified. For reels 1–5, a resource is listed only if it appeared in the caption, an overlay, or a creator mirror page. Reel 6 names the ten skills in the caption and on screen, but never prints a URL. Those links were resolved from the product names and checked against the official GitHub repos and sites on Nov 28, 2026. Reel 7's caption names nothing (links are gated behind a "UI" comment), so its three libraries were read from the on-screen captions and site UIs while stepping through the video, then the URLs were checked on Nov 29, 2026.

---

## Source reels

| # | Link | Creator | Caption / title |
|---|---|---|---|
| 1 | [facebook.com/reel/4592083897729042](https://www.facebook.com/reel/4592083897729042) | Sergey Lyubavsky | Amazing Websites for UI/UX Designers |
| 2 | [facebook.com/reel/1084579764395526](https://www.facebook.com/reel/1084579764395526) | janm_ux | Must-know sites for UX/UI designers, part 18 |
| 3 | [facebook.com/reel/3679247705565674](https://www.facebook.com/reel/3679247705565674) | Abhay Tiwari | Build this Custom 3D scroll Website for Custom home Business |
| 4 | [facebook.com/reel/1666470368366970](https://www.facebook.com/reel/1666470368366970) | Sergey Lyubavsky | Amazing Websites You Should Know as a Designer |
| 5 | [facebook.com/reel/1131743592842735](https://www.facebook.com/reel/1131743592842735) | Vishnu.ai | 7 websites to make you vibe coded websites premium |
| 6 | [facebook.com/reel/1139659898677218](https://www.facebook.com/reel/1139659898677218) | Griffin Wooldridge | 10 design skills that stop AI websites looking the same |
| 7 | [facebook.com/reel/2357380211763057](https://www.facebook.com/reel/2357380211763057) | Alphenex Informatic LLP | 3 must-have UI libraries every web designer should bookmark |

Creator mirror for reel 5: [vishnuai.in/premium-website-resources](https://www.vishnuai.in/premium-website-resources)

---

## Master list (deduped)

### Inspiration and section libraries

| Resource | URL | From reel(s) | What it is | Portfolio use |
|---|---|---|---|---|
| ScrollTide | https://www.scrolltide.co/ | 5 | Cinematic / scroll-driven templates and AI prompts with source | Hero motion, section prompts, anti-generic layouts |
| Navbar Gallery | https://www.navbar.gallery/ | 5 | Real-product navbar patterns | Top nav / tab treatment references |
| Footer | https://www.footer.design/ | 5 | Curated footer gallery (incl. typographic) | Closing / contact block ideas |
| CTA Gallery | https://cta.gallery/ | 5 | Call-to-action patterns | Resume / contact CTAs |
| Supahero | https://supahero.io/ | 4, 5 | Hero section library (now part of ScreensDesign) | First-viewport composition |
| ScreensDesign | https://screensdesign.com/ | 4 (via Supahero banner) | Parent UX / app-flow library behind Supahero | Broader app UI pattern research |
| Altitude 101 | https://altitude101.com/ | 4 (intro monitor only) | Immersive 3D / WebGL studio site | Mood for motion-heavy first viewport |
| Aardvark Book Club | https://aardvarkbookclub.com/ | 1 (intro monitor only) | Editorial bookstore site shown as ambient desktop | Mood for bold type + card grid |
| Refero Styles | https://styles.refero.design/ | 5 | Product design systems as DESIGN.md (colors, type, spacing, components) | Steal a coherent style system for Cursor / Claude |
| Mobbin (also shown via Navbar Gallery UI) | https://mobbin.com/ | 5 | Real app / web UI screens and flows | Pattern research for lists, cards, nav |
| 60fps | https://60fps.design/ | 7 | Real iOS, web and Apple Watch interactions from top apps, recorded and broken down frame by frame (also has an MCP server) | Motion references for the hero and project demos. Look only, nothing to install. |

### Component libraries

Copy-paste UI elements. Both are React and Tailwind or CSS oriented, and this site is plain HTML, CSS and JS with no build step, so they are reference or one-off CSS ports, not dependencies.

| Resource | URL | From reel(s) | What it is | Portfolio use |
|---|---|---|---|---|
| Uiverse | https://uiverse.io/ | 7 | Community UI elements (buttons, checkboxes, toggles, loaders, inputs, cards, forms, tooltips) in CSS or Tailwind, MIT, with a "Get code" copy button. Reel shows the Buttons page and Toggles. | Plain CSS snippets drop into `styles.css` with no framework. Check each element's credit and keep the Forest palette. |
| Watermelon UI | https://ui.watermelon.sh/ | 7 | Animated shadcn-style component library installed with the shadcn CLI. Reel calls it 1,000+ components and 500+ animated elements (reel's figures, not checked). Mirrored on 21st.dev. | Needs React and Tailwind, which this site does not use. Reference for motion ideas only. |

### Type, color, motion, icons

| Resource | URL | From reel(s) | What it is | Portfolio use |
|---|---|---|---|---|
| Free Faces | https://www.freefaces.gallery/ | 4 | Curated free display / serif / mono / cursive typefaces | Alternative or secondary display type (would need a deliberate decision vs Newsreader-only) |
| Grainient | https://grainient.supply/ | 4 | Grainy / mesh / animated gradients + shader tool | Atmosphere behind a hero (conflicts with pure flat B/W unless used very subtly) |
| Its Hover | https://www.itshover.com/ | 2 | Animated React icons (Motion), open source | Contact / social icons with intentional hover motion |
| 3D Icons | https://3dicons.co/ | 5 | Free / premium open 3D icon renders (CC0 for free set) | Accent graphics (easy to look trendy; use sparingly) |
| Prompt Motion | https://prompt-motion.com/ | 2 | Opus-oriented UI motion prompts and demos | Motion briefs for Cursor / Claude Code |
| Shaders | https://shaders.com/ | 1 | WebGPU shader component library (React / Vue / Svelte / Solid) + Pro editor | Animated backgrounds / overlays |

### Mockups and presentation

| Resource | URL | From reel(s) | What it is | Portfolio use |
|---|---|---|---|---|
| LS Graphics | https://ls.graphics/ | 1 | High-end device / print / apparel mockups (online + Figma) | Project presentation stills and clips |
| ContentCore | https://contentcore.xyz/ | 1 | Browser 3D mockups and motion templates | Animated project / resume presentation |

### Agent design skills

SKILL.md packs for a coding agent. Reel 6 names them and shows what each does. It does not print URLs. Links are the official repos, checked Nov 28, 2026. Several of these redesign a page from their own system. They are inventory, not a decision to install them on this site.

| Resource | URL | From reel(s) | What it is | Portfolio use |
|---|---|---|---|---|
| UIZZE | https://github.com/uizze/uizze | 6 | Design skills plus an MCP for real app screens, fonts, and icons. Site: https://uizze.com | Product-UI references. Weak fit for this editorial portfolio. |
| Impeccable | https://github.com/pbakaus/impeccable | 6 | Named commands (`critique`, `distill`, `polish`, `audit`) and a slop detector. Docs: https://impeccable.style | Review pass that can keep the locked look. |
| Taste Skill | https://github.com/Leonxlnx/taste-skill | 6 | Art direction, layout, and type for a company site, then a browser check. Site: https://tasteskill.dev | Would replace the locked system. |
| Emil Kowalski's skills | https://github.com/emilkowalski/skills | 6 | Motion and interaction skills. The voiceover points at the design-engineering skill (`emil-design-eng`). Index: https://aiforui.dev/skills | Only if motion stays in the hero and the Next Step set piece. |
| Vercel Web Design Guidelines | https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines | 6 | Checklist review for accessibility, performance, and usability. Rules: https://github.com/vercel-labs/web-interface-guidelines and https://vercel.com/design/guidelines | Audit only. It does not restyle. |
| Anthropic frontend-design | https://github.com/anthropics/skills/tree/main/skills/frontend-design | 6 | Short instructions that push a distinctive visual direction instead of a template. | Fights the locked palette and type if used to redesign. |
| Hallmark | https://github.com/Nutlope/hallmark | 6 | Deals design themes, then lints the page in a browser for common AI patterns. Site: https://www.usehallmark.com/ | Would restyle the site. |
| Make Interfaces Feel Better | https://github.com/jakubkrehel/make-interfaces-feel-better | 6 | Small craft rules: optical alignment, shadows, button feedback. Essay: https://jakub.kr/writing/details-that-make-interfaces-feel-better | Compatible polish. Does not change the system. |
| UI UX Pro Max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 6 | Searchable palettes, font pairings, and design systems. Site: https://www.uupm.cc/ | Would pick a new system. |
| Stageshow | https://github.com/benjitaylor/skills/tree/main/stageshow | 6 | Faux product UI and cursor demos for marketing pages. | This site uses real screenshots. |

---

## Per-reel notes

### 1. Sergey Lyubavsky — Amazing Websites for UI/UX Designers

On-screen numbered list:

1. **shaders.com** — “The component library for creative WebGPU effects in the browser”
2. **ls.graphics** — “High-end mockups for serious design work”
3. **ContentCore.xyz** — “3D Mockups and 3D Motion Templates”

Opening frame also shows **Aardvark Book Club** (`aardvarkbookclub.com`, “Our Sept books”) as ambient desktop mood, not a numbered pick.

### 2. janm_ux — Must-know sites, part 18

Caption (verbatim structure):

1. **Prompt Motion** — collection of Opus 5.5 animations with prompts → https://prompt-motion.com/
2. **itshover** — smooth animated icons for any UI → https://www.itshover.com/
3. **UI Live** — swipe through designs and export to Figma → https://ui.live/ (Figma shown as paste destination in later frames)

### 3. Abhay Tiwari — Custom 3D scroll home-business site

No public tool list. Caption asks to comment “CUSTOM” for prompt and workflow, then DM for paid builds. On-screen disclaimer: **Alder & Stone** is a fictional demo brand; concept credited to **Legacy Land**. No Framer / Three.js / Claude / Cursor branding appears in the frames. Build stack stays behind the gated comment.

**Design ideas visible on screen (useful even without the prompt):**

- Full-bleed cinematic photography as the first viewport
- Minimal transparent nav over the photo (The Build, Exterior Studio, Inside, Estimate)
- Elegant serif headlines + short supporting copy
- Glass / frosted Exterior Studio panel with material swatches (e.g. Harbor White)
- Before/after compare and build estimator moments
- Interactive “try it before we build it” feel rather than a static gallery

Treat this as **mood and interaction reference**, not a bookmarkable library.

### 4. Sergey Lyubavsky — Amazing Websites You Should Know as a Designer

Shown on screen:

1. **Grainient.supply** — mesh / blurry gradients collections (Hero Gradients, Shadeshifter, etc.)
2. **Freefaces.gallery** — free typefaces (Display tab: Façade, Oi, Getai Grotesk, Memoir, Ouroboros, LCT Mogi, …)
3. **Supahero.io** — hero section examples (banner: now part of [ScreensDesign](https://screensdesign.com/))

Intro monitor (before the numbered list) shows **Altitude 101** (`altitude101.com` / altitude.101) — immersive 3D rings, not labeled as a list item. Browser tabs in the recording also show Free Faces + Supahero open together.

### 5. Vishnu.ai — 7 websites for premium vibe-coded sites

Confirmed against his own page:

1. **ScrollTide** — https://www.scrolltide.co/
2. **Navbar Gallery** — https://www.navbar.gallery/
3. **Footer** — https://www.footer.design/
4. **CTA Gallery** — https://cta.gallery/
5. **Refero Styles** — https://styles.refero.design/
6. **Supahero** — https://supahero.io/
7. **3D Icons** — https://3dicons.co/

His usage tip: pick one reference per section (hero, navbar, CTA, footer), screenshot into Cursor / Claude / v0, and mix sections rather than cloning one whole template.

### 6. Griffin Wooldridge — 10 design skills that stop AI websites looking the same

Posted Nov 22, 2026. Caption (verbatim):

> Comment "SKILLS" and I'll send you links to all 10 👇
>
> If your AI-built websites all look the same, give your coding agent one of these design skills:
>
> UIZZE, Impeccable, Taste Skill, Emil Kowalski's skills, Vercel's web design guidelines, Anthropic's frontend-design, Hallmark, Make Interfaces Feel Better, UI UX Pro Max and Stageshow.
>
> Pick the one that fixes your current problem, then run the same prompt before and after.
>
> Follow @griffinwooldridge1 for more AI tools like this
>
> #ClaudeCode #AIdesign #UIdesign #webdesign #designskills

On-screen order matches the caption. Spoken lines, from the burned-in captions:

1. **UIZZE** brings real interface references into the workflow.
2. **Impeccable** gives commands to critique, simplify, and polish. Frames show `/distill` and `/polish`.
3. **Taste Skill** guides art direction, layout, and typography.
4. **Emil Kowalski** is framed as a design-engineering skill focused on motion and interaction details.
5. **web-design-guidelines** (Vercel) checks accessibility, performance, and usability.
6. **frontend-design** (Anthropic) is called the front-end design skill that sets a distinctive visual direction.
7. **Hallmark** combines design themes with browser checks for common AI design patterns.
8. **make-interfaces-feel-better** handles optical alignment, shadows, and button feedback.
9. **UI UX Pro Max** recommends palettes, font pairings, and design systems.
10. **Stageshow** builds the small animated product demos used on landing pages.

Closing line on screen: pick the one that solves the current problem, then compare the same prompt before and after. Comment "SKILLS" for the links. No URLs appear in the video.

### 7. Alphenex Informatic LLP — 3 must-have UI libraries

Caption: "Your UI designs are about to level up", three libraries "from billion-dollar mobile app inspiration to 1,000+ premium components and 500+ animated elements". Comment "UI" for links (not public). Posted by an agency page, so it is a promo reel with no URLs on screen. 49 seconds, 46K views when read.

On-screen order, from the burned-in captions:

1. **60fps** (shown as "Billion-dollar companies", "Mobile app screens", "Real interfaces", "60fps", "Apple Watch UI", "All in one place"): a gallery of recorded app interactions. → https://60fps.design/
2. **Uiverse** (the "Buttons", "Toggles", "Grab the code" captions, sidebar with All, Buttons, Checkboxes, Toggle switches, Cards, Loaders, Inputs, Radio buttons, Forms, Patterns, Tooltips): open-source UI elements. → https://uiverse.io/
3. **Watermelon UI** (the "1,000+ UI components", "500+ animated" and "Pick what you need" captions, docs page with an Installation section and an Animated component list): shadcn CLI components. → https://ui.watermelon.sh/

The opening and closing shot is a monitor showing a yellow "Buttermax" site, not a pick.

---

## Fit check against current site rules

Standing rules that these resources will bump into if used blindly:

- Black / white / gray only, no accent color
- Newsreader as the only font
- No cream / warm paper, no purple, no “AI template” cards
- Keep photo rail + always-visible tabs
- Short and impact-first, not a resume dump
- Nothing that looks AI-generated

Highest-leverage, lower-conflict uses for *this* portfolio:

1. **Refero Styles / Supahero / Navbar Gallery / Footer / CTA Gallery** — structure and section craft without forcing color or 3D chrome
2. **Its Hover** — restrained icon motion on the rail contacts
3. **Prompt Motion / ScrollTide** — motion briefs only if we keep them subtle
4. **Free Faces** — only if we reopen the single-font decision
5. **Grainient / Shaders / 3D Icons / heavy mockup sites** — strongest “premium reel” look, also easiest to break the current identity

---

## Suggested next steps

1. Karthik picks which buckets are in scope: layout/structure only, type, motion, or full visual overhaul.
2. Browse Supahero + Navbar Gallery + Refero Styles for 3–5 portfolio references that still feel black-and-white and editorial.
3. If a new direction is locked, update `website-design-decisions` and `website-rules` in the same change (and this note’s status).
4. Only then change `styles.css` / `index.html` / `app.js`.

---

## Not included (on purpose)

- Guessed “usual” inspo sites that never appeared in these six reels (Awwwards, Godly, Land-book, etc.)
- Abhay’s private “CUSTOM” prompt (not publicly listed)
- Frame dumps and downloaded MP4s (working files under `/tmp`, not kept in the repo)
