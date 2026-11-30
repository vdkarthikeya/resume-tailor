# Running Notes — Resume Tailor

Running log of what we do in each **Cursor / Claude Code** session on this repo (same idea as the website and Fung Fellowship agent projects). **Newest entry at the top.**

Required by [`CLAUDE.md`](../CLAUDE.md): read at session start; when the user says **wrap up**, append via [session-log](../.claude/skills/session-log/SKILL.md).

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
