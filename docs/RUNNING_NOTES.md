# Running Notes — Resume Tailor

Running log of what we do in each **Cursor / Claude Code** session on this repo (same idea as the website and Fung Fellowship agent projects). **Newest entry at the top.**

Required by [`CLAUDE.md`](../CLAUDE.md): read at session start; when the user says **wrap up**, append via [session-log](../.claude/skills/session-log/SKILL.md).

---

## 2026-12-12 (Spring 2027 dates, Glue Award)

### Done
- "Incoming Spring 2027" is now "Spring 2027" on all four resumes and on the site (DATA C8, Open Projects director). Hosted PDFs rebuilt.
- Glue award name confirmed from the certificate and added to the ML resume, the SightLine card and `master_doc.md`. Merged and pushed both repos at the user's request.

## 2026-12-11 (later: README screenshots, Macro F1 fix, tracker test isolation)

### Context
- Asked from the website project to add images to the GitHub repos, then to fix the Movie Genre number on the resume and to check whether tests had written to the real tracker.

### Done
- README now shows the new tool look in dark and light (headless Chrome at 2x against a dry run on a made-up posting); old-look screenshots 01 to 05 deleted. The queue panel is hidden in the capture because it held a real application.
- Movie Genre bullet changed from "0.66 Macro F1 on 14 genres" to "0.65 Macro F1" in `resumes/ml.tex`, the draft, `bank/projects.json`, `master_doc.md` and the site's `resume_ml.tex`. Evidence: the notebook's saved chart (Macro 0.6473, Micro 0.6715) and its cutoff cell (10 genres). Hosted ML PDF and `Resume.pdf` rebuilt, one page. `sync_check.py --site` OK.
- Found that three pytest runs (and mine at 4:10pm) had added 21 fake Acme and Coinbase rows to the real Google sheet and PDFs to the Drive folder. Cleared sheet rows 95 to 115. Added `tests/conftest.py` (hides the real webhook from every test) and `test_tests_cannot_reach_the_real_tracker`. 80 tests pass. Commit `181fe69`. Pushed all local commits, including the UI restyle ones.

### Decisions
- Public numbers follow the notebook, not the class deck. Never write 0.66 or 0.68, never state a genre count.
- Mistake to avoid: I ran the full test suite before reading the "never run pytest while `tracker_config.json` exists" decision in the entry below. Read this log at session start.

### Open
- Delete the Acme PDFs in the Drive resume folder by hand (the connector cannot trash them). Rotate the tracker token.
- The live Claude Doc Master Doc still says 0.66 and 0.68.
- `tests/fixtures` still contain 0.66 (sample resumes for parser tests).
- Glue award exact name, PM option in the dropdown, a real AI tailoring run with the new UI, and the 409 console error on load are still open from the earlier entry.

## 2026-12-11 (Tool UI restyle, design rules copied in)

### Context
- User checked that the Dec 11 resume and website updates (Fung finish, DATA C8, Open Projects board, glue award) were reflected, then asked for a better tool UI using the design decisions from `vdkarthikeya.github.io` and `fung-fellowship`, and said they will use the tool for job applications next.

### Done
- Checked state: both repos in sync (`sync_check.py` repo and `--site`), resume commits `e25dfc1`, `e6b9d3e`, `621838e`, `71fe73d`; website commits are local and unpushed.
- Copied every rule and design doc into [`docs/design/`](design/README.md) (`website/` and `fung-next-step/`) and added the `ui-rules` skill and a `CLAUDE.md` row so the rules never have to be repeated.
- Restyled `static/index.html` (CSS and a few copy lines only): flat surfaces, no glass or gradients or corner marks, Outfit for headings and DM Sans for reading text, title case headings. Removed the tagline, the long empty-state sentence ("No resume yet.") and the hint under the Tailor button. Went through Forest and Geist, amber, and violet before settling on classic black and white.
- Tests: 79 passed and sync check OK, run in a copy of the repo without `tracker_config.json` so nothing posted to the real tracker. A dry-run tailor worked in the browser.
- Committed `9b2efc5`, `f2bbea4`, `0fd5118`, `4d4cc2c`, plus the pending SightLine "PRs #15 and #16 merged" corrections in `README.md`, `master_doc.md` and `docs/design/website/about-karthik.md`.

### Decisions
- The tool's palette (classic black and white) and fonts (Outfit, DM Sans) deliberately differ from the site's Forest and Geist. Every other rule in `docs/design/website/website-rules.md` still applies, including no filler copy.
- Never run `pytest` in this folder while `tracker_config.json` exists; use a copy without it.

### Open
- Rotate the tracker token (printed in an earlier chat); delete the 7 test PDFs in Drive; fix the tests so they cannot post to the real tracker.
- Push both repos (resume-tailor and the website); website has several unpushed commits.
- Glue award exact name is still `[MISSING]`. PM option is still in the base resume dropdown (retire PM is unfinished). Untracked `.agents/` and `AGENTS.md` left alone.
- Not tested: a real AI tailoring run and the live tracker or Sheet connection with the new UI. The browser showed one 409 console error on load, not investigated.

---

## 2026-11-29 (Second reel added to the QA gate)

### Context
- User asked to extract https://www.facebook.com/reel/3401630253350773 (Jai Arora Vuyyuru, 3 prompts + bonus) and use it as a standing guideline when drafting resumes.

### Done
- `RESUME_RULES.md`: added baseline recruiter score, top-five keywords, red flags, ATS/200-resume skip test, rule 11, and a Reel reference section.
- `resume-qa` skill and `CLAUDE.md` now trigger on drafting resumes too.

### Decisions
- Merge into the existing 4 steps; honesty rules override the reel. Bulk LinkedIn auto-apply not adopted.

### Fact corrections (later the same day)
- User corrected: Open Projects is a club and SightLine a project in it; Fung work is a 3-student team partnered with The After Collective; Movie Genre was a 5-student DeCal project. Root cause: wrong or stale lines and rules in `master_doc.md` and `tailor.py`.
- Fixed `master_doc.md`, `tailor.py` rule 5, bank, ml/swe/pm bases, RESUME_RULES rule 12, website files (local). ML base now has a Fung entry instead of the Next Step project. New draft: `drafts/Karthikeya_ML_Resume.pdf`.
- SightLine PRs #15 and #16 are merged. "Four model types" (IDX) is true: includes Decision Tree.
- WARNING: `pytest` in this folder posts to the real tracker (tests patch `google_ready`, but `log_application` uses `webhook_cfg`). Two runs added 7 fake rows (6 Acme, 1 Coinbase, 2026-11-29 18-53 to 18-54). Run tests in a copy without `tracker_config.json` until fixed.

### Later: draft promoted to ML base and website
- `drafts/Karthikeya_ML_Resume.tex` copied over `resumes/ml.tex` (old base backed up in the session scratchpad only). Same files copied to the website as `resumes/src/resume_ml.tex`, `resumes/Dhana_..._Resume_ML.pdf`, and `Resume.pdf`. `sync_check.py` passes for repo and `--site`. Website changes are local and not pushed.
- The 7 fake tracker rows were cleared (A95:C101). The 7 test PDFs remain in Drive (Drive refuses to trash them).

### Open
- Delete the 7 test PDFs in Drive; fix the tests; rotate the tracker token (it was printed in the chat).
- Public `sightline-ml-public` README says "nothing to show"; replace it or drop the link. DRI week count unsettled.
- Uncommitted. `AGENTS.md` / `.agents/` (untracked Codex copies) not changed.

---

## 2026-11-27 (Resume QA gate, CLAUDE.md, session log)

### Context
- User watched a Facebook reel (Sabrina Ramonov 4-prompt chain); getting rejected a lot; wants a hard QA gate for every resume tweak.
- Also: sync Master Doc + website on content changes; boil down to SWE + ML/DS (drop PM); always-on `CLAUDE.md` for Cursor and Claude Code; keep a per-session running log like the other agent projects.

### Done
- [`RESUME_RULES.md`](../RESUME_RULES.md) — 4-step gate + honesty rules + Master Doc/website handoff.
- [`CLAUDE.md`](../CLAUDE.md) + skills: `resume-qa`, `resume-content-sync`, `session-log`.
- This file (`docs/RUNNING_NOTES.md`) as the session log.
- README workflow updated. PR https://github.com/vdkarthikeya/resume-tailor/pull/7 (CI green).

### Decisions
- Drop PM; target **SWE + one ML/DS** track (no separate hosted ML vs DS long-term).
- Session brief = `CLAUDE.md`; long procedures = skills; do not `@import` huge docs every session.
- Every agent session must append here.

### Open
- Merge `ml.tex` / `ds.tex` and remove `pm` from tailor UI, pick logic, tests, website.
- First real QA-gate pass to revamp the bases.
