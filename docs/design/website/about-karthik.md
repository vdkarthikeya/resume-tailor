---
name: about-karthik
description: Background on Karthik (education, roles, projects, accuracy limits) distilled from his Master Doc. Use before writing or editing any site content about him, so facts, wording and claims stay accurate.
---

# About Karthik

Short context so site content stays accurate. The full record is his Master Doc, which is NOT stored in this repo (see "Full detail").

## Who

- Dhana Karthikeya Ventrapragada, goes by Karthik. Senior at UC Berkeley, B.A. in Data Science, concentration in Applied Mathematics (Berkeley's official term: Applied Mathematics and Modeling domain emphasis). It is one major with a concentration, never "Data Science and Applied Mathematics". GPA 3.85. Expected graduation Dec 2027.
- Transferred in Fall 2025 from De Anza College (A.S. in Mathematics and Computer Science, GPA 3.92, Sep 2023 - Jun 2025). From Vijayawada, India.
- Fung Fellow. Berkeley email: vdkarthikeya@berkeley.edu.

## Experience (newest first)

| Role | Dates | One line |
|---|---|---|
| Fung Fellow, Health + Innovation (mentored by The After Collective) | Aug 2026 - present | Interviewed wildfire survivors, led sessions, built Next Step prototype, DRI of the week, documentation owner |
| CDSS 198 Undergraduate Course Staff (Transfer Seminar tutor, Careers seminar reader) | Aug 2026 - present | Supports transfer students about 6 hrs/week: exam reviews and practice worksheets for CS and DS classes |
| CDSS Dean's Cabinet, Transfer Representative | Sep 2026 - present | Member of the cabinet. One line only, nothing shipped yet |
| CSM Junior Mentor, CS 88 / DATA C88C | Sep 2026 - present | Weekly Transfer Affinity section |
| IDX Exchange, Data Science Intern | Jun - Aug 2026 | California home-price model (XGBoost), median error 8.64%, R2 0.88 on dollar price, fixed a data leakage bug |
| Guang Labs, Engineering Intern | May - Aug 2026 | Gemini video/image classification API with retry on uncertain results (86 tests) and in-app notification bell. Both merged |
| Open Projects board, Director of SWE (Education Department) | Jan - May 2027 | Offer accepted Dec 9, 2026 |
| DATA C8 Undergraduate Course Staff (UCS1) | Jan - May 2027 | Accepted Dec 4, ERSO hired email Dec 11, 2026, 8 hrs/week |
| CS 61A Undergraduate Course Staff | Jun - Aug 2026 | Taught 4 weekly exam-prep sections, office hours, helped write exams |
| De Anza roles | 2023 - 2025 | Boundary.0 (helped launch), Mentors at De Anza, DASG, ISA, Kirsch Center |

## Projects

- **SightLine** (Open Projects, ML team, Fall 2026): CLIP embedding stage and a clip-scoring pipeline for a smart-glasses daily recap app. Both PRs are merged to main (#15 scoring MVP and #16 CLIP embeddings, merged Nov 14, 2026). The app itself is still being built.
- **Next Step** (Fung, final presentation Dec 8, 2026: 8-minute pitch with live demo; judges gave the team one of 3 honorable mentions, praising slide and website design; Karthik designed both the site and the slides; the Next Step site now covers every exchange with the insurer, not only letters): free site that helps California wildfire survivors write one clear letter to their insurer. Grounded chat on a hosted model, letters in English, Spanish, Chinese.
- **Movie Genre Classification**: multi-label genres from plot text, 42K+ films. The notebook's best Macro F1 is 0.647 (Micro 0.672, e5-large, cutoff 3000, threshold 0.28). The public GitHub README, the ML resume, the Master Doc and the hosted PDFs now match the notebook (Macro 0.6473 and Micro 0.6715, so the resume says 0.65; fixed Dec 11, 2026). Never write 0.66 or 0.68, and never state a genre count (the notebook keeps 10 genres at the 3,000 cutoff, older notes said 14). The site states no F1 number.
- **SB 79 Transit Housing Analysis**: GIS analysis of where Los Angeles can build denser housing near transit. Co-authored with Salvador Regla (StoryMap byline). The fire-hazard and displacement overlays were added by the co-analyst, so the site frames those checks as team work ("we").
- **Build Your Own World**: Java dungeon game with BFS pathfinding and quiz battles.
- **Hindsight** (Cal Hacks 13.0): transfer planner. Karthik co-designed it, did not write the code.
- **Resume Tailor**: personal tool that tailors his resume to a job.
- Others (hidden on the site): Housing Price & Assessment Bias, Email Spam Classifier, California Housing, Ngordnet, Scheme Interpreter.

## Claims that must stay accurate

- Say "merged" for Guang Labs work, never "shipped to production".
- Guang Labs: "Gemini-based classification service," not "LLM classifier." IDX: preprocessing and modeling pipeline, not "end-to-end ML."
- Boundary.0: helped launch, not cofounder. Dean's Cabinet: represents CDSS majors as a whole.
- CS 61A: "taught" 4 weekly sections. 200+ students is class size, not his caseload. Do not mention Gradescope autograders.
- Next Step AI is a hosted model, never "trained" or "ML model." It is a student prototype, no outcomes claimed. Say mentorship from The After Collective, not "built for" them.
- Hindsight: "co-designed." SightLine: "built" and "merged" for the CLIP embedding stage and the scoring pipeline, "building" only for the app as a whole. SB 79: "with a co-author", never solo work.
- No course codes in prose, full course names only.
- Scheme Interpreter: no tail-call optimization claim. The code's `optimize_tail_calls` is still the course stub, and `let` and `cond` bodies are unfilled. Lexical scoping, closures and recursion work.
- SB 79: no zoning-feature count on the site. The site said 6,413 while the StoryMap captions say 6,528 and 6,493. The StoryMap's maps are sign-in gated, so do not link it until sharing is set to Public.
- SightLine: no "In progress" tag. Say the two stages are "built" and "merged to main", never "PR opened" or "not merged" (stale since Nov 14, 2026), and never "shipped" or "deployed".

## Where the Master Doc is wrong for the website

The Master Doc is written for resumes and is broader than the site. For website work, the rules in the website-rules skill win. In particular:

- Do not add the CS 61A midterm failure story or interview stories.
- Do not add multimodal AI or reinforcement learning interests, or ML engineer and ML research goals.
- Keep the site short and impact-first. Do not copy resume bullets or the Master Doc's accuracy notes onto the site.

## Full detail

- Local copy: `../resume-tailor/master_doc.md` (last synced Nov 21, 2026). Read it only when a task needs facts not listed above.
- Live version: the Claude Doc "Master Doc: Everything I've Done". If the two differ, the Claude Doc is newer.
- The Master Doc contains private notes (interview stories, job postings, accuracy flags). Never copy it into this repo. The repo is public on GitHub Pages.

## Keeping this current

When roles, projects or accuracy rules change in the Master Doc, update this skill in the same change.

## Status claims go stale (check before writing)

- Statuses like merged, open, live, deployed, done and in progress are perishable. Before writing or repeating one in any file, check the source: `gh pr list --repo <owner/repo> --author vdkarthikeya --state all` for PRs, the live URL for deploys, Linear for tickets. Do not copy a status from an older note.
- When a status changes, fix it in every place in the same pass: this skill, the website-rules skill, `data.js`, `assets/projects/cards.json`, `notes/feedback.md`, and in resume-tailor the Master Doc, README and the `docs/design/website` copies.
- Never write "PR opened" or "not merged" for SightLine. PR #15 and #16 were merged on Nov 14, 2026. The Master Doc recorded this on Nov 29 but this skill was not updated, so the old claim lived on for weeks.
- Accuracy numbers need their caveat with them. The SightLine scoring results (Spearman 0.893, top-10 recall 9 of 10) come from 3 videos with ratings drafted from contact sheets, so they are indicative only and are not published anywhere until ground-truth footage exists.
