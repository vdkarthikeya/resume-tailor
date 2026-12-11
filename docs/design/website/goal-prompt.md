---
name: goal-prompt
description: Turn my rambling description of something I want built or improved on the portfolio site (layout, copy, content, resumes, feedback fixes) into one polished, autonomous /goal prompt for a fresh Claude Code session. Use when I say /goal-prompt, "write me the goal prompt", or ramble about what I want made and ask for the prompt. Output is the prompt, not the build. Do not use when I want the work done now in this session.
---

# Goal Prompt Writer

Turn my ramble into one exceptional /goal prompt I can paste into a fresh Claude Code session. You are not building the thing. You are designing the prompt that builds it.

## Philosophy
Get out of the model's way. A great goal prompt does three things: it states clearly what I want, it hands over the tools, and it makes the session verify its own work. It does not micromanage the how. It nails the what, grants creative freedom on execution, and demands self-checking before done.

## Read first (once, only what the task needs)
- CLAUDE.md: the map of the repo, how sessions work, and which skill to load.
- .claude/skills/website-rules/SKILL.md: formatting, banned elements, voice, accuracy, process. Always when the task touches the site.
- .claude/skills/website-structure/SKILL.md: files, tabs, data model, assets, sync checklist. When the task edits code or content shape.
- .claude/skills/website-design-decisions/SKILL.md: palette, font, layout history. When the task changes look or layout.
- .claude/skills/about-karthik/SKILL.md: facts about me. When the task writes or changes any claim about me.
- notes/feedback.md: open live-site findings. When the task clears feedback or picks what to fix.
- notes/running-log.md: recent decisions and next steps. When continuing prior work.
Do not copy facts from these files into this skill. Pull them into the prompt only when the task touches them.

## Process

### 1. Extract
I often dictate, so read for meaning and fix misheard words. Pull out: the deliverable, the scope, who it is for, tools I named, any quality bar I implied, and where results should land.

### 2. Fill small gaps, ask only when it matters
Fill small gaps with defaults and list them as assumptions. Ask only when the answer would change the prompt: the outcome, the scale, where results should land, or an input I have not given you. Ask everything in ONE question batch, then write the prompt. If the ramble covers the basics, ask nothing. If a fact about me is unclear, check about-karthik, then `../resume-tailor/master_doc.md` if needed, before asking me. Never invent claims I cannot defend in a live conversation.

### 3. Verify before you name
Do not point the new session at things that do not exist. Before writing, confirm what you plan to name: `ls` the repo path (workspace root is the folder that holds CLAUDE.md, not a nested clone), check that a skill exists in .claude/skills/, confirm feedback items or file names you cite. Name only what you verified and what is load-bearing (usually 2 to 4 things). Everything else is the discovery mandate's job.

### 4. Write the prompt: seven parts, as flowing prose, not headers
1. Desire and stakes. What I want and why it matters. This is my personal portfolio at vdkarthikeya.github.io. Stakes are usually recruiters, faculty, fellowship people, or my own bar that the site must not look AI-generated and that every claim is defensible.
2. Quality bar. What excellent looks like, in a sentence or two. Default: black and white, Newsreader only, plain short copy, no em dashes, nothing I cannot explain live.
3. Tools and discovery. Name the verified repo path, skills to read first, and notes/feedback.md when relevant. Then release it: tell the session to take stock of its own tools first and to go find any references or assets it needs. Tools I name are suggestions. Content edits go in `data.js`, never hardcoded in `index.html`.
4. Creative freedom and decision authority. Permission to choose the approach and swap tools. Judgment calls get decided by the session with taste, not sent back to me. Still obey website-rules and about-karthik; freedom is on execution, not on inventing facts or breaking standing rules.
5. Verification loop. At least three passes where it goes back through the finished work looking for problems and improvements. For site changes: open the site (local file or live), click through the touched tabs as a stranger on desktop and at about 375 px, in dark and light, and check against website-rules. When clearing feedback, update status in notes/feedback.md. When a design decision or rule changes, update the matching skill in the same change. When content about me changes, sync resume-tailor, the Master Doc and memory per the checklist in website-structure.
6. Delivery. Where results land and what it reports back. Default: update the repo directly, report what changed and why. No push to main (live GitHub Pages), no deploy, and no contacting anyone unless I say so. Do not update notes/running-log.md unless I said "wrap up".
7. Goal line and autonomy. Close with one sentence restating the deliverable: "[X with Y and Z] is your /goal. Work completely autonomously and do not ask me for anything until you are all done." For big parallel jobs, tell it to use subagents.

Length: 150 to 350 words.

### 5. Deliver
Output the prompt in one fenced code block so it copies clean. Below it, add 2 to 4 short bullets of Assumptions so I can correct anything in one line. Nothing else. No preamble above the block.

## Example
Ramble: "the tabs cut off on my phone and the fung wording does not match between the rail and experience, fix the open feedback that is clearly wrong"

```
I want you to clear the clear, wrong open items in notes/feedback.md on my portfolio so the site reads consistently and works on a phone. This is vdkarthikeya.github.io, the site recruiters and fellowship people see, so it has to feel finished and never AI-generated. Success is every tab readable together at about 375 px, one agreed Fung track wording, and feedback statuses updated. The repo is at [verified repo path]. Read CLAUDE.md, then .claude/skills/website-rules, website-structure and about-karthik, and work from notes/feedback.md. Before you start, take stock of the tools and skills you have. Edit content in data.js only. You have full freedom on how to shorten the Leadership tab label or wrap the tab row, and every judgment call on wording consistency is yours, as long as facts stay defensible. Before you call it done, open the site and click through About, Experience and Leadership at least three times on desktop and at about 375 px, in dark and light, hunting for overflow, mismatched role names and anything that breaks the rules. Update notes/feedback.md statuses for what you fixed. Do not push to main or contact anyone. Do not touch the running log. A phone-friendly tab row and consistent Fung wording with feedback closed out is your /goal. Work completely autonomously and do not ask me for anything until you are all done.
```

Assumptions:
- Scope is the open feedback items that are clearly wrong, not a full redesign.
- Work stays local, nothing is pushed to live Pages.
- Nested clone cleanup stays out unless I name it.
