---
name: website-rules
description: Standing rules for the portfolio site: formatting, banned elements, ordering, writing style, accuracy and process. Use before writing or editing any site copy or content.
---

# Website Rules

Site: vdkarthikeya.github.io
Last updated: Nov 28, 2026 (round 7)
These are standing rules. Apply them to every edit without being asked.

## 1. Look and feel

Full reasoning and values live in the website-design-decisions skill. These are the standing rules.

- Motion lives in the background layer. No frames, borders or boxes around an animation; it bleeds to the edges and fades into the page. Under the field sit only one line of live training numbers and the hero's controls (class chips and a reshuffle icon), with no caption. Moving things on the page: the hero field, and project demos that play only while their card is in view. No pinned scroll set pieces, no scroll-jacking.
- Palette: Forest. Near-black green and cool green-gray, wall green `--accent` for buttons, and one brighter mint `--hot` for highlights (boundary, bullets, progress, focus). No other accent hue, no orange, no purple or blue neon, no gradient washes, no cream or warm paper. Light and dark modes, dark by default.
- One font family, everywhere: Geist Pixel for everything (name, nav, buttons, Currently, headings, companies, dates, labels, project titles, courses, contact, credit), Geist Sans only for paragraphs (hero line, intro, role lines, bullets, project lines), Geist Mono only inside the Scheme terminal demo. Font synthesis is off, so Pixel is always its single weight. No other families.
- The hero is split: identity (name, line, buttons, Currently) on the left, the live math on the right as background, with two right-aligned rows at the bottom right of the field: a stats line (Epoch, Loss with a small loss sparkline, Accuracy, all live from the real network) and under it the Class A / Class B chips and a reshuffle icon. No caption sentence. On load the name renders in top to bottom in stepped pixel bands with a thin mint scanline, then the line, buttons, Currently and the chips fade up; reduced motion shows everything at once. The math must stay real and explainable: a small neural network learning a decision boundary between two spirals, trained live. Project demos are real only: a screen recording of the real thing, real screenshots, real program output or a schematic of the real mechanism. Never a mocked screen.
- Never place text at random spots on the screen. Every word sits in the main reading column or an aligned row. No floating stats, corner captions, gutter numbers or decorative labels.
- Every animation has a reduced-motion fallback. Nothing may overflow horizontally at 375px.
- Text contrast passes WCAG AA in both modes. Accent-colored small text uses the darker accent-text variable.
- Nothing that looks AI-generated: no em dashes, no Claude-default fonts, no cream paper, no template cards, no glassmorphism, no emoji, no 3D icon packs, no custom cursor, no marquee.
- Tabs are always visible together in the sticky bar (short labels on narrow screens). No hamburger, no drawer.
- The profile photo stays in full color.

## 2. Text formatting

- Tabs and headings in title case, not all caps (About, not ABOUT).
- No taglines or subtitles under headings. At most one line under the section tabs.
- No em dashes anywhere. Dates use a dash instead of "to" (May 2026 - Aug 2026).
- Dates (and locations) are soft gray everywhere. Experience positions (the role line under each company) and Education degrees are `--accent-ink` green. A hovered company link keeps its color and gets a mint underline. Otherwise green and mint are for accents only (primary button, bullets, underlines, highlights in demos, and the GPA value in `--accent-ink`), never for body text. Small accent text uses `--accent-ink`; `--hot` is never text in light mode.
- Every name-like label uses the same Geist Pixel as the rest of the UI. Emphasis comes from size, never from a second family.
- Write "DS classes", never "data science classes".
- The degree is Data Science with a concentration (Conc.) in Applied Mathematics. Never "Data Science and Applied Mathematics" (it is not a double major). Use "Conc." only where space is tight, like the Education row.
- Courses use full names. No course codes in prose.

## 3. Things that must not appear

- "Current" tags
- "In progress" tags on Projects or Courses
- "Show all details" button
- GPA blocks on the Courses page (keep courses and GPA, but not as separate blocks)
- Dates on projects
- Stat numbers on every line
- Data 8 spotlighted in the bio or narrative (listing DATA C8 on Courses is fine)
- An explanation of why he loves data science
- A Skills section
- Multimodal AI and reinforcement learning as interests, and ML engineer or ML research as goals (add only when there is work to back it up)
- The CS 61A midterm failure story
- "Built with Claude" (Claude may still appear in a tools line)
- Past club roles that are not current, on resumes (the website keeps them under Leadership)

## 4. Ordering and structure

- Entries newest first on every page.
- Experience is one section with a category toggle (big dimmed Geist Pixel labels: Work Experience | Teaching | Leadership, "Work" on phones, no counts). One group shows at a time; rows expand for bullets. Newest first inside each group.
- Fung Fellowship and Kirsch Center sit under Work Experience. Course staff, CSM and Mentors at De Anza sit under Teaching. Dean's Cabinet and clubs sit under Leadership.
- Experience rows show job titles and companies without opening anything. A toggle on the right reveals bullets.
- Keep courses and GPA. Education rows show the degree in `--accent-ink` green and "GPA: 3.85 / 4.00" as a small line under it (value also green), and the dates over the location in one fixed-width, left-aligned date column (the same column as the Experience dates). Courses sit in term columns; every grade starts at the same x in one grade column, so A and A- line up.
- End the page with Contact, with no box: a small "Reach out to me at" line, then the email as one large Geist Pixel line in `--accent-ink` (smaller than the section heading, one line with its arrow at 375). Under it, a row of two icon buttons (LinkedIn, then GitHub), the same buttons as the hero. Nothing else. Then a centered credit line "(c) year + full name" under a full-width thin rule. No Back to top.
- Hero links: Resume (ML resume PDF), Email, GitHub, LinkedIn. The sticky bar has only the four tabs and the theme toggle (no Resume). Over the hero the bar is a soft translucent frost that fades out at its bottom edge, so the field shows through. It turns solid with a hairline after the hero. Bar text must stay AA over the brightest part of the field.
- All projects live in one card grid. Next Step leads across both columns. Cards with a real demo play it muted and looped only while in view; reduced motion shows a still. Card copy follows the same accuracy rules as any project line.
- Projects: one or two lines each, project name plus a repo link. Descriptions are full sentences with one or two technical terms. No event or program name in the description (no Cal Hacks mention for Hindsight).

## 5. Writing style

- Plain, direct, short declarative sentences. Student-natural tone.
- No AI-sounding openers, pivots or softening phrases.
- Home intro says what he is doing now: on course staff for two courses, Fung Fellow, building deep expertise in data science and machine learning, helps transfer students.
- Experience bullets (especially internships) are fuller than before. Use professional action verbs (Engineered, Developed, Implemented, Designed). Give enough context for anyone to understand. Use numbers only where they add to the point.
- Teaching and Leadership bullets stay short.
- Layman-friendly wording, not overly simple or chatty.
- Refer to roles as "CDSS 198: Transfer Seminar" and "CDSS 198: Career Seminar". Say "undergraduate course staff" in the bio. Do not highlight Reader or Tutor labels in the intro.

## 6. Accuracy rules (defensibility standard)

Nothing goes on the site unless Karthik can explain it in detail in a live conversation.

- Never overclaim. Guang Labs is "building a Gemini-based classification service," not "an LLM classifier." IDX is a preprocessing and modeling pipeline, not "end-to-end ML."
- Boundary.0: he helped launch it. Not a cofounder.
- CDSS Dean's Cabinet: started Sep 2026. His seat represents CDSS majors as a whole, not only data science.
- CS 61A: he taught 4 weekly exam-prep sections ("taught", not "ran"). Also held office hours, helped write exam questions, led final review. Keep it to one simple line. Do not stress "Berkeley's intro CS course" or Gradescope autograders. "200+ students" is class size, not his caseload.
- Hindsight: he co-designed it and did not write the code. Do not link the live app while its profile save fails.
- SB 79: co-authored with one co-analyst. The fire-hazard and displacement checks are team work, written as "we".
- All other projects: he did all the work himself.
- Guang Labs dates are May 2026 - Aug 2026. Do not question them.
- Next Step: framed as helping California wildfire survivors deal with the aftermath of a disaster. Letter writing is one feature. Its website line stays on tools and technicals, no mentorship sentence.
- He is a senior at UC Berkeley.

## 7. Process rules

- Update the repo directly. Do not hand over find-and-replace blocks.
- Every change goes to the website repo, the resume-tailor repo, the Master Doc and memory in one pass.
- A stated rule should be enforced in code and a test where possible, not only written down.
- Check all four places before saying a change is done.
- Resume PDFs in the site repo are named starting `Dhana_Karthikeya_Ventrapragada_Resume_` (not "Karthik").
- Profile photo file must match case exactly: `profile.JPG`.
