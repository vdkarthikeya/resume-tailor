# Master Doc: Everything I've Done

(Source of truth for the resume tailor. Updated Dec 11, 2026 (Fung finish, DATA C8, Open Projects board, honorable mention). Resume Tailor project entry updated Nov 20, 2026. Synced Nov 16, 2026 with the Claude Doc "Master Doc: Everything I've Done": both now hold the Nov 10 project entries, the approved Skills list, the Nov 14 Fung, Next Step and SightLine updates, and the plain-project-title rule. To refresh: export the doc as Markdown and replace this file.)

## How to use this doc

This is the full-detail record behind my resumes and website. Those stay short; anything nitpicky lives here so nothing is lost. When I need a new bullet, I pull the facts from here and rewrite them in plain words.

| Role or project | One line |
|---|---|
| Guang Labs, Engineering Intern (May to Aug 2026) | Built an async Gemini video/image classification API and an in-app notification system |
| IDX Exchange, Data Science Intern (Jun to Aug 2026) | Built a California home-price model, median error 8.64% |
| CS 61A Course Staff (UCS1), Jun to Aug 2026 | Taught 4 weekly exam-prep sections, held office hours, helped write exam questions |
| CDSS 198 Reader (Careers seminar), Aug 2026 to present; Transfer Seminar tutor, Aug to Dec 2026 (ended) | Careers seminar feedback plus Transfer Seminar exam reviews |
| DATA C8 Undergraduate Course Staff (UCS1), Jan to May 2027 (accepted Dec 4, hired Dec 11, 2026; 8 hrs/week) | Spring 2027 |
| Open Projects Spring 2027 board, Director of SWE, Education Department (accepted Dec 8, 2026) | Spring 2027 |
| Fung Fellow, Health + Innovation, Aug to Dec 2026 (final presentation Dec 8: judges gave our team 1 of 3 honorable mentions) | One of 3 students partnered with The After Collective, a nonprofit; building Next Step, a prototype that helps wildfire survivors with insurance |
| CSM Junior Mentor, Sep 2026 to present | Weekly Transfer Affinity section for CS 88 / DATA C88C |
| SightLine, Fall 2026 (a project in the Open Projects club; I am on its ML team) | ML pipeline for a smart-glasses daily recap app |
| Projects | Next Step, Hindsight, Resume Tailor, SB 79 analysis, Movie Genres, Housing Bias, Spam Classifier, California Housing, Scheme Interpreter, Ngordnet, Build Your Own World |

## Education and coursework

UC Berkeley B.A. in Data Science (Applied Mathematics and Modeling domain emphasis), cumulative GPA 3.85, senior, expected graduation Fall 2027 (Dec 2027). Transferred in Fall 2025 from De Anza College (A.S. in Mathematics and Computer Science, GPA 3.92, Sep 2023 to Jun 2025). Transcript shows 101.5 total units, 70 of them transfer units.

| Term | Course | Grade |
|---|---|---|
| Fall 2025 | CS 61A, Structure and Interpretation of Computer Programs | A- |
| Fall 2025 | DATA C8, Foundations of Data Science | A |
| Fall 2025 | MATH 98, Supervised Group Study | P |
| Spring 2026 | CS 61B, Data Structures | A- |
| Spring 2026 | DATA C100, Principles and Techniques of Data Science | A- |
| Spring 2026 | DATA C140, Probability for Data Science | A |
| Spring 2026 | CS 194, Special Topics | P |
| Spring 2026 | DATA 198 and INDENG 198, Directed Group Studies | P |
| Summer 2026 | CYPLAN 101, Introduction to Urban Data Analytics | A |
| Summer 2026 | DATA 197, Field Studies in Data Science | P |
| Fall 2026 | CS 189 Introduction to Machine Learning; CS 194 Functional Programming and AI-Assisted App Development; DATA C101 Data Engineering; ENGIN 188 Fung Fellowship Seminar | In progress |

Note: resumes list full course names, never course codes.

Also on resumes as coursework (Nov 18, 2026): Computer Security and Optimization Models in Engineering (in progress). Resumes never label any course as in progress; they show one plain list.

## Guang Labs (Engineering Intern, May to Aug 2026, Remote)

Guang Labs is an AI video platform: users upload video, the system ingests it, and the product supports search, highlights, Agent editing, and export. I worked in the guang-labs repo with Akin as mentor and reviewer, on two tickets. Stack: React and Vite frontend (ui/), FastAPI backend (restapi/) with Auth0 Bearer auth, Postgres, S3, SQS, Qdrant, SQL migrations in dbscripts/.

### ENG-39: Video Domain Classification API

- **Goal:** a lightweight REST API that classifies images and videos into six domains with Gemini: sports_like, game_like, talk_like, narrative_like, music_like, other.
- **Inputs:** images, short videos of 10 seconds or less, and long videos sampled as random 10-second clips (1 to 10 segments by duration). Short videos over 10 seconds are trimmed to the first 10 seconds with a warning.
- **Async flow:** POST /api/video-domain/classify/submit returns a job_id; GET /api/video-domain/classify/jobs/{job_id} polls. Same Auth0 Bearer token as the rest of restapi.
- **Output per segment:** domain, confidence (0 to 1), ad_or_intermission, up to 5 evidence strings, optional secondary_domain. Prompt version video_domain_classifier.v1, default model gemini-2.5-flash, default confidence threshold 0.55.
- **Trust layer:** a result is untrusted if confidence is under the threshold, evidence is empty, JSON validation fails, or domain is other with confidence under 0.7. Untrusted long-video results resample fresh windows (excluding prior ones), up to 10 attempts. Images and short videos never resample.
- **Job store:** video_domain_jobs table (dbscripts/2026.1.6_video_domain_jobs.sql) with job_id, user_id, status, progress_pct, request_json, result_json, error_message, timestamps.
- **Modules:** prompt loader, Pydantic schemas, config, media resolver (local_path, s3_key, s3_url, http_url), trust evaluator, segment sampler (ffprobe duration, ffmpeg clip extraction), Gemini provider (inline bytes for small clips, File API for large), a deterministic fake provider for tests, a service orchestrator, and a progress module with per-item progress slices.
- **Timeline:** June 8 to 15 built prompts, schemas, config, resolver, trust, sampler, fake provider, Gemini provider, service, routes, migration (38 passing tests, 2 skipped because FastAPI was missing locally). Review found the production path still sent text segment refs instead of real media. July 2 to 20 fixed it: real media attached, auto-detected media type, resample loop, real call counting, all four source kinds, timeout wiring, granular progress, acceptance tests, a manual staging script. Result: 86 tests; commit d3383e8 (about 1,892 insertions) on branch ENG-39.
- **Status:** merged into main (confirmed Oct 8, 2026). Say "merged" on resumes and the website, not "shipped to production", since deployment is not something I can speak to.

### ENG-62: In-app notification framework

- **Why:** pipeline work is async, so after upload a video can be ingesting, processing, ready, or exported while the UI looks idle. V1 is an in-app inbox and bell only (no email, push, websockets, or admin UI).
- **Schema:** notifications (id, nullable user_id, type, title, message, link_url, metadata, created_at, expires_at) with a unique index on user_id, type, and metadata video_id to block duplicates; notification_reads stores per-user read_at so reading a global announcement does not hide it for others. Migration: dbscripts/2026.3.3_notifications.sql.
- **API:** GET /api/notifications, POST /api/notifications/{id}/read, POST /api/notifications/read-all, and admin-only POST /api/notifications. Six types: product_update, feature_update, video_processing_ready, video_processing_failed, export_ready, export_failed. Auth0 maps to internal users.id; users never see others' notices.
- **Hooks:** fire-and-forget emit helpers so a failed insert never fails ingest or export; wired into v1 ingest, v2 ingest, the V3 orchestrator, and V3 render jobs.
- **Frontend:** dashboard NotificationBell with unread badge, popover, mark one and mark all, deep links, 30-second React Query polling.
- **Output:** commit 5b79098, about 1,476 lines added across 17 files, tests for API, emit helpers, bell, and header. PR #42 opened.
- **Status:** PR #42 merged, and Jira ENG-62 moved from In Review to Done (resolution Done) on Aug 20, 2026, per Rick Chen's Jira update. Say "merged", not "shipped to production".

### What I learned

- How production ML systems connect frontend, APIs, workers, queues, databases, and storage.
- Embeddings and vector search (Qdrant), and that the pipeline uses off-the-shelf models (bge-base-en-v1.5, Whisper small, CLAP, VideoMAE, YAMNet tags), not fine-tuned ones.
- Migrations, idempotency, API scoping, and testing without live services using fake providers.
- Early workshops: on June 2 I joined the user story and user flow workshop for the website redesign and worked with Avery on the video processing flow (upload or link input, credit checks, clip length selection, processing-time messages). Learned how personas (vloggers, editors, creators) guide product decisions.

## IDX Exchange (Data Science Intern, Jun to Aug 2026, Remote)

Goal: predict the close (sale) price of California single-family homes from CRMLS MLS data. Mentor: Aidan. Each intern built an independent pipeline against shared rules: chronological split (no shuffling), no ListPrice or OriginalListPrice (target leakage), and R2 (log and dollar), MAPE, and MdAPE as metrics. MdAPE is the headline metric because ultra-luxury sales distort MAPE and dollar R2. Repo: vdkarthikeya/idx-summer2026.

### Final result

XGBoost (400 trees, depth 8, learning rate 0.05, seed 42), 10 features, tested on June 2026 (train Nov 2025 to May 2026): R2 log 0.9266, R2 dollar 0.8787, MAPE 12.33%, MdAPE 8.64%.

### Week by week

- **Weeks 1 and 2, setup and exploration:** downloaded 7 to 8 months of CRMLS sold data over FTP; filtered to Residential / SingleFamilyResidence (143K+ raw rows to about 71K); missingness audit of 68 fields; picked core features (LivingArea, bedrooms, bathrooms, LotSizeSquareFeet, YearBuilt, latitude, longitude, CloseDate). Caught a variable typo (sf vs sfr) that had saved an unfiltered file.
- **Week 3, preprocessing:** dropped high-missingness columns and zero or garbage rows, capped LotSize (99.9th percentile) and GarageSpaces, filled missing GarageSpaces with 0, dropped implausible prices, log1p target, first chronological split (59,316 train, 12,000 test).
- **Model types compared (repo README, checked Nov 29, 2026):** four: Linear Regression, Decision Tree, Random Forest and XGBoost.
- **Weeks 4 and 5, the leakage fix:** first Linear Regression had dollar R2 of -4,646.95. Cause: outlier thresholds were computed on train and test combined before the split. Fix: split first, compute every threshold on train only, freeze, then apply to test. Dollar R2 went to -0.38 and MAPE fell from 47.75% to 37.86%. Random Forest then became best (R2 dollar 0.854, MdAPE 8.77%).
- **Week 6, rolling-origin shift and features:** moved the cutoff forward one month. Added bed_bath_ratio and property_age (negligible effect). Added school_district_encoded: spatial join of 937 CA school districts, overlap duplicates resolved by first match, about 34 train and 4 test properties marked Unknown, 5-fold out-of-fold target encoding on train and a frozen lookup on test. Linear Regression MdAPE went from 29.27% to 14.58%; Random Forest was roughly neutral.
- **Week 7, XGBoost:** tested three configs against Random Forest (MdAPE 8.73%): v1 300 trees depth 6 lr 0.1 gave 9.01%; v2 600 trees depth 6 lr 0.05 gave 8.89%; v3 400 trees depth 8 lr 0.05 gave 8.64%. Depth mattered more than learning rate.
- **Week 8, evaluation:** retrained from scratch and matched results exactly (reproducibility). By price quintile, MdAPE ranged from 6.48% (Q2, $575K to $800K) to 12.95% (Q5, $1.65M to $9M). Of 937 districts, 161 had at least 20 test homes; worst were low-volume coastal and resort markets (12 to 21%), best were high-volume suburbs (3.6 to 5%). The 15 worst districts were not just luxury (Q5 33%, Q1 24%), so the two findings are independent. Saved metrics_summary.csv.
- **Week 9:** optional Streamlit app, skipped. **Week 10:** documentation. **Weeks 11 and 12:** presentations.

## Teaching, fellowship, and current roles

### CDSS 198 Transfer Seminar, Undergraduate Course Staff (Tutor), Aug 2026 to Dec 2026 (ended; not continuing in Spring 2027)

- Attend both weekly class meetings (Tuesdays and Wednesdays) to help student study groups work through material.
- Hold review sessions before exams for lower-division CS and data science courses, including CS 61A and Data 8.
- Create worksheets for the seminar's study sessions, hold weekly office hours, and give on-demand tutoring.
- Attend weekly staff meetings with the course supervisor to give feedback on student progress.

### CDSS 198 Careers in Data Science and Computing, Undergraduate Course Staff (Reader), Aug 2026 to present

- Facilitate group discussions and activities for a weekly seminar for CDSS undergraduates.
- Give feedback on development plans, resumes, and cover letters.
- Research and post job and internship listings on Ed Discussion, and help coordinate alumni and industry guest visits and CDSS Industry Nexus events.

### Fung Fellow, Health + Innovation track, Aug 2026 to Dec 2026

- Selected for Berkeley's Fung Fellowship, which builds digital public-health tools with industry and community partners using human-centered design.
- Placed on the team for The After Collective: a free, science-backed, trauma-informed AI recovery coach for disaster survivors, built with researchers at Stanford's Department of Psychiatry and Center for AI for Mental Health. It helps survivors complete recovery tasks such as room-by-room inventories of lost belongings for insurance or FEMA.
- Key challenges: context-aware recovery support, safe and private AI use, and agentic AI that carries out tasks end to end.

**Update Oct 6, 2026: user research and documentation.**

- Reached out to real wildfire survivors and interviewed them to learn what they experienced, which tools they relied on, and where they got their information, so the team understands who we are building for.
- Organized the team's documentation, from the canonical doc to weekly updates and test documentation.

**Update Oct 15, 2026: what I did, pulled from the team's Drive docs (Weekly Shipped Log, Canonical, Partner Meeting Notes, Build + Learn).**

- Project focus so far: after a wildfire, the person who runs the household's insurance claim. Insurance was the hardest practical problem in 2 of our first 3 interviews. The team's current bullseye is a Palisades homeowner interviewed Oct 12 who spent months disputing his claim after conflicting advice from adjusters and advisers.
- User research: contacted two wildfire survivors, scheduled the interviews, drafted the interview questions, and conducted interviews with both (Oct 3). Led the Oct 12 interview with a Pacific Palisades survivor, real estate broker, and recovery-group board member. Four interviews documented in total (3 on Oct 3, 1 on Oct 12).
- Partner work: attended the Sep 24 kickoff, the Oct 1 product deep dive, the product demo (asked questions about the product), and the Oct 8 check-in on the Build and Learn assignment, recruiting, and the beta plan. Sent the early scheduling emails to the partner.
- Product speccing: lined up and joined two working sessions with Abhi (Oct 12 and 13) on how TAC takes a feature from user feedback to a spec and a build (question catalog of about 418 questions, a curation-import wizard built with Cursor). Wrote both up in the Partner Meeting Notes and Running Notes. Next: run simulator tests on the new catalog items and note gaps and ideas ahead of the beta.
- Team operations: DRI of the week for Week 7 (Oct 12) and the Build and Learn assignment. Set up and formatted the team folder, then kept the Running Notes, Canonical doc, interview notes, partner meeting notes, and Weekly Status Updates current; moved the Running Notes, Canonical doc, and Weekly Status Updates into Google Docs.
- Midpoint prep: with Sabrina and Peggy, built the five-slide discovery read-out and supporting few-pager for the Oct 19 to 20 midpoint, and updated all documentation to match the new bullseye.
- Accuracy notes: concepts in Build and Learn (Claim Roadmap, AfterVerify, Help That Fits) are early and not yet tested with real users, so nothing here is a result. The curation pilots in TAC staging (ALE and Section 16 question sets) were Peggy's work with Abhi, not mine. The shipped log says I conducted two Oct 3 interviews while the Canonical timeline words it loosely; the shipped log is the safer source.

**Update Oct 21, 2026: my part and what is not built.**

- The team found insurance was a pain point shared across survivor interviews and came up with 3 AI-assisted solution ideas. My own part is a checklist tool that gives each survivor a needs-based checklist, one step at a time.
- I have met with project partners and attended a demo on using AI tools to build features, but I have not built any features yet.
- Update Oct 28, 2026: seven interviews documented through Oct 22 (Oct 3 x3, Oct 12, Oct 16, Oct 18, Oct 22). Led the Oct 12 and Oct 16 interviews. Interviewees on Oct 16, 18, and 22 gave early reactions to the three concepts (claim steps, resource evaluation, service-fit checks). Joined the Oct 13 product speccing session and took the action item to test the partner's recovery coach for gaps and feature ideas before its beta.
- Drive check Oct 28, 2026 (Weekly Shipped Log, Research Plan, midpoint read-out deck, Oct 22 interview notes): the shipped log lists me as DRI of the week for Weeks 5 to 8 (Sep 28, Oct 5, Oct 12, Oct 19), not only Week 7. My Week 8 row in the log is still blank, so nothing is claimed for that week beyond being DRI.
- Midpoint read-out: the five-slide deck (Sabrina, Peggy and me) has a speaker script where I open with the hook slide, the Palisades homeowner's "frozen into immobility" quote and the bullseye (the person who runs the household's insurance claim after a California wildfire). The deck says six interviews and two concept walkthroughs. The shipped log schedules the partner meeting for the read-out on Oct 26, so do not claim it was presented to the partner unless I confirm.
- Oct 22 interview (Eaton Fire resident, Dawn): Peggy was the interviewer and Sabrina took notes; my role is not recorded. Do not say I led or attended it. Her reactions: favored Claim Roadmap or AfterVerify, and questioned Help That Fits and vendor reliability. Proposed team next step: have an insurance professional review the claims checklist.

**Update Nov 14, 2026: Fung status, refreshed from the team's docs, the Next Step repo and the progress message from the Fung project.** The After Collective (TAC) is our mentor, so phrase it that way on the resume and website.

- Role: DRI of the week for Weeks 5 to 9 and Week 11 (shipped log). Ran or led 3 of the 5 Bet 2 sessions (Derek, Jack, Sohan). Led interviews on Oct 12 (Palisades homeowner), Oct 16 (Sohan), Nov 5 (broker Megan Glasson) and Nov 6 (Jessica Rogers, with a live demo). Documentation owner. Joined the two speccing sessions with Abhi (Oct 12 and 13). Built the Next Step v2 artifact and the hosted site, and drafted the Bet 3 doc. This replaces the older "four interviews documented in total" line, which is out of date.
- Bets: Bet 1 not supported (0 of 4 scored). Bet 2 not supported (0 of 5). Bet 3 is untested: it needs 3 of 5 new users to reach a letter with one correct ask, unassisted, in 10 minutes. The Nov 13 session with Annie Barbour failed because of Zoom screen sharing, and no Bet 3 sessions have been run. The team settled on the core verb "Ask" on Nov 10, after David pointed out that "trust" is not a verb.
- Next Step is the prototype, listed as its own project below. I rebuilt its start screen around the letter after users did not find the reply helper on their own. On Nov 20, 2026 I also had chat replies set to stream and the prompt trimmed to the matching source notes (details in the Next Step entry).
- Accuracy notes: no outcomes are claimed. The Bet 3 doc and the canonical doc still say "not built yet", which is stale (the prototype is live), so the repo is the safer source. A few people who help survivors have reviewed the prototype and given feedback; no professional has formally reviewed it. Say "mentorship from TAC", not "built for TAC" or "TAC's product".

**Update Nov 29, 2026: corrected role (stated by me), with numbers from the team's Drive docs. This replaces older wording above where they disagree.**

- Who we are: I am a student in the Fung Fellowship's Health + Innovation track, on a team of 3 students (Sabrina Shi, Peggy Pei-Yu Chao and me). We are partnered with The After Collective (TAC), a nonprofit helping wildfire survivors. We are building a prototype, Next Step, that helps survivors with insurance. We receive guidance from TAC, but the work is done by us. "Partnered with" is correct wording; the Nov 14 rule to say only "mentor" is dropped.
- What the team did: held interviews and talked to survivors, insurers, adjusters and others, and iterated on the prototype from their feedback.
- My role: leading interviews; handling the technical side of the prototype (building the website and backend, hosting, the GitHub repo); implementing and integrating feedback; serving as DRI, which means keeping the project moving; keeping the documentation that tells our course facilitators (professors, TAs) and the TAC team how we are progressing; and proactively sharing updates about my team in class.
- Counts from my rows in the shipped log: Led 6 interviews (Oct 3 two, one of them teammate Sabrina about a house fire; Oct 12 Michael Edlen; Oct 16 Sohan Govindaraju; Nov 5 Megan Glasson, a commercial broker; Nov 6 Jessica Rogers, recovery group leader and survivor) and 4 prototype sessions (Derek, Jack, Sohan, and Philip Sanov, a policyholder trial lawyer). Teammates led the adjuster interviews, so say the team talked to adjusters, not that I led those.
- DRI: I describe myself as DRI through the project. The shipped log names me for Weeks 5 to 9 and 11 and Sabrina for Weeks 3, 4 and 10, names nobody for 12 and 13, and the canonical doc lists both of us. Say "a DRI" and give no week count until I settle it.
- The Oct 26 midpoint read-out was presented to Adrienne and Abhi of TAC by the team, including me (shipped log).
- Bet 3 was closed Nov 25 as a win by team decision, 3 of 4 sessions on a relaxed standard. Not a resume claim. TAC handover and final presentation are Dec 8, 2026.

### CS 61A Undergraduate Course Staff (UCS1), Jun to Aug 2026

- Course staff for Berkeley's intro CS course in Python, SQL, and Scheme.
- Taught 4 weekly exam-prep sections, held office hours, and handled regrade requests and extension approvals.
- Helped write midterm and final exam questions, led final review sessions, and helped review two assignments.
- Accuracy note: 200+ students is the total class size, not my personal caseload. Do not mention Gradescope autograders.
- Sections and review work were in Python, Scheme, and SQL. Reinforced data structures like linked lists, trees, lists, and dictionaries, plus recursion, OOP, Scheme (tail calls, macros, cons/list/append), and SQL joins and aggregation (GROUP BY, HAVING vs WHERE). Hand-traced code with real numbers.
- Tailoring rule: keep the CS 61A resume bullet as written (taught 4 weekly exam-prep sections in Python, Scheme, and SQL, reinforcing linked lists, trees, lists, and dictionaries, held office hours, helped write midterm and final questions). Do not rewrite it.

### CSM Junior Mentor, CS 88 / DATA C88C, Sep 2026 to present

- Teach one weekly Transfer Affinity section, reviewing the previous week's concepts and practice problems.

- Signed up for the Socials task force within CSM exec.

### CDSS Dean's Cabinet, Transfer Representative, Fall 2026 to present

- Member of the cabinet. Met with the associate dean and other CDSS faculty and program leads to discuss broad issues around the data science major. Nothing I changed or shipped yet, so keep this to one line on resumes and the website: member of the cabinet.

- Raised at the cabinet that community colleges lack articulated lower-division courses, so transfers retake them at Berkeley and lose time to explore opportunities. Narges agreed transfers should be able to start upper-division courses on arrival. This was a conversation, not a change I made yet.

## Projects

### Hindsight (Cal Hacks 13.0, Oct 2026, team project)
Stack: Claude, FastAPI (Python), React, TypeScript, Vite, Supabase, Apify, Factory Droid SDK, ASSIST, Render. Repo: Cal-Hacks-2026/Hindsight.
- A transfer planner for California community college students: shows which classes count toward a major using official ASSIST agreements, a plan for every term, GE progress, a class schedule view, campus opportunities, and an Ask panel. Every answer cites its source.
- My part: helped come up with the product idea, features, and vision, and gave feedback on how the interface could improve and how more useful features could be added. The team built it with Claude. I did not write the matcher or planner code.
- Grounded data: a Factory Droid agent starts the Apify scraper that pulls campus events and opportunities from real pages, so nothing is generated without evidence. Credit matching is deterministic code against ASSIST data, not a model guess.
- Team: Atishay (product, design, engineering), Amaan, Shiv (admissions input), and me. Built over the 3-day hackathon, splitting work by phase and leaving time to test with real users.
- Technical design (from the repo README, DECISIONS.md and tests; the team's system, not code I wrote): academic decisions come from deterministic code, not a model. A matcher handles course groups, alternatives, sequence rules, minimum grades, in-progress courses and agreement years, and flags renumbered or ambiguous courses; a planner schedules remaining major courses around prerequisites; GE progress checks each course against the college's Cal-GETC or IGETC list for the year it was taken. Claude only reads transcripts and class schedules (the student confirms every row), writes opportunity explanations and the University guide, and answers questions with numbered source citations that code validates.
- Grounding checks: a University guide item is dropped unless its quote appears on the cited page; missing dates stay empty; every listing links to its source page. Requirements come from the SJSU 2025-26 catalog; unclear items are marked for review instead of guessed.
- Droid agent: the Factory Droid SDK runs a background service that scans campus sources every two hours, ranks results and writes alerts. If a source returns nothing, Droid may repair only that source's extractor script, with a per-run patch budget; shell and web access are denied, repairs run in a sandboxed process without keys, and every plan, patch and result is logged to an events table.
- Design choices: no school is named in code (a campus registry file per school holds school-specific data); Apify's existing Cheerio Scraper Actor is used instead of building a custom one; all students get credits, GE and community-college terms, but only SJSU Data Science and Economics have a full plan, University guide and opportunities feed.
- Scale: about 28K lines of Python and TypeScript, with 450+ API tests and 24 agent tests. Atishay was the only coder and ran parallel Claude Code sessions; I did not write the code.
- Accuracy notes: no award or result is claimed. Do not say I built the backend, matcher, planner or agent. Say "co-designed" and describe the system as the team's.

**Update Nov 2, 2026: numbers from the repo (README, AUDIT.md of Oct 24, git log) and what each one can honestly say.**

- Team and time: team of 4 (Atishay, Amaan, Shiv, me), built over the Oct 23 to 25 hackathon. 140 commits in the repo (121 Atishay, 19 Shiv; none under my name, since my part was product and testing).
- Testing: the team's audit ran 12 student scenarios end to end (freshman, other community colleges, UC Berkeley target, part-time, messy grades and repeats, already at SJSU, bad uploads, mobile). On the baseline De Anza to SJSU scenario, 17 of 17 courses were read correctly from the transcript, and year-of-course matching caught 3 credits the current agreement would have missed. CORRECTION: those transcripts are FICTIONAL test documents (watermarked SAMPLE, TEST DATA), not real students. Say "12 fictional student scenarios" or "a sample transcript", never "real transcript".
- Audit also lists what does not work yet: no path for an incoming freshman without a file, and other community colleges and UC Berkeley or UCLA are locked in the UI (the backend matches Foothill, Mission and Berkeley). Full plan, University guide and opportunities feed exist only for SJSU Data Science and Economics.
- Data: ASSIST snapshot holds 116 community colleges, 61 universities and 116 agreements. Radar uses 12 scraped sources; one Droid run stored 197 SJSU listings in 44 seconds with all 6 SJSU sources healthy; scans run every 2 hours. The audit used about 30 Claude calls.
- Safe for a resume (mine to explain): 3-day hackathon, team of 4, and the 12 fictional-scenario test with 17/17 courses on the sample transcript, worded as the team's testing. Keep lines of code, test counts, commit counts and ASSIST coverage off the resume, because they imply code or coverage I did not write or that is not fully built.
- User testing (stated by me, Nov 2, 2026): 10 real users tested the product and gave positive feedback, saying it would have helped them when they were going through their own transfer. This is the real-user number for the resume: say "10 transfer students tested it" and describe the feedback in words (positive, would have helped during transfer). There is no score or percentage, so do not invent one. \[MISSING\] Whether I ran those sessions myself, whether they were all community college transfer students, and how many real test transcripts we collected (plan said 3 to 5), to be ready for follow-up questions.

### Next Step (Fung Fellowship prototype, Nov 2026, team project)

**Current state, checked Nov 29, 2026 (repo README, main branch, running log). It replaces older numbers and design notes below.** Rebuilt Nov 26, 2026 as the Desk: a chat beside a live letter, plus a call sheet, a visit sheet, a Record page, dark mode, PDF download and a landing page. Screens are in English and Spanish; letters to the insurer stay in English with a checked Spanish copy. Chinese is no longer offered, so do not say 3 languages. The automated browser suite has 443 checks. The model is still hosted Llama 3.3 70B on Cloudflare Workers AI; answers use cited source notes, and the server strips citation numbers that are not allowed. The main branch has 58 commits. Most commits carry a Claude co-author line (57 of 59 on the local branch): I directed and reviewed AI-assisted code. "Built" is fine; be ready to explain the design, and never claim I wrote every line by hand. The Nov 20 numbers (129 checks, 15 notes, 28 commits, 30% prompt cut) describe the earlier version; keep them off resumes.

Stack: plain HTML, CSS and JavaScript (no build step), Cloudflare Pages with Pages Functions, Cloudflare Workers AI. Live site: https://next-step-2fg.pages.dev. Repo: nextstep-wildfire/next-step (public as of Nov 14, 2026; 28 commits as of Nov 20, 2026: 27 mine, plus the Nov 20 speed update, commit 962452a, which I directed and Claude wrote).

- What it is: a free website that helps California wildfire survivors write one clear letter to their insurer. A chat gives answers tied to numbered source notes, and a letter builder drafts the letter in English, Spanish or Chinese. Built through the Fung Fellowship with mentorship from TAC.
- How it works: the AI is a hosted model (Llama 3.3 70B on Cloudflare Workers AI, with an optional smaller model and an optional Anthropic key path), not a model I trained. Answers are grounded in 15 numbered source notes in sources.json, and the server strips any citation number that does not exist or that the model was not shown. Prompts live on the server. Since Nov 20, 2026 chat replies stream, so words appear as the model writes them (the server holds back the ACTION line and any half-written or unknown source number), and on the free model each question sends only the source notes that match the last two things the person typed (12 topic patterns, with note [2] always included; vague, non-English or 9-plus-note matches send all 15). On the optional paid Anthropic path all notes are sent and the fixed part of the prompt is marked for caching; that path is implemented but untested against the real API. Repeat-answer caching was skipped on purpose (identical requests are rare and it would mean storing survivors' text on the server). Letters and message explanations are unchanged and still arrive all at once. Nothing is stored server-side: chats, letters and the contact log stay in the browser's localStorage.
- Limits and testing: the free tier is 10,000 Workers AI neurons a day. At published prices and about 90 output tokens that was about 109 chat replies a day before the speed update, and about 142 to 158 after (computed, not measured; letters and explanations use their own tokens). A browser test script (tests/run.mjs, 129 checks, all passing Nov 20, 2026; the README said 34 before it was corrected) and a dev server with a mock AI cover the app. The source notes were last updated Nov 7, 2026.
- Numbers (counted from the repo Nov 20, 2026, after the speed update): about 3,400 lines of JavaScript, HTML, CSS and JSON including tests and the dev server (1,454 in app.js, 578 in lib/core.js), 15 numbered source notes, 3 letter languages (English, Spanish, Chinese), 129 browser checks, 28 commits. Resume bullets may use these.
- Speed update numbers (Nov 20, 2026). Measured with the exact Llama 3 tokenizer on my own mix of 30 test questions: the chat prompt went from 2,761 to 1,941 tokens on average (29.7% fewer); the 23 questions that match a topic went from 2,762 to 1,681 (39.1% fewer, a range of 26.2% to 49.0%); the 7 vague or non-English questions are 1.2% larger (about 34 tokens) because they still send all 15 notes. The 23 and 7 split is my choice, not real visitor traffic. Measured with a mock model set to Cloudflare's published speed (3.84 s to the first token, 48.9 tokens per second), a 70-token reply showed its first words at 3,851 ms against 5,277 ms for the whole answer before, which is 1.43 s (27%) earlier; the new code added 0.4 ms before the first words and 23.7 ms at the end, and about 0.015 ms to select notes. Streaming does not make the last word arrive sooner. A typical reply is about 60 tokens, so the blank wait before words appear drops from about 5.07 s to 3.84 s (24%); longer replies save more. Not measured: how much the shorter prompt speeds up the first word on the live site (between 0 and 1.5 s), real speed on the deployment, and the paid path; all timing here rests on a published benchmark, not on my site. Say "streams its replies and sends only the relevant source notes" and do not quote a time saving for the live site until it is timed in the browser.
- My part: handled the technical side (site, backend, hosting, GitHub repo, integrating feedback) and led user sessions. Sabrina and Peggy are teammates; say the team where the work was shared. Say "hosted model" for the AI.
- Accuracy notes: it is a student prototype, not legal or insurance advice. Say "grounded chat and letter generation on a hosted model", never "trained" or "ML model". No outcomes are claimed, and Bet 3 is untested. The note selector is keyword based, so a question that needs a note the keywords missed gets less to work from (the model is told it has only some notes); live spot tests of answer quality are still to do. A few people who help survivors reviewed the prototype informally; the facts in the source notes have not had a formal expert check.

### Resume Tailor (personal tool, Oct 2026, updated Nov 20, 2026)
Stack: Python, FastAPI, LaTeX, Claude API, pytest. Repo: resume-tailor (https://github.com/vdkarthikeya/resume-tailor).
- A tool that takes a job link or pasted description and produces a tailored one-page PDF from my own LaTeX resumes. Four base resumes (SWE, DS, ML, PM); it picks the best one for the job.
- I defined the problem (tailoring every application by hand took too long), the rules it must follow, and the checks, and I review and test it. I should be able to explain the design in an interview.
- Safety design: my LaTeX is never regenerated; only bullet text, skills lines, coursework and project choices are replaced. Every rewritten bullet must carry verbatim quotes from this Master Doc, numbers must already exist in it, and banned claims are rejected. A rejected edit falls back to the original bullet.
- Checks: compiles the PDF and enforces one page, an ATS keyword and parse check, a diff review panel, and an application tracker that logs each application to a Google Sheet and saves the PDF to Drive.
- Nov 20, 2026 update (queue and speed): a batch queue takes up to 25 jobs (pasted text or just a link) and runs 3 at a time on worker threads (set by RESUME_WORKERS); one failed job does not stop the others, and waiting jobs can be cancelled. The Claude API prompt was reordered so the long unchanging part (project bank, courses, this Master Doc, the base resume) comes first and can be cached, and the job text comes last. Unchanged bullets and approved project bullets come back as ids instead of full text, the locked CS 61A entry is not sent, base-resume picking skips the model when one role clearly wins on keywords (otherwise a small model decides), and retries are capped at 2. Each run records timings per stage. Numbers (measured Nov 20, 2026, dry-run mode with no model calls, LaTeX only): 8 jobs took 2.52 s with 1 worker and 1.33 s with 3 workers, which is 1.9x faster and 47% less wall time. The prompt is about 91,000 characters (roughly 22,700 tokens) per tailoring call; 92% of it is the shared prefix (97% with the base resume), so up to that share can be served from the API cache, where before none could. A job used to make up to 4 large model calls (typically 3) and now makes at most 2 tailoring calls plus a free or small-model pick. Second measurement (Nov 20, 2026, real LaTeX builds, simulated model delay of 6 s per call, 6 jobs): 47.1 s with 1 worker and 16.2 s with 3 workers, which is 2.9x faster and 66% less wall time, matching the estimate of about 67%. The prompt text per call grew from about 82,000 to about 86,300 characters (+5%) because the bank bullets now carry ids, but 92% of it is cacheable. The model's answer holds at most about 1,200 to 1,400 characters of experience bullets and 650 to 1,060 of project bullets per base resume, so shorter answers save only a few seconds. Tests went from 55 to 77 and endpoints from 8 to 15. Not measured yet: real seconds saved per job with the live model, so say 'on 8 test jobs' and do not quote a speedup for real runs.
- Nov 20, 2026 update (page): finished PDFs download automatically, a notification bell shows finished jobs (optional desktop alert and sound), each finished queue row shows a Tracked or Not tracked tag and an Add to tracker button, and the page is three columns (input and queue, PDF with the tracker bar, results). 77 pytest tests cover it, including parallel runs, a failed job, cancel and an end-to-end batch with a real PDF.
- Nov 20, 2026 update (more features): failed or cancelled queue rows have a Retry button; an optional switch logs each finished resume to the tracker automatically (skipping company and role pairs already logged, and the Add to tracker button asks before logging a duplicate); the queue is saved to disk so a restart does not lose finished rows (jobs that were running show as interrupted and can be retried); a link whose page is only a JavaScript loader is refused instead of tailored from nothing; each finished resume gets a short cover email draft built only from the job text and what is on the PDF (no model call); and scripts/sync_check.py checks the bank, the base resumes, this Master Doc copy and the website repo against each other, run as a test.
- Accuracy notes: personal tool, not a product with users. Do not claim I wrote all the code. Resume bullets may use these numbers: 25 jobs per batch, 3 workers, 8 test jobs took 47% less time (2.52 s to 1.33 s, mocked model; 1.9x is the same result), a simulated 6 s model call cut 6 jobs by 66%, 92% of about 22,700 prompt tokens cacheable, 77 tests, 4 base resumes. Label the speedup as test jobs, not real runs, until scripts/bench_queue.py is run with the live model.

### SightLine (project in the Open Projects club; I am on SightLine's ML team, Fall 2026, in progress)

**Corrected Nov 29, 2026 (stated by me).** Open Projects is a club. SightLine is a project in that club. I am on the ML team for SightLine, not on an "Open Projects ML team". Use: "On the ML team for SightLine, a project in the Open Projects club". GitHub check the same day: PR #15 (SIG-63) and PR #16 (SIG-22) both merged to main on Nov 14, 2026, so every older note below saying opened, not merged, or say "building" for these two stages is out of date. Say "built" and "merged to main" for them, never shipped or deployed; the app itself is still being built. Other teammates wrote the YOLO scoring, the CLIP clustering (PR #3), the scoring worker and other scoring versions.

Resume title rule (Nov 16, 2026, corrected Nov 29, 2026): the project title is just "SightLine"; the first bullet says I am on the ML team for SightLine, a project in the Open Projects club.

Resume wording (Nov 16, 2026): the ML resume now says I built the CLIP ViT-B/32 embedding stage in PyTorch and OpenCV (about 0.4 seconds per clip on a CPU) and a scoring stage that blends CLIP prompts, novelty and sharpness with MMR. Both PRs merged to main on Nov 14, 2026. No Spearman or recall numbers on the resume, since the ratings were drafted from contact sheets.

Stack: Python, PyTorch, OpenCV, YOLO (team stack; not in my own pipelines), OpenCLIP (open_clip). Repo: sightline-ml-public. Resume heading lists Python, PyTorch, OpenCV, OpenCLIP, with no "in progress" tag (Nov 18, 2026).

- A mobile app that connects to Meta Ray-Ban glasses, captures audio and video through the day, and outputs a 60-second edited recap.
- ML pipeline: pull footage, split into clips, rank clips with multimodal models on audio and visual cues, assemble the top clips through automated video rendering. The ML team builds and fine-tunes computer vision and audio scoring models.
- Works alongside the iOS team (app and Meta Wearables SDK) and the backend team (FastAPI, Supabase, Docker, orchestration, final assembly).

**Update Oct 6, 2026: PM meeting (ideas I pitched, not built yet).** These were proposals when pitched; see the Oct 29 update below for what has since become a ticket.

- Use the CLIP model to sample frames from many short (about 5 second) clips and get an embedding for each. Visually similar clips land close together, so clustering them by location and scene gives a recap that covers everything in the day, not just one moment.
- Keep a list of descriptive phrases, turn them into vectors with CLIP's text encoder, and use them as blueprints: clips whose embeddings are very close to a phrase get priority in the recap.
- Note: the model I called "flip model" out loud is CLIP (confirmed Oct 15, 2026).

**Update Oct 29, 2026: Linear tickets (SightLine workspace).** The CLIP embedding idea above is now a real ticket assigned to me, so the embedding step may go on the resume as work in progress. The text-prompt scoring idea and everything past the embedding step stay off the resume until they exist.

- SIG-22, ML Build #1: CLIP Clip Embedding Pipeline. Status Done as of Nov 14, 2026 (started Oct 14, 2026); PR #16 merged to main Nov 14, 2026 (checked on GitHub Nov 29; see the correction at the top of this section). The script samples N evenly spaced frames from each 5-second clip, runs each frame through a pretrained CLIP model (ViT-B/32 via open_clip or Hugging Face transformers), averages the frame embeddings, L2-normalizes them into one vector per clip, and saves the output keyed by clip_id. Deliverables: the script, the embeddings file for the shared test set (about 30 to 50 clips from one day), and a README with timing and nearest-neighbor sanity checks. Built with open_clip, ViT-B-32, LAION weights (laion2b_s34b_b79k); results are in the Nov 14 update below.
- SIG-14, ML Research #1: Done (Oct 6, 2026). Written research on how to go from many 5-second clips to one 60-second recap, one chosen model or step in depth, and what public datasets and compute it needs. Research only, no code.
- SIG-63, ML Scoring Pipeline MVP: assigned, Todo (created Oct 27, 2026). Scores every 5-second window from 0 to 1, evaluated with Spearman correlation and top-10 recall against a filmer's ground-truth ratings. Three people have the same ticket and the versions are compared. Not started, so no results or claims.
- SIG-39, ML Test Clip: assigned, Todo. Filming test clips with the Meta glasses for the team. Not done.

**Update Nov 4, 2026: resume wording.** SIG-63 (ML Scoring Pipeline MVP) is now In Progress (started Nov 3); no results or accuracy numbers yet, so none go on the resume. Resume bullets name CLIP ViT-B/32, PyTorch, OpenCV and cosine-similarity neighbor checks for the SIG-22 embedding stage, worded as "building" until SIG-22 is Done. Not yet confirmed: which CLIP library I used and whether the neighbor and timing checks are finished.

**Update Nov 14, 2026: SIG-22 and SIG-63 finished (Linear, SightLine workspace).** Both tickets are marked Done, and both PRs (#15, #16) were merged to main on Nov 14, 2026 (confirmed on GitHub). Say "built" and "merged", not "PR opened" and not "shipped".

- SIG-22, CLIP embedding pipeline (PR #16, branch ml/clip-embeddings, folder ml/models/clip_embeddings/). Takes 4 frames per 5-second clip from the centre of 4 equal slices, encodes them with ViT-B-32 through open_clip (LAION weights), averages and L2-normalizes them into one 512-number vector per clip, and saves embeddings.npy plus index.csv keyed by clip_id. Run on 40 first-person phone clips of one building, on an M2 Pro CPU: 0.398 s per clip (15.9 s for all 40), 1419 MB peak memory. A full day of about 5,000 clips would take roughly 35 minutes, about half of it video decoding. Nearest-neighbour check on 3 clips: neighbours mostly share the scene, but the embedding also reacts to motion blur and close framing. Limits I wrote down: averaging frames loses order, the test set is one building, and time of day is not encoded.
- SIG-63, ML Scoring Pipeline MVP (PR #15, branch ml/scoring-karthik, folder ml/scoring_karthik/). Three people had this same ticket and worked separately; the team compares the versions on Tuesday and combines the best ideas. Mine scores every 5-second window from 0 to 1 using three signals: CLIP good and boring text prompts, novelty against the day's average, and sharpness. Each is converted to a percentile rank and blended with weights from config.yaml (0.5, 0.2, 0.3), then an MMR step picks a varied 12-window preview recap.
- SIG-63 results, on 3 videos (3.4 minutes, 41 windows, 12 picked), M2 Pro CPU: Spearman 0.893 against the ratings, top-10 recall 9 of 10, runtime 86.6 s without the stitched recap (about 25.6 s per minute of footage) and 209.7 s with it. Accuracy note: the ratings and top-10 moments were drafted from contact sheets, not by the person who filmed, so these numbers are indicative only until the SIG-62 ground-truth footage exists. Do not present 0.893 or 9 of 10 as validated accuracy.
- SIG-63 known flaws: repeated near-duplicate picks of the same flyer board, filler windows from a weak hallway video, no audio in the recap, and most runtime spent on video handling rather than the models. Next steps I listed: group windows into events and cap picks per event, cut video-handling time, add people and speech signals and tune weights on SIG-62 truth.
- Other tickets: SIG-14, ML Research #1 (Week 1) Done Oct 7, 2026. SIG-74, Score how good a recap is (Weeks 6-8) is Todo. SIG-39, ML Test Clip, was canceled.
- Accuracy note: the embedding step and CLIP text-prompt scoring now exist in the PRs above, so the Oct 29 limit on prompt scoring is out of date. I did not use YOLO or clustering in my own pipelines, so do not claim them as my work. Still say "building" until a PR is merged.

### SB 79 Transit-Oriented Development Analysis (CYPLAN 101, Summer 2026)

Stack: ArcGIS Online, StoryMaps. Two-person group project.

- GIS eligibility engine flagging zoning features in the City of Los Angeles near qualifying transit stops under SB 79 (denser housing near transit). Final layer: 6,413 zoning features (do not state this count on resumes or the site: the StoryMap captions differ). Co-authored with Salvador Regla.
- Each feature characterized against four layers: TCAC/HCD opportunity areas, displacement-risk tracts, CalEnviroScreen 4.0, CAL FIRE fire hazard zones.
- Delivered a research paper, a policy brief, and an interactive StoryMap. I wrote Methods, Results, Discussion (limitations), Abstract, and Appendices.

### Movie Genre Classification (Data Science Society DeCal, Spring 2026, group project)

**Corrected Nov 29, 2026 (stated by me; matches the repo README and class deck).** This was a group project in the Data Science Society (DSS) DeCal. A DeCal is a student-run, for-credit course at UC Berkeley. The team was 5 students: Dominic, Ian, Patrick, Heesung and me. It was collective work, and I took part from the beginning to the end, from the ideation process to testing the models and delivering the presentation to the class. Describe results as the team's ("the team's final model", "helped test"); never imply I did it alone. "Final model": e5-large-v2 on title, tagline and overview, cutoff 3,000, threshold 0.28, Logistic Regression, Macro F1 0.6473 and Micro F1 0.6715 (the notebook's saved results chart, checked Dec 11, 2026; the "matches" note above was wrong). The class deck and the older repo README said 0.6608 and 0.6825, which the notebook does not back, so the resume says 0.65 and never 0.66. The class deck's comparison slide sets that score beside tree-model scores from a different setup (MiniLM, cutoff 2,000, threshold 0.25), so never claim that gap; on the same MiniLM setup Logistic Regression scored 0.545 and took about 1 minute versus about 12 for XGBoost.
Data source (Oct 28, 2026): MovieLens and TMDB (with IMDb metadata fields), not Netflix. Name it just "Movie Genre Classification" on resumes (no brackets in project titles) and mention MovieLens and TMDB in the first bullet.
Stack: Python, PyTorch, SentenceTransformers, scikit-learn, XGBoost, LightGBM. Repo: movie-genre-classification-nlp.
- Multi-label genre prediction on 42K+ MovieLens/TMDB films across 20+ genres. Parsed nested IMDb metadata with regex; engineered log budget and revenue and release-time features.
- Embedded title, tagline, and overview with MiniLM, MPNet, and e5-large-v2; compared Logistic Regression, XGBoost, and LightGBM.
- Handled class imbalance with a genre-frequency cutoff (drop genres under 3,000 films; the notebook's cutoff cell keeps 10 genres, older notes said 14, so state no genre count) and one tuned global decision threshold (0.28). It was NOT per-genre thresholds (those are listed as future work in the repo), so never say "each genre its own cutoff". Macro F1 (the primary metric, so rare genres count equally) ended at 0.6473 (resume: 0.65); Micro F1 0.6715. Do not write 0.66 or 0.68. Note the label set shrank, so the 0.48 and 0.66 are not on identical labels.
- Models used: MiniLM (all-MiniLM-L6-v2), MPNet (all-mpnet-base-v2), e5-large-v2 embeddings; Logistic Regression (OneVsRest), XGBoost, LightGBM. Best: e5-large-v2 on title+tagline+overview with Logistic Regression. The model comparison table (LR 1 min, XGBoost 12 min, LightGBM 6 min; Macro F1 0.545, 0.528, 0.525) was run on MiniLM embeddings.
- Logistic Regression on 1024-dim e5 embeddings beat the boosted trees and trained about 12x faster.

### Housing Price and Assessment Bias

Stack: pandas, NumPy, scikit-learn. Repo: housing-price-assessment-bias-public.

- Linear regression on 200K+ Cook County Assessor records with 15+ engineered features: log square footage, polynomial age and geographic terms, latitude x longitude interactions, one-hot road and garage features.
- Filtered non-arm's-length $1 sales so training mirrored real assessment practice. Test RMSE 0.562 with 4-fold cross-validation.
- Quantified over- and under-estimation across price bands, tying the model to documented inequities in property-tax assessment.

### Email Spam / Ham Classifier

Stack: scikit-learn, pandas, NumPy. Repo: spam-ham-classifier-public.

- 50+ features from raw email text: regex counts (links, punctuation, dollar signs), HTML and subject-line indicators, log length, curated bag-of-words.
- L1-regularized Logistic Regression to keep only informative features, tuned with GridSearchCV and 10-fold cross-validation. 92.1% accuracy on a held-out leaderboard set, weighing precision against recall because false positives cost more.

### California Housing Regression

- Median home value prediction for 20K+ California block groups. Compared Linear Regression and k-Nearest-Neighbors on feature scaling, bias-variance tradeoff, and interpretability versus accuracy.

### Scheme Interpreter (Python)

- Interpreter for a Scheme subset built on a scheme_eval / scheme_apply cycle: lexically scoped environment frames, special forms (define, lambda, if, cond, let, quote, and/or), user-defined and built-in procedures, and tail-call optimization so deep recursion runs in constant stack space.

### Ngordnet (Java)

- Links a WordNet semantic graph with Google NGrams word-frequency data. Adjacency-list graph with recursive DFS and a visited set to find hyponyms; tests cover cycles, self-loops, diamonds, disconnected pieces, deep chains.
- Multi-word queries by set intersection; top-k most popular words in a category, with k=0 returning all hyponyms alphabetically.
- Fixed a bug where synset IDs split across multiple lines were overwritten instead of merged, silently dropping hyponyms.

### Build Your Own World (Java)

- Dungeon crawler on the StdDraw tile engine: explore a procedurally generated world, fight enemies in quiz battles, collect health kits.
- Deterministic seed-based generation: non-overlapping rooms joined by L-shaped hallways along a Kruskal minimum spanning tree so every room is reachable.
- BFS for click-to-move pathfinding (animated shortest path) and enemy chasing; one precomputed BFS distance map for O(1) spawn-distance checks so enemies and items spread evenly.
- Full-screen quiz-battle overlay that preserves world state; save/load stores the seed and move history and replays it to rebuild the exact world.
- Gameplay rules: 5 to 10 enemies and 4 to 8 health packs spawn per world, spread across the map by path distance. Within 14 tiles by path, an enemy takes 2 steps for every 1 step the player takes (it chases along the BFS shortest path). Touching an enemy starts a quiz battle.
- Quiz battle: 100+ one-word trivia questions on CS 61B concepts (Java, linked lists, inheritance, asymptotics, trees, graphs, hashing, sorting) plus 61B course and staff facts. Passive damage is 3 HP per second, a wrong answer costs 10 HP, and one correct answer defeats the enemy (enemy HP 20, correct answer deals 50). Health packs restore 20 HP; 5 lives, with HP restored to 100 on losing a life.
- The question bank was generated with LLM assistance (noted in the QuestionBank.java header) from 61B course material. Be ready to say this if asked.

### LLM Arena Leaderboard (CS 189 Homework 2, Fall 2026)

Stack: Python, scikit-learn, pandas, NumPy, Plotly. Course homework in a staff-provided notebook with fill-in sections; all fill-in work is mine.

- Used the public Arena human-preference battle data from Hugging Face: top 20 LLMs by battle count, about 40K battles (about 26K after removing ties).
- Computed pairwise win fractions and average win rates, then fit a Bradley-Terry model (logistic regression, no intercept, L2) to learn one strength score per LLM. Compared it against win rates on a held-out 20% of battles using log loss.
- Bootstrapped 200 resamples for confidence intervals and confidence-aware ranks.
- Found prompt topics with LSA (TruncatedSVD), K-Means, and a Gaussian mixture model, then compared leaderboards by topic.
- Built a style-controlled leaderboard using response length and bold, header, and list counts.
- Confirmed Nov 10, 2026: I did all of it myself, including the style-controlled leaderboard (Question 7).

### Fashion-MNIST Rotation Robustness (CS 189, Fall 2026)

Stack: Python, scikit-learn (MLPClassifier, MLPRegressor, LinearRegression), NumPy, Plotly, torchvision (loads the dataset). Course homework.

- Fashion-MNIST: 70K 28x28 grayscale clothing images in 10 classes. Trained a 2-layer MLP classifier, and a linear regression that predicts clothing price from image features (RMSE and MAE).
- The secret test set was rotated. Three fixes: train on randomly rotated augmented images; train a regressor that predicts the rotation angle and un-rotate test images before classifying; test-time augmentation.
- [MISSING] Final accuracy numbers for each fix.

### Climate Change Hypothesis Testing (Foundations of Data Science, Data 8 Project 2, Fall 2025)

Stack: Python, NumPy, datascience tables, Matplotlib. Repo: climate-analysis (private). Course project in a staff notebook with fill-in sections; the code, hypotheses and written conclusions are mine.

- A/B test on drought: tested whether EPA-labeled drought years were drier than other years. Null: drought and other years have the same precipitation distribution. Test statistic: average precipitation in drought years minus average in other years. Simulated the null 5,000 times by shuffling the drought/other labels (permutation test). p-value 0.026, so rejected the null at a 5% cutoff: drought years were drier, consistent with the EPA's statement.
- Explained why total precipitation is still a valid test statistic when groups have different sizes: the permutation keeps group sizes fixed, so the imbalance is built into the null distribution.
- Bootstrap confidence intervals: wrote make_ci, a 99% confidence interval for a mean from 5,000 bootstrap resamples. Compared past (1900 to 1960) and present (2019 to 2021) average daily max temperatures for every month. The past average fell outside the present 99% interval for 9 of 12 months, so those months are significantly hotter now; February was not (past 68.8 inside the present interval).
- Noted the multiple-testing risk: running 12 tests at a 1% cutoff raises the chance of at least one false rejection.

### World Population and Poverty (Foundations of Data Science, Data 8 Project 1, Fall 2025)

Stack: Python, NumPy, datascience tables, Matplotlib. Repo: hunger-poverty-analysis (private). Course project using Gapminder data.

- Computed Poland's annual population growth rate in 5-year steps from 1900 to 2025 and linked its fertility and child mortality trends since 1950 with scatter plots.
- Built world population totals by decade (about 2.6 billion in 1960 to about 6.8 billion in 2020) by joining and grouping country tables, and compared fertility and child mortality for the 50 most populous countries with an interactive year slider.
- Estimated that about 14.4% of the world population lived in extreme poverty around 2010 by joining each country's latest poverty rate with its population; mapped poverty totals by region and listed the 10 countries with the most people in poverty.

### Movie Genre k-NN Classifier (Foundations of Data Science, Data 8 Project 3, Fall 2025)

Stack: Python, NumPy, datascience tables. Repo: movie-classification (private). Course project.

- Classified movies as comedy or thriller from word frequencies in their scripts: 333 movies, 5,000 stemmed word features, 85/15 train and test split (283 and 50 movies).
- Wrote Euclidean distance and a k-nearest-neighbors classifier, chose 10 word features myself, and reached 70% test accuracy with 15 neighbors. Error analysis: most mistakes were darker comedies labeled as thrillers.
- Under a 5-feature limit, picked 4 words (well, look, kill, love) and reached about 78% accuracy on a second test set.

### Micrograd from Scratch (self-study, repo from June 2026)

Stack: Python (no NumPy or PyTorch in the engine); PyTorch only to check gradients. Repo: micrograd-from-scratch (public). Followed Andrej Karpathy's micrograd lecture.

- Built a scalar autograd engine: a Value class that records the operations that produced it and runs backpropagation by topologically sorting the graph and applying the chain rule at each node.
- Built Neuron, Layer and MLP classes on top of it and trained a 3-input MLP with two hidden layers of 4 neurons on a toy dataset with gradient descent: mean squared error loss fell from about 4.85 to about 0.033 in 20 steps.
- Checked my gradients against PyTorch autograd on the same expression, and derived the backward pass of a 2-layer net by hand (Micrograd.pdf).

### California Housing Regression (details added Nov 10, 2026)

Stack: Python, pandas, scikit-learn, Matplotlib. Repo: california-housing-regression (public).

- 20,640 California block groups, 80/20 train and test split. One-hot encoded ocean proximity, median imputation, scikit-learn Pipelines so preprocessing is fit on training data only.
- Linear regression test RMSE about $70,000 versus k-nearest-neighbors regression (with feature scaling) about $61,000. Linear regression underpredicted expensive homes.

### PostgreSQL Query Performance (Data Engineering, Data 101 Project 2, Fall 2026)

Stack: PostgreSQL, SQL. Course project on the Lahman baseball database. Details are under DATA C101 below.

- Read EXPLAIN ANALYZE plans, compared views and materialized views, built single-column and multi-column indexes, and clustered a table.
- An index on salary cut a MIN(salary) query cost from about 525 to about 0.33 while AVG(salary) still read every row; inserting 300,000 rows was about 33% slower with the index; clustering batting by the ab index cut one query from 11.4 ms to 1.9 ms.

### Percolation (Data Structures, CS 61B Project, Spring 2026)

Stack: Java, JUnit. Repo: percolation-unionfind (private).

- Modeled an N by N grid that percolates when open sites connect top to bottom, using weighted quick union with virtual top and bottom sites so each percolation check is near constant time.
- Used a second union-find without the virtual bottom site to avoid backwash (sites wrongly marked full through the bottom).
- Ran Monte Carlo trials to estimate the percolation threshold, reporting the mean, standard deviation and a 95% confidence interval.

### Hog, Cats and Ants (Structure and Interpretation of Computer Programs, CS 61A Projects)

Stack: Python. Repos: hog-dice-game, cats-typing-test, ants-vs-bees (private).

- Hog: a two-player dice game with higher-order functions for strategies; make_averaged runs a function 1,000 times to estimate the best number of dice to roll and compare strategy win rates.
- Cats: a typing speed test that measures words per minute and accuracy, with autocorrect based on a recursive edit distance (minimum_mewtations) bounded by a limit, plus multiplayer progress and fastest-word reports.
- Ants: a tower defense game built with object-oriented programming, about 20 ant and bee classes that use inheritance (thrower, container, queen and more).

### Note on repos
- Corrected Nov 29, 2026: individual projects listed in this doc are my own work (course projects included). Team projects are not solo work: Hindsight, SightLine, Next Step, Movie Genre Classification and SB 79 were done with teammates, as described in each section.
- food-safety-eda is misnamed: it holds my Data 100 Cook County housing notebooks (Projects A1 and A2), the same work as Housing Price and Assessment Bias.

## Earlier roles at De Anza

- **Boundary.0, Secretary (Apr 2024 to Jun 2025, Cupertino):** one of the club's first officers; helped partner with 5+ companies across construction, finance, and computer science; coordinated board meetings; organized launch and outreach events to grow a 120+ member community. Mission: connect students with industry opportunities.
- **Mentors at De Anza, Mentor (Sep 2024 to Apr 2025):** mentored a first-generation nursing student over two quarters on course planning, transfer-credit policies, and academic pathways; researched nursing programs, clubs, and internships for her; gave a steady, judgment-free space for guidance.
- **De Anza Student Government, Programs Committee Intern (Feb 2024 to Feb 2025):** planned and ran 5+ major campus events (Club Day, Spring Carnival, Resource Fair, Homecoming, de-stress events); negotiated the Spring Carnival photo-booth vendor, the highest-turnout activity; designed a Club Day game that drove new DASG sign-ups.
- **Indian Students Association, Events Coordinator (Oct 2023 to Feb 2025):** led the flagship Diwali celebration, the largest event of the year; coordinated 30+ volunteers across timed shifts; secured sponsorships and owned budget, vendors, and organizer communication; drew 200+ attendees.
- **Kirsch Center, Lab Technician Assistant (Dec 2023 to Mar 2024):** worked in a team of about 30 restoring sustainability spaces to pre-pandemic condition; seeded and maintained native plants and cleared bio-waste for on-campus food production; led tours for prospective environmental science students and planted wildflowers.

## Skills (only these may appear in a Skills section)
- Languages: Python, Java, C++, SQL, Scheme, TypeScript
- ML and data science: A/B Testing, Hypothesis Testing, Bootstrapping, pandas, NumPy, scikit-learn, PyTorch, TensorFlow, XGBoost, LightGBM, SentenceTransformers, Embeddings, Cross-Validation, Feature Engineering, GeoPandas, Matplotlib, seaborn, Plotly
- Backend and infrastructure: FastAPI, Pydantic, PostgreSQL (query plans with EXPLAIN ANALYZE, indexing; from Data 101 Project 2, Nov 5, 2026), Auth0, AWS S3, Gemini API, Claude API, Apify, Factory Droid SDK, Supabase, Vite, REST APIs, pytest, ffmpeg, ffprobe, React, Background Jobs
- Product: User Research, User Interviews, Discovery Read-outs, Documentation, Cross-Functional Collaboration
- Developer tools: Git, GitHub, VS Code, IntelliJ, Jupyter, Google Colab, MATLAB, Cursor
- Fundamentals: Data Structures, Graph Algorithms, Union-Find, Backpropagation, Complexity Analysis, OOP, Functional Programming
- GIS: ArcGIS Online, StoryMaps

## Background and rules

**PyTorch (Oct 21, 2026).** I have experience with PyTorch and will keep using it. Where it shows up in my work so far: SightLine (ML team stack), the Movie Genre embeddings (SentenceTransformers runs on PyTorch), and torchvision data loading in the CS 189 Fashion-MNIST homework. [MISSING] The specific PyTorch code I wrote, to name in an interview.

**Background (from the old About page).** Grew up in Vijayawada, India, where studying in the U.S. was almost unheard of. Started at community college with no roadmap, and figured most of the path out alone; family, especially my father, believed in it before I did. Learned most of what I know through coursework. Current focus: Machine Learning Engineer roles, later a pivot toward Machine Learning Research. Interests: multimodal AI and reinforcement learning.

**Resume formatting and wording rules (Nov 18, 2026).** Resumes need visible top and bottom margins (top about 0.5 in, matching the sides; bottom about 0.75 in) and less clutter; content stays inside them and each version shows only the most relevant experiences and projects, cut by rank. This replaces the old "fill the whole page" rule. There is no Leadership section; I will add one only when I hold a real club leadership role. Past De Anza club roles (Boundary.0, ISA) stay off resumes. Resume Tailor is on the SWE base resume only (replacing Build Your Own World, Nov 20, 2026, at my request) and is in the project bank for the others, so a tailored resume may pick it when the job fits (SWE, ML and tooling roles). (removed from the project bank and the PM base on Nov 18, 2026). CDSS 198 and CS 61A are teaching roles and sit in Experience. Write "DS classes", never "data science classes". The CDSS 198 bullet says I support transfer students 6 hours a week through exam reviews and practice worksheets for CS and DS classes, with no resume feedback line. No "in progress" labels anywhere on a resume (coursework or project headings). Resumes must never show an uneven blank gap after a bullet (the build checks for it and the tests sweep it). Degree line is "B.A. in Data Science, Conc. in Applied Mathematics". Decided for ML: CS 61A dropped, Hindsight swapped for Next Step. SWE and DS drop Hindsight (I co-designed it and did not write the code); PM drops CS 61A and Dean's Cabinet.

**Format and bold rules (Nov 21, 2026).** Resumes follow the Jake template: Education, Experience, Projects, Technical Skills (skills last). Each job is a two-line heading (company and date, then role and location), "Relevant Coursework:" is a plain bullet under Education, and the name sits about 0.27 in from the top. Bullets use no bold at all, plain normal sentences; this replaces the Nov 20 numbers-only-bold rule. Resume Tailor drops any ** markers (`tex_slots.strip_bold`), the tailor prompt says plain text, and `test_no_bold_in_bullets` covers the bank, the bases and the fixtures. Percentages on the SWE resume: 30% (Next Step prompt), 47% (queue), 92% (cacheable prompt). Guang Labs and IDX Exchange keep the same number of bullets on each version, CDSS is written as College of Computing, Data Science, and Society and EECS as Electrical Engineering and Computer Sciences, and every GitHub link is underlined (enforced by `test_nov21_resume_rules`). Bullet wording follows Google's XYZ formula ("accomplished X as measured by Y, by doing Z"); use a number only when it is documented here (Guang Labs: 6 content types, up to 10 retries on uncertain long-video results, 86 tests, 6 notification types).

**Writing rules I settled on.** Short bullets that say what the thing is in plain words, then a number. No em dashes. Nothing goes on a resume or site unless I can explain it in a live conversation.

**Resume versions.** I keep four role-tailored resumes: Software Engineer intern, Data Science, ML, and Product Manager. Four one-page LaTeX bases (SWE, DS, ML, PM) live in resumes/ in the resume-tailor repo. At most 3 projects per resume. ATS rules: single column, plain hyphen dates, the degree line "B.A. in Data Science, Conc. in Applied Mathematics" (Nov 18, 2026), comma-separated coursework, exact job keywords in Skills and bullets.

**Skills additions (Nov 3, 2026).** Hindsight and Resume Tailor resume bullets now name their tools and how they were used (FastAPI deterministic matcher, React, TypeScript, Supabase, Claude API, Apify, Factory Droid SDK; Resume Tailor in Python, FastAPI, LaTeX and the Claude API). These tools are approved in the Skills lines: TypeScript, React, Factory Droid SDK, Claude API, Apify, Supabase, LaTeX. Wording rule: Hindsight stays "co-designed" and the system is the team's.

## Current classes, Fall 2026 (added Nov 5, 2026)

CS 170 was dropped by my decision, so it is no longer in progress. I am taking CS 189, CS 194, DATA C101 and ENGIN 188.

### DATA C101: Data Engineering

Topics from the lecture decks so far: ETL, ELT and ETLT; data warehouse versus data lake versus lakehouse; governance versus agility; relational algebra; SQL with CTEs, subqueries, views and materialized views; DML and DDL; query plans, EXPLAIN, and predicate and projection pushdown; data preparation (structural transforms such as pivot and melt, type induction); entity resolution (blocking, q-grams, Levenshtein distance, clustering); data models (matrix, relation, dataframe); semistructured data and MongoDB.

Fall 2025 decks (not yet taught this term) also cover dbt, Airflow, Spark, Kafka, CI/CD data tests, OLAP and star schemas, and graph databases.

How it maps to the IBM Quantum Data Scientist Intern posting (Job 132776): SQL on large datasets; data pipelines and transformations; reliability and governance of data; dbt, Airflow and Spark ideas; entity resolution for messy customer and event data.

Accuracy notes: dbt, Airflow, Spark and OLAP come from last year's decks and are not yet taught this term, so say "studying" and not "used" unless I confirm hands-on work. Project 2 (Fall 2026, query performance, PostgreSQL, Lahman baseball database) did not use dbt. What I did: read EXPLAIN ANALYZE output; compared views and materialized views; built single-column and multi-column indexes; clustered a table. My own recorded numbers: an index on salary cut a MIN(salary) query cost from about 525 to about 0.33 while AVG(salary) still read every row; inserting 300,000 rows took 4.03 s with the index versus 3.02 s without (about 33% slower); clustering batting by the ab index cut one query from cost about 2,884 to about 1,787 and 11.4 ms to 1.9 ms.

### CS 194 (Functional Programming and AI-Assisted App Development, the "Gleam class")

New 1-unit Fall 2026 course (DeNero and Ousterhout) that covers only the new CS 61A unit, for students who already took CS 61A. Gleam replaces Scheme for functional programming and the interpreter unit; Lustre is Gleam's package for the Elm architecture. Topics: algebraic data types and pattern matching, the DOM and browser technologies, building a full app across multiple languages with a client-server design using agentic AI tools. Project languages: Gleam, JavaScript, Python and SQL, with a TypeScript and SQL option. Take-home work is recorded and reviewed, and students discuss their code with staff or an LLM tutor. [MISSING] Whether the enrollment moved from CS 194 to CS 198 (an Oct 26 email says it did).

### CS 189: Introduction to Machine Learning

In progress. Homework so far includes a Fashion-MNIST assignment (scikit-learn and torchvision data loading) and bootstrap confidence intervals. [MISSING] A fuller topic list.

### ENGIN 188: Fung Fellowship Seminar

Seminar for my Fung Fellowship team (human-centered design, interviewing users). [MISSING] Syllabus details.

### IBM interview prep (Nov 5, 2026)

IBM Quantum Data Scientist Intern 2027 (Job 132776) recorded interview due about Nov 11. The full plan with STAR stories is in the Claude Doc "IBM Recorded Interview Game Plan". Stories drawn from this document: IDX leakage fix, Guang Labs review fix, Fung survivor interviews, CS 61A staff, Hindsight, Resume Tailor, and current classes.

### Interview stories in my own words (added Nov 5, 2026; for interviews, not resumes)

- **Tutoring team hours mix-up (disagreement story).** On the CDSS 198 Transfer Seminar tutoring team I missed one weekly supervisor meeting because I had to talk to a professor. Teammates said the plan was two worksheets each per week plus working with individual groups, but nobody had counted the hours: about 2 hours per worksheet (write and prepare), about 4 for two, against a role of about 10 hours a week. I raised it with the team, who agreed and asked me to take it to our supervisor (Marcia). I brought her the hour breakdown and asked. She said it was a miscommunication: she meant one worksheet per tutor, rotating across courses. She appreciated that I took ownership of raising it for the team and said anyone with questions could come to her or to me. I posted the clarified plan with the hours broken out and we added a sign-in to see which students used the sessions.
- **Failing a CS 61A midterm (setback story).** As a transfer student I felt out of place next to freshmen and upper-division students and was struggling in lower-division classes. I failed a CS 61A midterm, reached out to my TA, and he sat with me for two and a half hours, listening and telling me succeeding in the course was possible. I finished the course with a good grade. It is part of why I joined course staff.

**Skills addition (Nov 5, 2026, stated by me).** I have already started MongoDB, started Gleam well before the class, and done entity resolution in Data 101. Approved for Skills lines: MongoDB (SWE, DS, ML), Gleam (SWE Languages), Entity Resolution (DS). Still not approved: dbt, Airflow, Spark. [MISSING] Specific MongoDB, Gleam and entity resolution work to name in an interview (assignment, query or project).

## Update Dec 11, 2026 (Fung finish, new roles)
- **Fung final presentation (Dec 8, 2026):** 8-minute pitch with a live demo of Next Step. The judges gave our team an honorable mention; 3 teams received one. Judges, our instructor David and classmates praised the slide and website design, and I did the whole design of the Next Step website and the slides (my design decisions). The fellowship ended Dec 2026, so the role dates are Aug 2026 to Dec 2026. Advisor feedback before the pitch (Dec 7, Adrienne Heinz and Abhi Jha of The After Collective): explain health impact and the trauma-informed design, address privacy, show the journey map and a breathing tool. Survivors' names must not appear anywhere; use aliases.
- **Next Step today:** the site covers every exchange with the insurer (finished letter, plain explanations of insurer replies, call and adjuster-visit prep), with a 160s demo film on the live site, now also the portfolio card video.
- **DATA C8 UCS1, Spring 2027:** offered Dec 3, accepted Dec 4, 2026. Jan 12 to May 19, 2027, 8 hrs/week. ERSO "Hired" email received Dec 11, 2026 (assignment DATA C8/C8-2, 20% appointment, adviser John DeNero), so it is official.
- **Open Projects Spring 2027 board:** Director of SWE, Education Department. Interviewed Dec 7, offer Dec 8, accepted Dec 9, 2026.
- **CDSS 198:** the Transfer Seminar tutor role ends this fall; the Career Seminar reader role continues into Spring 2027 (ERSO hired email Dec 9, 2026, Reader, 20%; offer letter due Dec 16, 2026).
- **SightLine:** I received the team's "glue award" at the end-of-semester banquet for consistently showing up to every meeting and being very social, i.e. the glue of the team. Exact name from the certificate: "Glue Award" (SightLine, presented December 8, 2026 at the Open Projects Fall 2026 Banquet Ceremony). The site and ML resume use that name.
- Website and ML and PM resumes updated the same day (resume tailors for DS and SWE have no Fung entry).
