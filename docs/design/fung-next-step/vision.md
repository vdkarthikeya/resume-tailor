# Vision and bar for the Next Step website

Source: my own words, Nov 25 and Nov 26, 2026. The Nov 26 decisions came from a long session where I picked every option myself, after studying indie.health and squarespace.com/lp/create-a-website. Items marked "working position" are Claude's proposal; change them if I disagree.

## What Next Step is (decided Nov 26)
- Product statement: Next Step helps you handle every exchange with your insurer well, so you ask for everything your policy owes you.
- Why: the communication between a claimant and the insurer decides how much money they get. We want claimants to succeed in that phase. Evidence: Krista won disputes by putting things in writing; Jessica called the insurer fight a full-time job of letters, proof and data; Johanna said disputes are usually about the amount; Jack thinks his parents would not have settled early with this tool.
- The letter is the MVP and the headline feature (our professor's direction). The wider promise is every exchange.
- How to describe it, everywhere (pitch scripts, decks, docs, emails, site copy): Next Step is a tool that helps people communicate with their insurer, across every exchange (the letter, their message, the call, the adjuster visit). Never describe it as only writing back or only writing letters. "Negotiate" stays avoided (it can read as the tool negotiating for people). Scope is California natural disasters, not wildfire only. Stated by me Dec 1, after Claude described it as "a tool to write back to their insurer".
- What makes it different from ChatGPT: it knows which ask fits the moment (from our interviews and the answer key), reads what the insurer actually sent, never invents a rule, deadline or phone number (everything from public/sources.json), says what happens next, keeps the record, and hands off to a real person or place when that is what someone needs.
- Guardrail: never promise more money or outcomes on the site. That reads as legal or insurance advice. Copy says "ask for what you're owed", not "get more money".
- People who need something other than insurer communication get a short sourced answer and a clear handoff to: the CDI hotline, United Policyholders, or The After Collective's recovery coach (the TAC link needs TAC's OK before it ships; United Policyholders and TAC need adding to sources.json).

## The four exchanges (all in scope before Dec 8)
1. Letter (MVP): the insurer said no, offered less or went quiet. One clear ask, finished letter. One ask per letter stays the core verb; every ask shows a "Pick this if" note and writing another letter is easy.
2. Their message: the person pastes what the insurer sent. Next Step explains it in plain words and suggests the ask, then writes the reply letter. The screen says plainly that pasted text is sent to the AI to read and not stored, and to leave out anything they do not want shared.
3. Call prep: a call sheet with what to say, what to ask for, and a log to fill in (date, time, who, summary).
4. Adjuster visit prep: a visit sheet with what to have ready, what to ask, and what to photograph.
- Call and visit guidance needs real public sources (CDI, United Policyholders guides). Add them to sources.json. Anything still unsourced is marked as general guidance and listed for my review.

## The product shape: the Desk
- Chat on the left, the paper on the right, updating live as they talk. The assistant works beside the document, like Indie's assistant panel next to the schedule.
- The live AI chat is core. Never removed, hidden in a menu, or cut to one question and one answer. The Nov 25 redesign cut it; that was a mistake and is reversed.
- Opening, two steps. First: "What's happening with your insurer?" with three choices: They pushed back on my claim / I got a message from them / A call or visit is coming up, plus a box to type or paste. If pushed back: Said no / Offered less / Went quiet. Own, rent or not sure is asked right after, as one quick tap.
- Everything can be done by tapping, so a stranger reaches a finished letter alone. Typing and pasting are always there too.
- The right side is hidden until there is a paper to show; the chat is centered until then. One paper per exchange: letter, explanation plus reply letter, call sheet, visit sheet. All in the same paper style, all with Copy and Download PDF.
- The letter can be edited both ways: type on it directly, or tell the chat what to change. A chat edit briefly highlights the changed line.
- Sidebar (deep ink): New chat, chat history, then three quiet links: Steps of a claim, Take a breath, Phone lines. Plus Record.
- Record: one page listing every letter sent, call made and visit, with date, who and summary. Copy as a summary. Stored on the device only.
- Stress: if someone sounds overwhelmed, the chat offers once, gently, a card for a one-minute breath or real phone lines. Not clinical, never repeated.
- Never suggest a live human unless it is one.
- When the AI is unavailable: pause and say so plainly, show the phone lines, suggest trying again in 30 minutes. No fake replies.
- Phone: the chat fills the screen; the paper is a pinned card at the top ("Your letter, tap to open") that opens full screen with Copy.

## How the chat sounds
- Warm once, then practical: one plain line acknowledging it is hard, early, then focused on the next step.
- No emoji, no exclamation marks. Beyond that, tone is the session's judgment.

## What the references taught us
1. One sans family for everything you read and tap. Hierarchy from size, not boldness or font switching.
2. Big headlines at regular weight with tight letter spacing (about -3 to -4%).
3. One ink color. Muted text, borders and fills are the same ink at lower strength.
4. Warm paper background tinted toward the ink, not pure white.
5. Show the product, do not describe it.
6. Honesty as one plain line in the flow, not a warning box.
7. One solid button per screen, everything else a thin-outline ghost. No section labels: the tiny dot plus a word was tried and removed (Nov 26, phase 3 review). It read as fluff.
8. Light paper sections with one deep ink band. Numbers people need are set large and light, as type.

## Design system
- UI type: Instrument Sans, bundled. Headlines at 400 with tight letter spacing. Body 18px on phones, nothing under 15px.
- Paper type: Source Serif 4, bundled, used only on the papers (letters, call and visit sheets). Serif means "this is your document". EB Garamond, Outfit and all other fonts are removed.
- Color: warm black ink on warm paper. Starting values: ink #1F1B17, paper #F4F1EA, desk #EBE7DE, paper sheet white, highlight #FCEFC2. One ink, one paper, the highlight is the only other color. Check every text pair numerically (WCAG AA).
- Primary button: ink with paper-colored text. No green, amber or brown, nothing that evokes fire.
- Corners: crisp, 4 to 6px everywhere, near-square buttons and choices (Squarespace style). Paper sheets 2px.
- Sidebar: deep ink background with paper-colored text.
- Theme: light loads first, always. Dark mode exists behind a toggle, as the same system flipped.
- Languages: English and Spanish.
- Chat: the person's messages in a faint ink bubble; assistant replies as plain text with a small source line. Choices are outlined; the chosen one fills with ink.
- Motion: the letter line easing in as it is written, gentle fades between states. Honor prefers-reduced-motion.
- Illustration: one custom line illustration on the landing page, tied to recovery or the path forward, never fire. The build proposes three and picks one; I judge it at review.

## Banned (these read as "Claude made this" or vibe coded)
- Visual: section labels and eyebrow lines above headings (dot plus a word, or small text), sparkle or robot icons, gradients (one exception, Dec 1: the hero film melting into the page, `.hero::after`, and no other), glows, glassy blur, centered hero with three feature cards, everything boxed in rounded cards, icons in circles, colored left-border callouts, numbered circles, small colored eyebrow text, emoji.
- Copy: em or en dashes, "seamless", "empower", "effortless", "peace of mind", "unlock", fake stats or testimonials, three-word taglines like "Simple. Fast. Free."
- Motion: everything fading and sliding up on scroll, bouncing buttons, confetti, decorative typing dots.

## Landing page
- Headline direction: communication. Starting point: "Every word to your insurer counts. Get each one right." The build may refine it, keeping the direction.
- One primary button ("Start" wording to fit) and one ghost button.
- Below, the Desk itself as the demo: real HTML playing a short scripted exchange once, then resting. Under reduced motion it shows the finished state.
- One deep ink band near the bottom: the real public phone lines set large and light, and the honesty line (not staffed, general information, not legal or insurance advice, public sources). Sabrina marked the disclaimer top priority: visible and plain, not boxed.
- The one illustration. No photography of fire. No filler sections.

## Build order (three goal prompts, each reviewed by me before the next)
1. The look plus the Desk: chat, letter, paste their message, sidebar, design system.
2. Call sheet, visit sheet, Record, landing page with demo and illustration.
3. Spanish, dark mode, PDF, phone polish, and a full new-user test pass.
- Before phase 1: a separate goal prompt runs the ChatGPT side-by-side test and writes a one-page result for the Dec 8 deck.

## The bar
- It should look designed by a person who cares. Put it next to indie.health and it holds up.
- A stranger reaches a finished letter alone within 10 minutes (the final bar: 5 new users).
- Phone first. 375 px wide, no sideways scroll.
- tests/run.mjs stays green, and new behavior gets a check.
- Letter format and legal wording stay flagged for legal review. Do not settle them in code.
