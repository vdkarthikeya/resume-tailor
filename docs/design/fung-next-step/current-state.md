# Current state of the site (Dec 7, 2026: smoke pick live, PR 28; Dec 7 feedback merged as PRs 19 and 20)

## Branch `fix/smoke-pick` (Dec 7, merged by rebase as PR 28 and live)
- **Live** at https://next-step-2fg.pages.dev is main at ba894dc, at my request on Dec 7. Checked on live with the real model, three runs each: the demo message gives low a1 and the line by line subject; the $3,800 smoke message gives smoke a2 and "Request to confirm payment for smoke and ash testing". No page errors.
- From origin/main c0737af. Worktree: /Users/karthikx06/Documents/Projects/next-step-wt/smoke-pick. Preview: https://fix-smoke-pick.next-step-2fg.pages.dev.
- **Smoke pick:** after the model's pick, on wildfire claims only, a pasted message clearly about smoke, ash, soot, lead, asbestos or testing (English and Spanish) moves a low or other pick to the smoke asks. Testing named gives "Will you pay for testing?"; their scope against the person's own expert's report gives the expert ask; otherwise "how you will investigate". Denied and quiet picks are never changed. Ash alone, "lead adjuster" and smoke detectors do not count. Code: `aboutSmoke` and `smokePick` in lib/core.js. Prompt unchanged.
- **Pick a different ask:** the current asks first, own words, then one quiet underlined line, "Their message is about something else" / "El mensaje trata de otra cosa". It asks "What is their message mostly about?" with the other situations (smoke only on wildfire); each shows its own asks, and the quiet line again. No button renamed.
- **Checked:** 735 checks, all pass (697 on main, 38 new: the rule both ways, the server end to end, the picker in English at 1440 and Spanish at 375). The $42,300 demo path gives the same thread, explanation and letter as main on the mock at 1440 and 375. Real model on the preview, three runs each: demo low a1 every time with the same subject and ask; smoke message smoke a2 every time (live main: low a1 every time). Click-through on the preview at 1440 and 375 in both languages, no sideways scroll, no page errors. next-step docs/smoke-pick.
- **Flag:** in Spanish the real model picked smoke a3 (expert ask) for the $3,800 message. Smoke picks are left alone by design; the testing ask is one tap away.
- **Flag (on live too, not from this change):** the demo explanation often shows one sentence only ("They are asking you to let them know if you accept this settlement."), 2 of 3 runs on preview and on live.
- **Not verified:** Safari, a real phone, a native Spanish read of the two new lines, Spanish smoke messages with the real model beyond two click-throughs.

## Branch `feature/dec7-feedback-site` (Dec 7, merged by rebase as PR 19; deck copy merged as PR 20; main at d163293)
- From origin/main. Worktree: /Users/karthikx06/Documents/Projects/next-step-wt/dec7-site. Built from the Dec 7 feedback plan (Adrienne, Abhi, Krista, David, Peggy).
- **Stalling on the first screen:** a fifth opening choice, "They're stalling or went quiet", goes straight to the quiet asks. Demo button labels are unchanged.
- **Take a breath is easier to find:** a line under the opening choices, "Too much right now? Take a breath", as well as the sidebar link.
- **Own words ask is reworded by the model:** the model turns the person's sentence into one polite request to "you" and shows it with Use this / Change it before it goes in the letter. If the model fails, English uses a plain rule-based rewording, and Spanish pauses with Try again. Sarah's sentence ("i'd like for them to respond to my emails within 10 days") becomes "Please respond to my emails within 10 days."
- **Smoke expert ask:** a third smoke ask, asking them to explain in writing why their cleanup scope differs from my expert's report.
- **People to talk to:** after a letter, if United Policyholders and Money Management International are both in the pack, a separate line offers both. MMI (Project Porchlight, free disaster recovery counseling, 877-833-1742) is source 42, in the five named disaster packs only. General packs stay 988 only.
- **PPE:** the visit sheet and the smoke stage say to wear an N95 mask, gloves, long sleeves and pants, and goggles. Source 43, LA County Recovers.
- **Spanish** for every new line.
- **Personal details stay on the device (B4):** before anything goes to the AI, emails, phone numbers, Social Security numbers and claim, policy or account numbers are swapped for stand-ins in the browser and put back in what comes back. Names and addresses are not, and the paste note says so. A restored phone number in a chat answer, explanation or sheet still has to be in our sources, as before.
- **Names:** Phillipa Moore became a made-up "Sam Rivera" in dev/real-run.mjs and docs/real-ai; Krista is Sarah in tests. Real names are still in the deck's speaker notes in public/final-presentation (not edited, by instruction).
- **Checked:** 697 checks, all pass, three runs on the final code (one earlier run timed out loading the landing film; it passed on the rerun). Commits 314254a and eefa86f. Demo path walked at 1440 and 375 on the mock: wildfire, I got a message, the $42,300 paste, the line-by-line ask, I own it, the letter, the call sheet, Take a breath. Sarah's case gives a clean letter on the mock.
- **Checked on the preview with the real model:** Sarah's sentence became "Please respond to my emails within 10 days." (the model, not the backup). A claim number, email and phone never reached the AI; the letter shows the real ones, no stand-ins.
- **Not verified:** Safari, a real phone, a native Spanish read of the new lines, Spanish with the real model.
- **Flag:** subject line reads "Request regarding my claim, claim HO-77123" (the server adds the claim after the model's subject; older behavior).
- **Flag:** an own ask with its own time ("within 10 days") still gets the standard 15-day reply line. Different things, but two numbers in one letter.
- **Flag:** at 375 px the fifth choice and the breath line are one short scroll down.

## Now (Dec 5)
- **Live** at https://next-step-2fg.pages.dev is main at 1200c72, a fast-forward from a56ca1e. It is `fix/say-it-once` (below) with `feature/desk-polish` merged in, at my request on Dec 5. The merge had no conflicts. 681 checks pass on the merged code. The made-up stonewalled renter replay passes on live with the real model (both runs, every check).
- **Desk polish** (built by a separate session, branch `feature/desk-polish` 729c91f): delete a chat from the sidebar with Undo; light or dark as a sun or moon icon in the Desk; Take a breath is a line drawing of a person whose shoulders rise and settle; the landing demo moved beside the list of exchanges ("One desk for everything that passes between you and your insurer."). Screens in next-step docs/screens/desk-polish. Not checked by me beyond its screenshots and the merged test run.
- **Phone opening:** a fresh chat now opens at the top, so the question is in view. With four choices, the fourth ("I'm deep in a claim and stuck") is one short scroll down on a 375 px phone; the typing box under it leads to the same flow.

## Live now (Dec 5, evening)
- **Live** at https://next-step-2fg.pages.dev is main at 3d1eb8c: the new chat fix (PR 1, ce3b6b7) and the landing demo below (PR 2), both merged by rebase at my request. 725 checks pass on the combined code. Checked on live: the fix's code is served; the demo plays the film and reaches the reply on a computer (English) and a phone (Spanish) with no errors.
- New chat mid-answer is fixed: a late answer stays with the chat that asked.

## Branch `feature/landing-demo-message` (Dec 5, merged and live)
- From origin/main 822a02f. Worktree: /Users/karthikx06/Documents/Projects/next-step-wt/landing-demo. Preview: https://feature-landing-demo-message.next-step-2fg.pages.dev. Brief: notes/landing-demo-brief.md.
- **The landing demo now plays the hero film, then the message path** the live Desk takes today: What happened? > A wildfire > I got a message from them > the $42,300 insurer message pasted in one go > plain words on the paper > the suggested ask (slow beat) > I own it > the reply under the explanation. Every word is the Desk's own, in English and Spanish; a test taps the same path on the real Desk and compares. The film part was my call after the brief (the whole 13 s story, then the Desk), so a loop is about 40 s, not under 30.
- **Checked:** full suite green twice; contrast AA at every step in both themes and languages at 1440 and 375 (worst 5.0 to 1); screens and timed runs. Details: next-step docs/DESIGN.md "Landing demo: the message path".
- **Not verified:** Safari, a real phone, a projector, a native read of two new Spanish lines (the plain words and the letter's written paragraph, listed in DESIGN.md).
- **Flag:** the grey line under the tour heading still starts "Start with a letter" while the demo now shows a message. Not changed (out of scope).

## Branch `fix/say-it-once` (Dec 5, now merged and live)
- From origin/main a56ca1e. Worktree: /Users/karthikx06/Documents/Projects/next-step-wt/say-it-once. Preview: https://fix-say-it-once.next-step-2fg.pages.dev. Built from Jon's Dec 3 session (notes/jon-feedback.md): nobody has to say it twice.
- **Each question asked once per chat.** Typing while buttons are open keeps them open, and the words count as facts. The model can no longer re-post the situation or the asks.
- **Facts build up.** Every message typed before the letter reaches it (before, only the first did). Own or rent, and "went quiet", are read from their words. A fact typed after the letter goes into it.
- **Own history is not an insurer message.** Long text in their own voice, or an email thread, is kept as their history, with a plain line that it goes to the AI and stays on the device. Limits raised from 1500 and 2000 characters to 6000; past that, the start and the most recent part are kept.
- **Deep in a claim:** a fourth opening choice, "I'm deep in a claim and stuck", asks once for the story, then goes straight to the ask. "They went quiet or keep stalling" and "Something else" added to the situation question.
- **Own words ask:** "Something else, in my own words" at the end of every ask list. One per letter: two typed asks are split and they pick one, and the rest come back on the next letter. Spanish goes through one English sentence. It says plainly that the ask is not checked against rules.
- **Record in the letter:** dated Record entries go to the AI (said plainly in the chat), and the letter recaps dated attempts oldest first, then makes its one ask.
- **Checked:** tests 656, all pass, twice (23 new). Real model on the preview, made-up stonewalled renter, two runs: no repeat questions, all 8 and 9 dates recapped in order, including a later message and a Record call, one ask, no invented numbers, 13 to 14 s of machine time (next-step docs/real-ai/say-once-run-1.md). Click-through at 1440 and 375 px in both languages, no sideways scroll (docs/say-once). Details: next-step docs/DESIGN.md "Say it once".
- **Not verified:** real people (Jon, the five new users), Spanish with the real model, a native Spanish read of the new lines, Safari and a real phone, very long pastes on the free model's daily allowance.
- **Flagged for legal review:** own-words asks are unchecked; the recap wording is new letter wording.

## Before (Dec 1)
- **Live** at https://next-step-2fg.pages.dev is main at a56ca1e (fast-forward from 56badca), same as branch `feature/hero-polish` (preview https://feature-hero-polish.next-step-2fg.pages.dev). It carries the natural disasters work (Phase 2, described under Nov 30), which is now live too.
- **Landing:** no Skip. The general information line is under Start, on the film, at medium weight. Headline about 45 px lower on a laptop, about 20 px on a phone. "after a California natural disaster" / "después de un desastre natural en California" in the line, title, description and link preview; og.png remade.
- **Theme button:** moon in light, sun in dark (it used to be a moon in both, so a click on the film looked like nothing).
- **Melt:** one gradient, `.hero::after`, page colour in both themes, warm in the middle on light paper. The fade is the last 10 percent of the film (was 34, cut at my request). The hero is 112 percent of the screen high. A test allows this gradient only.
- **Film:** 14 s (336 frames), loops while on screen, pauses off screen, no pause button. 10 s story, 3 s of clouds over the finished street, 1 s dissolve back, all inside the file. Regraded for the lower words. 6.96 MB and 3.56 MB, asked for with ?v=2. All fallbacks land on the finished street.
- **Demo:** loops while on screen, rests 5 s on the letter, quiet rewind button (one step back per press, then plays on). On a phone the letter opens over the chat at a fixed height.
- **Checked:** 627 tests green twice; contrast on all 336 frames of both films, graded and encoded, 11 sizes, both languages, 0 under (worst small text 4.79); loop measured in Chrome (50 to 67 ms at the join, like any frame); seven fallback cases; preview and live; a real-model letter on the preview.
- **Not tested:** Safari, Firefox, a real phone, a projector, real people, a native Spanish read of the new lines (listed in next-step docs/DESIGN.md). No pause control means it misses WCAG 2.2.2 without reduced motion (my choice).
- Film made again: next-step dev/hero-render `film_all.sh`, `encode.sh`, `landing-contrast.sh`. All on this Mac, no cloud cost.

## Before (Nov 30; "Live" and "Branch, not merged" below are out of date)
- **Live** at https://next-step-2fg.pages.dev is main at 56badca: the hero film replaces the drawing on the landing, everything else as below (handover polish included). Same commit on `version/hero` (https://version-hero.next-step-2fg.pages.dev). The site before the film, with the drawing, is kept on `version/drawing` at 5babfac (https://version-drawing.next-step-2fg.pages.dev). Neither version branch is to be changed again.
- **Branch `feature/disasters`** at ffde226, preview https://feature-disasters.next-step-2fg.pages.dev, pushed, not merged. The Desk asks "What happened?" first (a wildfire, an earthquake, wind or a storm, a flood, a mudslide or debris flow, something else, outside California), once, as taps, remembered. Each disaster has its own pack of sources (sources.json `hazards`), rules, steps, sheet lines, phone lines and letter wording on the one core (lib/hazards.js, public/hazards.js). Something else and outside California give general help only, under "General help. Rules depend on your policy.", with no number, deadline, right or coverage; outside also says the rules are for California and the letter says it is not a formal legal notice. Wildfire prompts are byte for byte what is live. Landing says "after a disaster in California" in both languages and in the link preview.
- Research behind every new source: next-step/docs/disasters/earthquake.md, storm.md, flood.md, mudslide.md (link, date opened, which disaster, unknowns). New Spanish lines for a native speaker: docs/disasters/spanish-lines.md (176 lines). Real model output read in full: docs/disasters/real-run-1.md and real-run-2.md.
- New guards off the wildfire path (lib/core.js packAnswer): a sentence with a wildfire-only fact, a number not in the pack's notes or the person's words, or a source that never names the loss it talks about (food, a pipe, furniture) is dropped. Letters never add a cause the person did not state.
- Tests: 615 checks, all pass twice. `node dev/disaster-run.mjs <preview> <out.md> [hazards]` runs the real-model situations.
- Not done: merge (waits for me); a native Spanish read; real people on the new disasters; Safari and a real phone on the disaster screens.

Perishable. Two states: **live** is phase 3 plus the landing intro and the sidebar toggle; **branch `feature/handover-polish`** (pushed, preview below, not merged, not deployed) adds the nine handover changes listed under "Handover polish" further down. Phase 3 plus the landing intro and the sidebar toggle, merged from `desk/phase-3` into `main` (fast-forward from 369b030) and live at https://next-step-2fg.pages.dev. The branch is kept on GitHub. Design reasons, contrast numbers, timed stranger results and the flagged list: next-step/docs/DESIGN.md. Real model output, every case: next-step/docs/real-ai/run-1.md to run-7.md.

## How to run it
- Live, with the real model: https://next-step-2fg.pages.dev (landing) and /app/ (the Desk). `?lang=es` opens it in Spanish. Branch preview: https://desk-phase-3.next-step-2fg.pages.dev.
- Locally: .claude/launch.json, "next-step" (port 8788) or "next-step-2" (port 8790). The local AI is a pretend one with fixed text (it also pretends to translate).
- Tests: `node tests/run.mjs` from next-step. 315 checks on main; 443 on the handover branch, all pass.
- Handover preview: https://feature-handover-polish.next-step-2fg.pages.dev. `node dev/preview-check.mjs <url> <dir>` checks it with the real model under the live policy; `node dev/review-handover.mjs <dir>` makes the review shots; `node dev/counts.mjs` reads the counts (needs the dashboard step).
- Intro and sidebar review shots: `node dev/review-intro.mjs <dir>` (1440 and 375, both languages, both themes, sidebar open and closed; prints where Start ends, sideways scroll, worst contrast).
- Screenshots: `node dev/screens.mjs docs/screens` (English, light) and `node dev/screens-es.mjs <dir>` (Spanish and dark, 1440 and 375).
- Real-model check: `node dev/real-run.mjs <preview url> docs/real-ai/run-N.md`, 45 situations in English and Spanish, flags numbers not given, phones not in sources, a changed ask, added contrast words and worries, a second request, questions in the facts, and withheld Spanish lines.
- Timed strangers: `node dev/strangers.mjs <url> docs/strangers`, five personas from the landing page to a copied letter.

## What it is now
- No section labels anywhere (removed at my phase 3 review: they read as fluff).
- Landing intro (Version B): under the headline, one big ink line "A free tool that helps you communicate with your insurer after a California wildfire.", then a grey line that starts with the letter and mentions their replies, calls and the adjuster's visit. Buttons Start and Demo; under them only the general information line. "Negotiate" not used.
- Desk sidebar on a computer opens and closes (panel icon at the top of the sidebar, the same icon top left of the Desk to reopen), remembered on the device, labelled in both languages with aria-expanded. Phone menu unchanged.
- Everything from phases 1 and 2: the Desk (chat and paper), all four exchanges by tapping (letter, their message, call sheet, visit sheet), Record, care card, handoffs, landing with the scripted demo and the looping drawing.
- Spanish for every screen and paper. Letters, follow-up emails and what to say on a call stay in English (what the insurer reads, where every guard holds) with a checked Spanish copy beside them; chat, explanations, checklists, pages and the landing page are in Spanish. Chosen by browser language, `?lang=es`, or the "Español" link. Marked in both footers as an unreviewed draft.
- Dark mode behind a toggle (Desk sidebar, landing header). Light first, remembered. Every text pair AA in both themes, measured.
- Download PDF on every paper, made on the device (no library, no outside request): the English letter or reply, or the whole call or visit sheet with log and sources.
- Guards added this phase (lib/core.js): the Spanish copy is checked line by line against its English; Spanish input (42.300, 96 mil, siete semanas, claim numbers in Spanish) passes the English guards; no added contrast words, no ask said twice, no question in the facts, "concerns" counts as a worry, edits keep number words.
- Five timed stranger passes: 2 min 15 s to 4 min 56 s to a finished letter (one on a 375 px phone in Spanish, one older reader). Modelled people, real model; not yet five real people.

## Handover polish (branch feature/handover-polish, built Nov 26, not merged)
- **Open in email** beside Copy on letters: a mailto link with the subject and the letter as it is now; the letter is also copied and it says so; very long letters open with the subject only.
- **15-day check-in:** the newest letter in the Record, 15 days old or more, makes the Desk open on a clean chat asking "Did your insurer reply?" with two choices (explain their reply, or write a follow-up letter) and "Not now" (back in 7 days). Reads only the device. New fixed ask for the follow-up letter, NOREPLY: "Please respond to the request in my earlier letter."
- **Sidebar closes itself** from 901 to 1150 px when a paper opens, and returns when there is no paper; never overrides the person's own choice. **New chat icon** beside the open-sidebar icon when it is closed.
- **Landing drawing** is the finished drawing at first paint, then rests 2.4 s and plays.
- **Search and preview:** noindex removed from the meta tag, `_headers` and robots.txt; sitemap added; the Desk stays noindex on purpose; Open Graph and Twitter tags with a 1200 by 630 image; favicon added.
- **Counts:** cookie-free, five events (visit, desk, copy, email, pdf), only the event, language and letter or sheet; one plain sentence on the landing footer and a shorter one in the Desk sidebar. **Written nowhere yet:** the Analytics Engine binding is commented out in wrangler.toml because Cloudflare refused the deploy while the account has not enabled Analytics Engine. Dashboard step in DESIGN.md "Hand-over".
- **Tell us:** built, hidden (`feedback: false` in public/config.js). Needs an inbox: `FEEDBACK_WEBHOOK` secret in Cloudflare, then flip the setting.
- Preview checked with the real model: all checks pass, five timed strangers 2 min 7 s to 4 min 56 s. Not verified: counts recorded in Cloudflare, link previews in real apps, the feedback webhook, real people.
- Found and fixed on the way: a hovered ghost button turned white with near-white text in dark mode; the site had no favicon (a 404 on every load).

## Hero film (branch feature/hero-video, films finished Nov 30, not merged, not live)
- Two finished photoreal films on `dev/concepts-3d/hero3.html`: one burned lot is rebuilt, then the whole street at dusk. Desktop 1920x1080 (5.78 MB), phone 1080x1920 (2.90 MB), 240 frames each, 192 samples, rendered on Modal.
- Contrast passes on every frame of both encoded films in English and Spanish (small text 4.5 to 1). hero3-check 43 of 43, tests 443 of 443. Details and the not tested list: `dev/hero-render/REPORT.md`.
- Not tested: Safari, a real phone, a projector, real people.
- The live landing is unchanged. Needs survivor and Sabrina feedback before it goes live.

## What I would still look at
1. Five real new users, including a Spanish speaker on their own phone. The timings are a stand-in.
2. A native Spanish speaker reading the strings listed in DESIGN.md, and the model's Spanish copies.
3. On a phone the paper opens over the chat when the letter arrives; a one-line how-to-finish note now sits on the paper. Watch whether real people still miss what to do.
4. The free model's "what to say first" is still sometimes stiff.

## Flagged, not settled (needs a person)
- The follow-up letter's ask (NOREPLY) and the check-in's reading of "copied" as sent. Same legal review as the rest of the letter format.
- Whether the Desk (`/app/`) should be searchable (chosen: no).
- Cloudflare steps that are mine to do: enable Analytics Engine and uncomment the binding; the feedback webhook and the setting, once TAC gives an inbox; the five address spots if the site gets its own domain.
- Letter format and legal wording, including the follow-up email's ask. One English format for everyone, Spanish speakers included.
- General guidance lines on the sheets with no source (listed in DESIGN.md), now including the Spanish interpreter lines.
- TAC's link and wording (needs TAC's OK). Still hidden.
- 911 is a plain line, not in sources.json.
- The whole Spanish version is an unreviewed draft.
