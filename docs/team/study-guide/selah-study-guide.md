# Selah study guide: preparing for questions at the CS 511 presentation

**Who this is for:** the six members of Group 30.
**What it covers:** Chapters 1 to 4 of the report, in the order of the report.
**How to use it:** read the key points, cover the answers, and test each other on the questions. Questions marked **(hard)** are the ones a supervisor or committee member is most likely to push on.

## Three rules before you answer anything

1. **This semester is the plan and the design.** Chapters 1 to 4 say what Selah *will* do. Development and evaluation are next semester (Chapter 5). Say "the design...", "Selah will...", "we plan to...".
2. **Never claim results.** No test results, no measured numbers, no "it works". If asked, say it will be measured next semester and say how.
3. **Do not invent policy.** If the report leaves something open, say: "That is an open question for the firm. We wrote it down and did not guess."

**One-sentence description to memorise:** Selah is a web platform that connects a consulting firm with its client organisations, so that each recommendation gets an owner, a deadline, evidence, a consultant's review and follow-up after hand-over. An assistant supports the work; it is not the main feature.

---

## 1. The problem and the firm

*Report: 1.1 to 1.5, 4.1.1, 4.1.2*

**Key points**

- The partner is Maayish Consulting. It works with Saudi organisations, many of them family-owned companies, on strategy, governance and organisation building.
- An engagement runs in phases: a strategic plan, then an operating plan with objectives and indicators, then the organisation itself (structure, authority matrix, policies and procedures). Each phase ends with deliverables handed over as documents.
- The problem in the firm's words: it works with a client for months, hands over the report, and then loses sight of the work. Recommendations are received and, in many cases, not followed.
- Carrying out the work depends on the client's own initiative. The consultant cannot see the status without calling the client. The effect of the consulting effort is not measured.
- The team states the problem as a **missing link** between a recommendation and the people, dates and proof needed to carry it out.
- Selah is more than a reporting dashboard. It is a shared workspace: the consultant monitors, and the client manages tasks, updates progress and shares evidence in the same place.
- "Selah" (صِلَة) means connection: the link between the consultant and the client after hand-over.

**Questions**

- **Q: What problem does Selah solve?**
  A: After a consulting firm hands over its recommendations, there is no convenient way to see who is responsible, whether deadlines are met and whether the work is done. Selah links each recommendation to an owner, a due date, evidence and a consultant's review.
- **Q: Who is the firm, and what does it do?**
  A: Maayish Consulting. It advises Saudi organisations, many of them family-owned, on strategy, governance and organisation building, and hands over its work as documents at the end of each phase.
- **Q: How did you learn about the problem?**
  A: The firm described its work in two briefing sessions. We wrote down who takes part on each side, what is handed over at each phase, and what the firm can and cannot see after hand-over.
- **Q: Why is delivery of the report not the end of the work?**
  A: A recommendation only says what should change. Carrying it out needs a responsible person, a date, progress updates, proof and follow-up, and that is where the firm loses sight.
- **Q: The firm gave several example directions. Why did you pick this one? (hard)**
  A: The firm named follow-up after hand-over as the heart of its need, and the literature in Chapter 2 shows it is rarely evaluated for consultants and clients. The other directions (a maturity assessment, an indicator platform, a policy platform) are kept only where they serve this one need.
- **Q: Is this problem real, or only one firm's opinion? (hard)**
  A: The firm reported it directly, and Chapter 2 supports it. For example, a hospital study found action had been taken on 45% of recommendations, none on 33%, and the status was unknown for 22%. That study is from health care, so we use it as support and not as proof for consulting.

---

## 2. Aim, objectives and scope

*Report: 1.6, 1.7*

**Key points**

- **Aim:** to design, develop and evaluate Selah as a platform that supports the firm and its clients in managing engagements, following implementation progress and coordinating follow-up, with controlled access to shared information.
- **Five objectives:** (1) a central firm workspace; (2) separate client workspaces with controlled access; (3) a structured recommendation and action-plan workflow; (4) coordination and follow-up (meetings, updates, notifications); (5) investigate AI-assisted progress monitoring.
- **In scope around the core workflow:** inquiry with a conflict-of-interest check, engagement set-up, an optional governance assessment, deliverable hand-over with receipt, business indicators reported by the client, the client's organisation structure in published versions, reports approved by a second person, clients that do not use the platform, closing a project and archiving a client.
- **Platform scope:** Arabic-first with English, in a web browser, on desktop and tablet screens 768 pixels wide or more.
- **Out of scope (six items):** pricing and invoicing; connections to client HR, finance, ERP or calendar systems; a phone layout; a policy platform for all staff or enforcement of an authority matrix; automatic calculation of indicators from client systems; certification of legal or regulatory compliance.
- Real client files will be processed only by a locally hosted model.
- The prototype next semester covers the core design. Later-phase features are listed in Section 4.2.8.

**Questions**

- **Q: What is the aim of the project?**
  A: To design, develop and evaluate a platform that helps the firm and its clients manage engagements, follow implementation progress and coordinate follow-up, with controlled access.
- **Q: What is out of scope?**
  A: Invoicing, connections to client systems, a phone layout, a company-wide policy platform or authority-matrix enforcement, automatic indicator calculation, and certifying compliance.
- **Q: Why no phone layout?**
  A: The work involves reviewing evidence, plans and reports, which suits desktop and tablet screens. The team decided on 768 pixels and wider for the first version to keep the scope realistic.
- **Q: Why no integration with ERP or HR systems?**
  A: Recommendations can be typed or imported from Excel or Word, so the prototype does not need client systems. Each integration would add security and access questions that are outside one graduation project.
- **Q: The fifth objective says "investigate". Why not "implement"? (hard)**
  A: Because we do not yet know how well AI can support monitoring, so we treat it as a question to evaluate. In the design, rules on recorded dates and states find late, stuck and inactive work; the assistant summarises permitted records; AI highlighting of possible concerns is planned for a later phase.
- **Q: The scope looks very wide for six students. Is it realistic? (hard)**
  A: Everything is designed around one chain: finding, recommendation, owner and date, action, evidence, review, follow-up. The other parts are kept only where they serve that chain, and Section 4.2.8 marks what is set, what needs refining and what is planned for later.

---

## 3. Limitations stated in the report

*Report: 1.7.2*

**Key points**

- Selah will be a prototype centred on the consulting implementation workflow.
- Department-limited roles (for example a manager limited to HR) are represented only to show differences in access. Selah is not a department management system.
- Progress, dashboards, reports and alerts are only as good as the information people record. Missing or outdated records reduce reliability.
- Selah does not observe work done outside the platform. That work appears only when someone records an update or sends evidence.
- The assistant uses only documents and records available to the authorised user. Its answers may be limited when information is missing or outdated.
- AI output always stays under human review. The system will not approve evidence, change client objectives, certify compliance or make final governance decisions on its own.

**Questions**

- **Q: What is the main limitation of the tracking?**
  A: It depends on what users record. If people do not update their actions or send evidence, the picture will be incomplete.
- **Q: Can Selah tell that work was really done?**
  A: No. It records the evidence and the consultant's decision on it. A consultant's professional judgement decides whether the evidence is enough.
- **Q: What if the client simply does not use it? (hard)**
  A: The design covers that case with a firm-run mode: the consultant records progress on the client's behalf, the record is marked as entered by a consultant, and a second person reviews it. Adoption itself is something we can only observe in use.
- **Q: Does a progress percentage mean the client is compliant? (hard)**
  A: No. The report says a percentage does not certify compliance, and reports from Selah do not certify legal or regulatory compliance.
- **Q: Is "garbage in, garbage out" a weakness of your project? (hard)**
  A: It is a stated limitation of any tracking system. The design reduces it by asking for evidence, having a consultant review it, and keeping "sent for review" visibly apart from "verified".

---

## 4. Social, professional, legal and ethical points

*Report: 1.8*

**Key points**

- **Social:** each role gets a view of its own work, without unrelated information. A late action may have a good reason, so a notice should prompt review and conversation, not judge a person.
- **Professional:** "the client says it is done" is kept apart from "a consultant reviewed it". Consultants keep responsibility for interpreting information.
- **Legal and confidentiality:** client plans and records are confidential. Access limits apply to the underlying records and operations, not only to what a dashboard shows.
- Using real client information in development, testing or demonstration needs authorisation. Synthetic data is used where real records are not needed.
- Data handling, retention and sharing rules must be agreed before any operational deployment.
- **Ethical use of AI:** the AI works inside the same access boundaries as the application. Its summaries and alerts are assistance for review, with the underlying information available for checking. Decisions stay with authorised people.

**Questions**

- **Q: What data will you use for development and evaluation?**
  A: Synthetic or properly anonymised data with representative roles. The screens in the report use sample data of a fictional firm and fictional clients.
- **Q: How do you avoid Selah being used to blame employees?**
  A: The design shows facts and counts, not scores or judging words, and lateness is a date shown beside the status, not a verdict. An owner can say "I am stuck" or ask for more time with a reason.
- **Q: Who is responsible if the AI gives a wrong summary?**
  A: The person who acts on it. The AI output is labelled, shows its sources and never approves or changes anything; decisions remain with authorised people.
- **Q: Which data-protection rules apply? (hard)**
  A: The report says data handling, retention and sharing requirements, confidentiality arrangements and data-protection obligations must be clarified before operational deployment. That is a matter for the firm and its legal adviser, and we list it as open rather than guess.
- **Q: Why does access have to apply "below the dashboard"? (hard)**
  A: Hiding something on a screen does not protect the record. A direct request, a search, an export or the assistant could still reach it, so the rules are applied to the records themselves and repeated in the database.

---

## 5. Literature review and the knowledge gap

*Report: Chapter 2. The review cites 31 references in eight themes.*

**Key points**

- **Eight themes:** consulting practice and digital platforms; recommendation implementation and follow-up; digital governance, audit and compliance workflows; AI in consulting and human oversight; RAG for compliance and organisational knowledge; Arabic and cross-lingual RAG; permission-aware RAG; RAG evaluation and citation quality.
- **Follow-up evidence:** Aikins links recommendation adoption with issue tracking and follow-up audits. Wrigstad et al. (a Swedish hospital, 289 recommendations) found action on 45%, none on 33% and unknown status for 22%. WHO runs a central recommendation-tracking platform. Saudi Arabia's General Court of Audit uses the Shamel platform with more than 800 audited entities.
- **Client side:** Suzić et al. show that clients may resist outside advice (Not-Invented-Here) and that participation helps. Lopes da Costa et al. describe a consulting lifecycle that includes implementation and evaluation.
- **RAG:** Lewis et al. introduced retrieval-augmented generation. Citations can fail to support a claim (Gao et al., ALCE). RAGAs separates retrieval quality from answer faithfulness and relevance.
- **Arabic:** mixed Arabic and English collections cause retrieval bias (Amiraz et al.). Two Arabic studies found E5 strongest for retrieval on their data.
- **Permissions:** permission checks before retrieval (Jeong and Lee) and metadata filtering with role-based access (Chen and Taipalus).
- **Human oversight:** Sele and Chugunova found that letting people adjust an algorithm increased uptake but reduced accuracy. A human in the loop is not, by itself, proof of reliability.
- **The gap:** the pieces exist separately. What is rarely evaluated is their combination: one shared consultant and client workflow (finding to review) with an Arabic assistant that respects organisation and project permissions and shows its sources.

**Questions**

- **Q: What is the knowledge gap in one sentence?**
  A: Follow-up of recommendations is studied in auditing and health care, and RAG, Arabic retrieval and access control are studied separately, but their combined use in a shared consultant and client workflow is rarely evaluated.
- **Q: What is RAG?**
  A: Retrieval-augmented generation. The system first finds relevant passages in a document collection and then gives them to a language model as context for the answer.
- **Q: Which study is closest to your idea?**
  A: The Shamel platform of the Saudi General Court of Audit, which assigns responsibilities, sets deadlines and tracks recommendation tasks. It serves public auditing, not a consultant and client relationship where a consultant judges the evidence.
- **Q: Your follow-up evidence is from hospitals and auditing. Why is it relevant to consulting? (hard)**
  A: The mechanism is the same: a recommendation is issued and someone else must act on it. The report says clearly that these are analogies, and that how they perform in consulting still needs to be evaluated.
- **Q: Sele and Chugunova found human oversight can reduce accuracy. Does that not undermine your design? (hard)**
  A: It is why we do not claim that adding a reviewer makes the AI reliable. In Selah the consultant is not adjusting a prediction; the consultant makes the professional decision on evidence, and the AI part will be evaluated separately.
- **Q: Chapter 2 cites two studies where E5 was the best Arabic retrieval model, but the design uses bge-m3. Why? (hard)**
  A: Those results come from dictionary and educational data, not organisational documents. The design selects bge-m3 as a multilingual model that runs locally; comparing embedding models on the same questions is planned for Chapter 5 so the choice rests on measurement.
- **Q: Where is the comparison with existing software? (hard)**
  A: Chapter 2 concludes that action tracking, evidence review, document management and AI assistance exist in various applications, and that the gap is their combined use in this consulting context. *Team: agree beforehand how to answer this; see the note at the end of this guide.*

---

## 6. The project plan (SPMP)

*Report: 3.1*

**Key points**

- **Team:** six students, all taking part in every phase. No extra staff. The supervisor guides and reviews. The firm clarifies requirements and gives feedback, coordinated through the supervisor.
- **Six tasks (WBS):** proposal (3 weeks); Chapters 1 and 2 (4 weeks); SPMP and requirements (3 weeks); methodology and design (3 weeks); prototype and testing (10 weeks); final report (4 weeks).
- **Schedule:** GP1 covers Tasks 1 to 4 and uses 13 of 16 weeks, leaving a 3-week reserve. GP2 covers Tasks 5 and 6 and uses 14 of 16 weeks, leaving a 2-week reserve.
- **Critical path:** Task 1 → 2 → 3 → 4 → 5 → 6, finish-to-start. A delay matters when the reserve cannot absorb it.
- **Six milestones:** one at the end of each task. Milestone 5 is a working prototype with documented test results.
- **Budget:** planned additional cost is SAR 0. Existing laptops, existing Word licences, free or local tools, no paid AI service and no server rental. Optional printing is the only possible cost.
- **Estimation:** bottom-up. Confidence is medium for cost, high for resources and medium for schedule. Re-estimation happens at milestones or on a significant delay, scope change or technical difficulty.
- **Training:** web and database (4 members), AI and RAG (3), security and role-based access (4), and testing, project management, governance workflows and documentation (all 6).

**Questions**

- **Q: How is the work divided across the two semesters?**
  A: GP1 covers the proposal, literature review, plan, requirements and design. GP2 covers prototype development, testing and the final report.
- **Q: What is your critical path?**
  A: All six tasks in sequence, each starting when the previous one finishes. The reserve is 3 weeks in GP1 and 2 weeks in GP2.
- **Q: Is a budget of zero realistic? (hard)**
  A: Yes for additional cash cost. The team uses its own laptops, existing licences and free or local tools, including a local AI model, so nothing is rented or subscribed. Student effort is not counted as money.
- **Q: What happens if development takes longer than 10 weeks? (hard)**
  A: GP2 has a 2-week reserve, and estimates are reviewed at each milestone. Because development is incremental, the core action cycle comes first and later-phase features are already separated out.
- **Q: Who does what in the team?**
  A: All six members take part in every phase, and work is shared by phase and by each member's skills. Training is planned by area, for example three members on AI and RAG.

---

## 7. Requirements

*Report: 3.2, 3.3. Tables 3.15 (screens) and 3.16 (FR-01 to FR-22)*

**Key points**

- **Two sides:** a firm workspace and separate client workspaces. Selah does not replace consultants, HR, finance or ERP systems.
- **22 functional requirements.** Group them to remember them:
  - *Access:* FR-01 accounts and permissions, FR-02 clients and projects, FR-03 consultant-managed work.
  - *The core cycle:* FR-04 plans and recommendations, FR-05 action assignment, FR-06 progress and evidence, FR-07 consultant review, FR-08 document storage.
  - *Follow-up:* FR-09 meetings and later checks, FR-10 notifications, FR-11 dashboards, reports and history.
  - *Assistant:* FR-12 Arabic document assistance, FR-20 translations and summaries.
  - *Around the engagement:* FR-13 inquiries and engagements, FR-14 lead change and handover, FR-15 reports and approval, FR-16 business indicators, FR-17 governance assessment, FR-18 organisation structure, FR-19 deliverables and closing.
  - *Support:* FR-21 help and guidance, FR-22 audit and privacy.
- **Numbers in the requirements:** files up to 20 MB; reminder ladder by default 3 days before the due date, when overdue, after 7 days and after 14 days; check-ins after hand-over at 30, 60 and 90 days; a reminder when an engagement ends within 30 days; administrators confirm access every 90 days.
- **Sign-in:** accounts by invitation only. Firm staff and client administrators use a password and an authenticator code. Managers and action owners may use a one-time link by e-mail.
- **Non-functional requirements (seven):** security and privacy; accurate records; ease of use and Arabic support; reliable operation; compatibility and performance; AI review; maintenance.
- **Reliability rule:** users must still be able to update progress, send evidence and review work if the AI service fails.
- **Not yet agreed:** response-time targets, number of users, data sizes, test device, and backup frequency and recovery targets. The report says these still need to be agreed.

**Questions**

- **Q: How many functional requirements are there, and what is the most important group?**
  A: Twenty-two. The core is FR-04 to FR-08: recommendations, actions, progress and evidence, consultant review and document storage.
- **Q: How does Selah find late work?**
  A: By rule, from the recorded deadlines. A reminder ladder runs by default 3 days before the due date, when overdue, after 7 days and after 14 days, and the days can be set per project.
- **Q: What happens if the AI service is down?**
  A: The core workflow continues. The requirement is that users can still update progress, send evidence and review work without the assistant.
- **Q: Your performance requirement has no number. How will you test it? (hard)**
  A: The report states that the test device, number of users, data sizes and response-time targets still need to be agreed. We will agree them before the evaluation and measure ordinary operations, document processing and AI responses separately.
- **Q: What is special about business indicators (FR-16)? (hard)**
  A: The client enters the values, and every screen labels them "reported by the client, not verified impact". Only firm staff link an indicator to a recommendation, and the link does not claim that the recommendation caused the change.
- **Q: What is a hash chain? (hard)**
  A: Each log entry includes a hash of the entry before it. Changing or removing an old entry would break the chain, so tampering can be detected.

---

## 8. Methodology: how the features were found

*Report: 4.1.1 to 4.1.6, Figure 4.1, Table 4.1*

**Key points**

- The method was **requirements-first and iterative**. It started from the firm's problem, not from a technology.
- **Seven written results, each feeding the next:** understanding the firm's work; the problem statement; a walk through an engagement from both sides; each role's needs; a feature list; a check of every feature; scope decisions. When a later step showed a gap, the team went back and corrected the earlier one.
- **The walk-through** was done twice, once from the consultant's side and once from the client's side. It also covered what goes wrong: a date slips, an owner is stuck or leaves, evidence is sent back, a client prefers not to use the system, the lead changes, a project closes with work still open.
- **Three questions at every step:** who acts, what do they need to see, and what must they never see.
- **Two checks on every feature:** does it help a recommendation get carried out and verified? Does it respect confidentiality? Features that failed were dropped or left for later (for example an automatic compliance percentage, and a policy search for every employee).
- Features were grouped into **nine areas**, from access and privacy to closing.
- **Eight decision points** (Table 4.1): direction; who writes the plan; what counts as done; what each role sees; how progress is shown; confidentiality and AI; scope of the first version; platform.
- **Nine scenario walkthroughs** will check the design: first on the interface designs, then on the working system next semester, in Arabic and English.

**Questions**

- **Q: How did you decide which features Selah needs?**
  A: We walked through a real engagement from both sides, listed what each role needs, turned each need into a feature, and then checked every feature against the problem and against confidentiality.
- **Q: What did you drop, and why?**
  A: An automatic compliance percentage and a policy search for every employee. Neither helps a recommendation get carried out and verified, which was our first test.
- **Q: Did you validate the requirements with real users? (hard)**
  A: The requirements come from the firm's two briefing sessions and from our analysis of how an engagement runs. Feedback from the firm on the design and a usability check with consultants are planned for next semester, if the firm agrees.
- **Q: What are the scenario walkthroughs?**
  A: Nine written scenarios, such as evidence sent back twice and then accepted, a lead consultant who leaves, and a client that leaves with its data. Each names who acts at every step, what they must see and what must be refused.
- **Q: Why not start from the AI, since the title says "AI-assisted"? (hard)**
  A: The firm's problem is follow-up, not a lack of AI. Starting from the problem kept the AI in a supporting role: it answers from permitted documents and drafts summaries, while the workflow does the main job.
- **Q: What did you do with questions you could not answer yourselves?**
  A: We wrote them down as open questions for the firm and did not guess. Examples are where real client data will be hosted and what happens after the last reminder step.

---

## 9. Methodology: Agile and the development process

*Report: 4.1 opening, 4.1.7*

**Key points**

- Development will follow the **Agile** methodology.
- **Why Agile:** Selah has several connected parts (firm and client portals, recommendation tracking, role-based access, progress monitoring, AI features). Building them in increments lets the team find technical problems early and adjust.
- **Five activities:** requirements analysis and planning; system and interface design; iterative development in short sprints; testing and evaluation; review and continuous improvement.
- **Order of work:** essential features first, such as user management, consultant and client interaction and recommendation tracking.
- **Testing runs throughout development**, not only at the end. Special attention goes to access permissions, data isolation between organisations, the recommendation workflow and the accuracy of AI answers.
- At the end of each iteration the team reviews the work. Feedback from the supervisor and the firm, when available, shapes the next iteration.
- Each increment is checked against the scenario walkthroughs.

**Questions**

- **Q: Which methodology will you follow?**
  A: Agile, with short sprints. Each sprint develops a selected set of functions and integrates them into the system.
- **Q: Why Agile and not Waterfall? (hard)**
  A: The parts depend on each other and some carry technical risk, especially access control and the local AI model. Increments let us find problems early and adjust, and they let us use feedback from the supervisor and the firm between iterations.
- **Q: Your Gantt chart is sequential. Is that not Waterfall? (hard)**
  A: The report's chapters follow the course schedule, so the documentation tasks are sequential. Inside Task 5 the development itself is iterative, in sprints with testing and review in each one. Our design method this semester was also iterative: we went back and corrected earlier results when later steps showed gaps.
- **Q: What will you build first?**
  A: The essentials: user management, consultant and client interaction, and recommendation tracking. The action cycle with evidence and review is the centre of the design.
- **Q: How will you manage sprints as a team of six? (hard)**
  A: Each sprint takes a selected set of functions, and at the end of the iteration the team reviews what was completed, identifies issues and plans the next one. The detailed sprint plan is part of next semester's work.

---

## 10. Architecture

*Report: 4.2.1, Figure 4.2*

**Key points**

- A **layered web application**. Pages call one entry point; the entry point calls services; services read and write the database as the signed-in user.
- **Web application:** Next.js and TypeScript.
- **Database:** PostgreSQL 16 with the pgvector extension for the assistant's search.
- **Files:** an S3-compatible store (RustFS). Files are scanned by ClamAV before they are stored. Gotenberg makes the PDF reports.
- **Jobs runner:** sends reminders and queued mail, indexes files for the assistant, seals the audit chain and runs slow AI work one model run at a time.
- **Assistant:** a separate Python service (FastAPI) that prepares the prompt and checks the answer. It calls a local Ollama server running qwen3.5:4b for answers and bge-m3 for embeddings.
- **Access from outside:** HTTPS through a reverse proxy (Caddy) or a secure tunnel.
- All parts are planned to run as Docker containers.

**Questions**

- **Q: Describe the architecture in three sentences.**
  A: Users reach a Next.js web application over HTTPS. Its pages go through one entry point to services that use a PostgreSQL database as the signed-in user. Files, virus scanning, PDF generation, background jobs and the AI service are separate parts around it.
- **Q: Why PostgreSQL?**
  A: It offers row-level security, which lets the database itself repeat the access rules, and the pgvector extension, which keeps the assistant's search in the same database.
- **Q: Why keep the vectors in the main database instead of a separate vector database? (hard)**
  A: So that one set of permission rules covers both records and passages. The assistant's search runs under the same row-level security as everything else.
- **Q: Why is the assistant a separate Python service?**
  A: It keeps the AI work apart from the core workflow, so the workflow continues if the AI service fails, and the parts can be checked separately as the maintenance requirement asks.
- **Q: What does "services run as the signed-in user" mean? (hard)**
  A: Database queries run in a transaction that carries the identity of the person making the request. The database can therefore apply that person's access rules to every row.
- **Q: Why is there one entry point? (hard)**
  A: So that every protected request passes the same checks in the same place, and none can be forgotten on an individual page.

---

## 11. Users and roles

*Report: 4.2.2, Table 4.2*

**Key points**

- **Five account roles.** Firm side: firm admin, consultant. Client side: client admin, client manager, action owner.
- **Project-level names for a consultant:** lead, deputy, observer (what a consultant is on one client or project).
- **Project-level names on the client side:** sponsor and coordinator (a client manager or admin on one project). Others: steering member, acceptor, observer.
- **Firm admin** sees every client and project, inquiries, the team, settings and the audit log, but not client-private files.
- **Lead consultant** sees all projects of their client, not other clients. A **staffed consultant** sees only the projects they are staffed on.
- **Client admin** sees all of their own company, and nothing of the firm's internal notes, scores, drafts or other clients.
- **Action owner** sees only their own actions and permitted files, with no titles or counts of other people's actions.
- **Client modes:** restricted (administrators only) and firm-run (no client accounts; the consultant records the work and a second person reviews it). Firm-run is a mode, not a role.

**Questions**

- **Q: What are the five account roles?**
  A: Firm admin and consultant on the firm's side; client admin, client manager and action owner on the client's side.
- **Q: What is the difference between a role and "lead" or "sponsor"?**
  A: The role belongs to the account. Lead, deputy, observer, sponsor and coordinator describe what that person is on one particular client or project.
- **Q: What can an action owner see?**
  A: Only their own actions, their own files, files shared with them and their department teammates' files. They see no titles or counts of other people's actions.
- **Q: What is a firm-run client?**
  A: A client with no accounts. The consultant records progress, the record is marked as entered by a consultant, and a second person reviews it.
- **Q: Why can the client not edit the plan? (hard)**
  A: The plan is the firm's professional advice, so the firm writes and changes it. The client still shapes it: by answering each recommendation, asking for more time, giving an action to a colleague and signing a risk acceptance.
- **Q: Why does a consultant not see all clients? (hard)**
  A: Confidentiality. Access depends on being staffed on the project, so a consultant sees only the work they are assigned to.

---

## 12. Permissions and tenant isolation

*Report: 4.2.3, Figure 4.3*

**Key points**

- **Access is never decided by role alone, and it is decided twice:** once in the application and once in the database.
- **The entry point checks five things:** the origin of the request, the session, the shape of the input, that two-step sign-in is set up, and that the notices were accepted.
- **One permission check reads one policy table and asks six questions:** the organisation, the role, the membership, the scope, the record's visibility label, and its audience list. It also applies the rules for a closed project, an archived client and an observer.
- **In the database, PostgreSQL row-level security repeats the rules.** It is switched on for every table. The application's database role is neither a superuser nor allowed to bypass row-level security.
- **Triggers** guard state changes that a row policy cannot express, such as the action transitions.
- **A refused request is answered with "Not found"**, exactly as if the record did not exist, and the refusal is written to the audit log.
- **Three further limits inside one client:** the file label (shared, firm-only, client-private, personal); the optional department; and the "who sees an item" list, which can only take people away.
- The same limits apply to notices, mail, search, exports and the assistant.
- **Next semester:** an isolation sweep will open every record's address as every account that must be refused. An outside penetration test is not part of this project.

**Questions**

- **Q: How does the design prevent one client from seeing another?**
  A: Every request passes a permission check in the application, and PostgreSQL row-level security repeats the rules in the database. A request refused at either layer gets "Not found".
- **Q: Why check twice? Is one check not enough? (hard)**
  A: If a developer forgets a check in one place in the application, the database still refuses the row. Two independent layers mean a single mistake does not become a leak.
- **Q: What is row-level security?**
  A: A PostgreSQL feature where the database decides, row by row, whether the current user may read or change it, according to policies defined on each table.
- **Q: Why answer "Not found" and not "Access denied"? (hard)**
  A: "Access denied" would confirm that the record exists. "Not found" reveals nothing, not even the existence of another client's data.
- **Q: Why one database with row-level security, and not a separate database for each client? (hard)**
  A: One database is simpler to operate, back up and upgrade, and the firm needs a view across its clients. Row-level security gives isolation below the application. We will discuss this trade-off in Chapter 5.
- **Q: How will you prove the isolation works? (hard)**
  A: Next semester, with an isolation sweep: every record's address is opened as every account that must be refused, and the target is that none returns data. We will report the result in Chapter 5; an outside penetration test is not part of this project.

---

## 13. Data model

*Report: 4.2.4, Figure 4.4*

**Key points**

- Figure 4.4 is a **simplified** entity-relationship diagram with the main entities in four groups. Every line is one-to-many.
- **The main chain:** a client signs engagements; an engagement contains projects; a project holds findings and recommendations; a recommendation is divided into actions; each action has its evidence and reviews.
- **People:** an organisation (the firm or a client) has people through **memberships**, and the membership carries the role.
- **Meetings:** a project also holds meetings, with their decisions and documents.
- **Evidence is a stored document.**
- **Left out of the figure for readability:** reports, business indicators, the organisation structure, notifications and the append-only audit log. They follow the same pattern.
- **Vocabulary:** a *finding* is a gap; a *recommendation* is the intended response; an *action* is what a responsible person will do by an agreed date.

**Questions**

- **Q: Walk us through the main entities.**
  A: Organisation, membership and person; client, engagement and project; finding, recommendation and action; evidence and review; plus meetings with their decisions and documents.
- **Q: What is the difference between a finding, a recommendation and an action?**
  A: A finding identifies a gap. A recommendation describes the response. An action is one concrete task under a recommendation, with an owner and a due date.
- **Q: Why is the role on the membership and not on the person? (hard)**
  A: A role only has meaning inside an organisation. Putting it on the membership ties every permission to the organisation, which supports tenant isolation.
- **Q: What is the difference between an engagement and a project?**
  A: The engagement is the signed agreement between the firm and the client, with an end date. It contains one or more projects, each a piece of agreed work.
- **Q: Why is the firm also an "organisation" in the model? (hard)**
  A: Treating the firm and each client the same way lets one permission model cover both sides. The firm's own internal projects stay out of reach of client accounts.

---

## 14. The action workflow: 8 states and 6 status words

*Report: 4.2.5, Table 4.3, Figures 4.5 and 4.6*

**Key points**

- **The action is the centre of Selah.** A consultant writes a recommendation and breaks it into actions, each with an owner and a due date.
- An action is a **draft** that nobody at the client can see until the firm **releases** it.
- The database stores **eight states**; the screens show **six status words**:

| Stored state | Status word | How an action gets there |
|---|---|---|
| draft | Not started | A consultant creates it. Only the firm sees it. |
| assigned | Not started | The firm releases it with an owner and a due date. |
| in_progress | In progress | The owner starts work, or reworks after a revision; or the firm reopens. |
| blocked | Needs attention | The owner says "I am stuck" with a reason. |
| awaiting_review | Waiting (for the firm) | The owner sends the evidence for review. |
| revision_requested | Waiting (for the client) | A consultant asks for a revision with a reason. |
| verified_complete | Verified | A consultant accepts, with a second sign-off where the client's rule set asks for one. |
| closed | Closed | The firm closes it with an outcome. |

- **Four closing outcomes:** partly done, risk accepted, not applicable, replaced.
- **Lateness is not a state.** The due date is shown in red beside the status word.
- **Rules enforced in the database:** the allowed moves are defined once in the application and enforced again by a trigger. "Verified" is refused unless the latest review of the round is an accept and every requested piece of evidence is accepted or waived. A row policy refuses a review by the action's owner or by anyone who submitted in that round.
- **"Verified" means** the evidence for one action was accepted on that date. It does not show that the practice continues or that the business improved.
- **Evidence sequence (Figure 4.6):** the owner sends a file; the application checks the permission; the file type is checked three ways and the file is scanned for viruses; the database re-checks the move and records it; the consultant is told; after the review the owner is told the result.
- The firm can reopen a verified or closed action with a reason.

**Questions**

- **Q: What are the six status words?**
  A: Not started, In progress, Waiting, Needs attention, Verified and Closed. "Waiting" names who must act next, the firm or the client.
- **Q: Why eight states but only six words? (hard)**
  A: The database needs the detail to enforce the rules. Users need fewer, plainer words: draft and assigned both read "Not started", and the two waiting states both read "Waiting", with the side that must act named.
- **Q: What is the difference between Verified and Closed?**
  A: Verified means a consultant accepted the evidence. Closed means the firm ended the action without verification, with a stated outcome such as risk accepted or not applicable.
- **Q: Why is "late" not a state? (hard)**
  A: Lateness is a fact about the date, not a step in the work. An action can be late and in progress, or late and waiting for the firm, so the date is shown in red beside the status word.
- **Q: How do you make sure nobody verifies their own work?**
  A: A database row policy refuses a review by the action's owner or by anyone who submitted in that round. It is enforced in the database, not only in the interface.
- **Q: Why enforce the transitions in the database as well as in the application? (hard)**
  A: The same reason as for permissions: if the application has a mistake, the trigger still refuses an illegal move. "Verified" cannot be reached without a consultant's accept.
- **Q: What if the client disagrees with a revision request? (hard)**
  A: The owner sees the consultant's reason and can discuss it on the action. Whether there should be a formal second opinion is an open question for the firm.

---

## 15. Use cases from both sides

*Report: 4.2.6, Figures 4.7 and 4.8*

**Key points**

- There are two use-case diagrams: the firm's side (Figure 4.7) and the client's side (Figure 4.8).
- **Solid ovals** belong to the core design. **Dashed ovals** are planned for a later phase.
- The diagrams show each role's main uses, not every permission.
- **The firm writes the plan; the client reads and answers it.** No client role can create or edit a finding, a recommendation or an action's content.
- **The client shapes the plan in four ways:** its answer to each recommendation; asking for more time; giving an action to a colleague; a signed risk acceptance.
- **Only a consultant can make work count as Verified.**
- **Firm-side examples:** record an inquiry and run the conflict check; set up a client and name the lead; write and release the plan; review evidence; decide date requests; run meetings; write reports that a second person approves; start closing.
- **Client-side examples:** invite people; answer recommendations; start work and send evidence; say "I am stuck"; ask for more time; enter indicator values; confirm receipt of deliverables; reply to meetings.

**Questions**

- **Q: What is the main difference between the two sides?**
  A: The firm writes and changes the plan and verifies the work. The client reads the plan, answers it, does the work and sends evidence.
- **Q: How does a client answer a recommendation?**
  A: With agree, partly agree or disagree, and a reason. The firm may reply once.
- **Q: What is a risk acceptance?**
  A: The client formally accepts the risk of not carrying out a recommendation. The client admin or the sponsor signs it, and the firm can then close the action with the outcome "risk accepted".
- **Q: Does "confirm receipt" of a deliverable mean the client accepted it? (hard)**
  A: No. The report says "Received" does not mean accepted. It only records that the client got the file.
- **Q: How is a report sent to the client? (hard)**
  A: A report freezes its numbers, a second person approves it, and a person confirms the send. The system never sends a report by itself.

---

## 16. The AI assistant

*Report: 4.2.7, Figure 4.9, FR-12, FR-20*

**Key points**

- **Supporting role.** The assistant supports the core workflow and the consultant's judgement. It is not the centre of Selah.
- **Before any question:** a file is read by the assistant only when its uploader or that side's administrator switches this on. The file is cut into passages of about 1,200 characters at paragraph ends, and each passage is embedded with bge-m3.
- **The seven steps (Figure 4.9):**
  1. A signed-in person asks in Arabic or English.
  2. A **permission filter** keeps only what this person may see. The filter is part of the search query itself, which also runs under row-level security. A daily question limit applies where one is set.
  3. **Search** over those passages only: nearest by meaning plus best by keyword (with an Arabic spelling fold), merged. At most 12 passages go to the model.
  4. **Masking:** a rule-based scanner replaces sensitive numbers with tags. Names of people and organisations are masked unless the model is confirmed to be local.
  5. The **local model** (qwen3.5:4b, on the firm's own server) drafts an answer and must cite the passages it used.
  6. A **citation check** keeps only citations of passages that were actually supplied. An answer without support is shown as **"cannot confirm"**. Masked names are restored for the reader.
  7. The answer is shown with **citations** that open the file, the version and the page. An audit row is written without the question or the text.
- **Masked numbers (eight kinds):** national ID, Iqama, IBAN, card, phone, e-mail, passport and commercial registration numbers.
- **"The database filters; a model never decides who may see what."**
- **"The system suggests and a person decides."** The assistant never approves, closes or changes a record. Its drafts are never sent by the system. It gives no legal ruling.
- **Who can use it:** firm staff. For clients it is off until the firm offers it and the client's administrator agrees. It is never available to action owners.
- **Planned reference library (six sources):** the Saudi Capital Market Authority's corporate governance guide; the IFC Family Business Governance Handbook; the OECD Principles of Corporate Governance; the Balanced Scorecard (Kaplan and Norton); Good Strategy/Bad Strategy (Rumelt); and the Saudi Ministry of Economy and Planning's strategic-plan preparation guide. Each will be checked for its licence before it is added.

**Questions**

- **Q: Why a local model and not a cloud service? (hard)**
  A: Confidentiality. Clients' plans, many from family businesses, must not reach an outside AI service, so the design keeps real client files on the firm's own server. The trade-off is speed and answer quality, which we will measure next semester.
- **Q: How do you stop the assistant from leaking another client's data? (hard)**
  A: The permission filter is inside the search query, and the search runs under row-level security. A passage the person cannot open is never retrieved, so the model never sees it and cannot repeat it.
- **Q: Why not let the model decide what to show, with a strong prompt? (hard)**
  A: A prompt can be ignored or tricked. In the design the database filters before the model sees anything; the model never decides who may see what.
- **Q: How do you reduce hallucination? (hard)**
  A: The model answers only from supplied passages and must cite them. A check keeps only citations of passages that were actually supplied, and unsupported answers are shown as "cannot confirm". The reader can open the cited file and page.
- **Q: Does the citation check prove the answer is correct? (hard)**
  A: No. It proves the cited passage was really supplied. Whether the passage supports the claim is what we will evaluate next semester, following the citation and faithfulness studies in Chapter 2. The person still checks the source.
- **Q: Why both meaning search and keyword search?**
  A: Meaning search finds passages that say the same thing in different words. Keyword search catches exact terms and names. The design merges the two lists and keeps the best few.
- **Q: What is the Arabic spelling fold?**
  A: Arabic words are often written in more than one way, for example with different forms of the same letter. The fold treats these spellings as the same in keyword search.
- **Q: Why mask data if the model is local anyway? (hard)**
  A: Sensitive numbers are always masked, because the model does not need them to answer. Names are masked whenever the model is not confirmed to be local, so if that check fails, masking stays on. It is a safe default.

---

## 17. Design status, planned features and deployment

*Report: 4.2.8, Figure 4.10, Table 4.4, 4.2.9*

**Key points**

- Every feature carries one of three marks: **Set** (decided and designed), **To refine** (thought through, details open), **To plan** (still to write and think through).
- **Of 47 features: 13 Set, 25 To refine, 9 To plan.**
- **Three rules run through the whole design:** the firm writes the plan and the client answers it; only a consultant's review makes work Verified; the client enters its own business figures, which the firm links to recommendations and checks.
- **The nine "To plan" items (Table 4.4):** assessment help; workload and concern facts; decisions list and calendar; indicator help; own report templates; the client's own report page; assistant extensions and the reference library; renewal, pause and reason for ending; a re-check at 6 and 12 months.
- **Open details are mostly rules the firm or its clients must settle.** Examples in the report: whether declining a request for more time must carry a reason; what happens after the last reminder step; where real client data will be hosted.
- **Deployment design:** Docker Compose with nine parts: web application, database, file store, virus scanner, PDF service, mail service, jobs runner, AI service and local model server.
- **Two ways in:** a secure tunnel for demonstrations with sample data, and a direct reverse proxy for real data.
- **Operations in the design:** backups with an encrypted off-site copy, a restore drill, upgrade and rollback steps, and a checklist before going live. **Who hosts and operates the server is an open question for the firm.**

**Questions**

- **Q: What do Set, To refine and To plan mean?**
  A: Set is decided and designed. To refine is thought through with details still open. To plan is still to write and think through.
- **Q: More than half your features are "To refine". Is the design finished? (hard)**
  A: The core is designed. Most open details are rules that only the firm or its clients can decide, for example whether declining a date request needs a reason. We kept them as open questions rather than invent policy.
- **Q: Name three planned features and why they are needed.**
  A: Text recognition for scanned pages, because scanned board minutes are common. A re-check at 6 and 12 months, because change tends to fade after hand-over. A decisions list and calendar, because decisions are otherwise spread over many meeting pages.
- **Q: What is "workload and concern facts", and why no score? (hard)**
  A: It shows facts such as reviews waiting long, late work gathered in one department, or a project where nothing moved. It gives no score because the design shows facts for a person to interpret, not a judgement about people.
- **Q: How will Selah be deployed?**
  A: With Docker Compose, as nine containers. A secure tunnel is used for demonstrations with sample data, and a direct reverse proxy is designed for real data.
- **Q: Where will real client data be hosted? (hard)**
  A: That is an open question for the firm. The design is a self-contained deployment that can run on a server the firm controls, but who hosts and operates it is the firm's decision.

---

## 18. Interface design

*Report: 4.3, Figures 4.11 to 4.18*

**Key points**

- Made for consultants and for **client staff who are not technical**.
- **Arabic is the default and the layout runs right to left.** English is one click away.
- **One written screen standard for every page:** a clear title, one main action first, plain words, the same six status words on every list, and no judging words or colours on a client's numbers.
- **Each role opens on its own home page** that answers "what needs me now". The sidebar shows only the sections that role may use.
- **One component library (shadcn/ui)**, with a light and a dark theme, for desktop and tablet widths (768 pixels and wider).
- **The figures show the interface design, on sample data of a fictional firm and fictional clients.**
- **What the eight figures show:** lead consultant's home (4.11); client administrator's home (4.12); one action as the reviewing consultant sees it (4.13) and as its owner sees it, with discussion and history (4.14); the project Progress tab (4.15); the assistant card with a cited answer (4.16); and an action page and a new action owner's home in English, dark mode, at tablet width (4.17, 4.18).
- **Progress tab:** the share of work a consultant verified and plain counts (waiting for review, late, stuck, no activity), with no health word or colour verdict.
- **Help:** tooltips for status words, roles and icon-only buttons; a first-visit line; empty lists that say what will appear; a guide for each role in Arabic and English.
- **Accessibility:** every state has a word as well as a colour; every link, button and form field has a name; enough contrast in both themes; every task can be done from the keyboard. These will be checked on every screen next semester, in both languages.

**Questions**

- **Q: Why Arabic first?**
  A: The firm and its clients are Saudi organisations and their staff work mainly in Arabic. English is available from the same screens.
- **Q: Are these real screens? (hard)**
  A: They show the interface design, on sample data of a fictional firm and fictional clients. Developing the system and evaluating it are next semester's work, reported in Chapter 5.
- **Q: Is this already working? (hard)**
  A: This semester we present the plan and the design: requirements, architecture, data model, workflow and interface. The prototype will be developed and evaluated next semester, and we will not claim results before we have measured them.
- **Q: Why "no judging words or colours" on client numbers? (hard)**
  A: A number such as late actions may have a good reason, and Selah does not verify business impact. The design shows counts and facts and leaves the interpretation to the consultant and the client.
- **Q: How does the design support accessibility?**
  A: Status is given as a word as well as a colour, every control has a name, contrast is kept in both themes, and every task can be done from the keyboard.
- **Q: How did you design the screens? (hard)**
  A: From the role needs in Section 4.1.4: each role's home page answers "what needs me now". All screens follow one written screen standard and use one component library, so they stay consistent.

---

## 19. What comes next semester (Chapter 5)

*Report: 4.1.6, 4.1.7.4, 4.2.3, 4.3.4, and the Chapter 5 outline in the template*

**Key points**

- **Chapter 5 has three parts in the template:** methods, algorithms, tools and techniques (with trade-offs and a selection-criteria table); results achieved and benchmarking; the test plan, with test cases and the test report.
- **What we will develop:** the core design first: the action cycle with evidence and review, then meetings, reports, files and the assistant with citations.
- **What we will evaluate, as stated in the report:**
  - the scenario walkthroughs on the working system, in Arabic and English;
  - the **isolation sweep**: every record's address opened as every account that must be refused;
  - the assistant: whether sources support the answers, and whether missing information is handled properly;
  - response times, measured separately for ordinary operations, document processing and AI responses;
  - accessibility on every screen, in both languages;
  - reliability: the core workflow with the AI service off, and backup and restore.
- **Evaluation data:** representative roles and synthetic or properly anonymised data.
- **Trade-offs to justify with measurements:** local model against hosted; the size of the local model; the embedding model; keyword, meaning or combined search; one database with row-level security against other designs.
- **Rule for Chapter 5:** every number will come from a run the team made and recorded. A value that was not measured will be written as "not measured".
- **Chapter 6** will cover findings and contributions, limitations, lessons and skills learned, and future work.

**Questions**

- **Q: What will you do next semester?**
  A: Develop the prototype in increments, test it throughout, evaluate it against the requirements and scenarios, and write Chapters 5 and 6.
- **Q: How will you measure success? (hard)**
  A: By four things the report names: whether the scenario walkthroughs pass for each role; whether the isolation sweep returns no data to an account that must be refused; whether the assistant's sources support its answers; and whether consultants and client users find it usable.
- **Q: How will you evaluate the assistant? (hard)**
  A: On a set of questions over sample documents in Arabic and English: whether the right passages are retrieved, whether the answer is supported by its citations, and whether it says "cannot confirm" when the answer is absent. This follows the measures of the studies in Section 2.3.8.
- **Q: Will you test with real users? (hard)**
  A: The report says consultant and client usability must be assessed before drawing conclusions about practical value. We plan a session with the firm's consultants if the firm agrees; real client data will not be used.
- **Q: What will you compare your results with?**
  A: Mostly our own targets and alternatives: one search method against another on the same questions, and measured values against the requirements of Chapter 3. Figures from other studies are context only, because their data differs.
- **Q: What is the biggest technical risk next semester? (hard)**
  A: The speed and quality of a small local model on the available server. The design limits the risk: the core workflow does not depend on the assistant, and slow AI work runs as background jobs.

---

## Rapid-fire

1. **What is Selah?** A web platform connecting a consulting firm with its clients to carry recommendations through after hand-over.
2. **Who is the partner firm?** Maayish Consulting.
3. **What is the core chain?** Finding, recommendation, owner and due date, action, evidence, consultant review, follow-up.
4. **How many account roles?** Five: firm admin, consultant, client admin, client manager, action owner.
5. **How many stored action states?** Eight.
6. **The six status words?** Not started, In progress, Waiting, Needs attention, Verified, Closed.
7. **Who can make an action Verified?** Only a consultant, never the owner or the AI.
8. **How many functional requirements?** Twenty-two, FR-01 to FR-22.
9. **Maximum file size?** 20 MB.
10. **Smallest supported screen?** 768 pixels wide.
11. **Default language and direction?** Arabic, right to left; English is one click away.
12. **Database?** PostgreSQL 16 with pgvector.
13. **Answer model and embedding model?** qwen3.5:4b and bge-m3, both local through Ollama.
14. **Passage size and how many reach the model?** About 1,200 characters; at most 12 passages.
15. **What does a refused request return?** "Not found", and the refusal is logged.
16. **Development methodology?** Agile, in short sprints.
17. **Budget?** SAR 0 additional cost, plus optional printing.
18. **Feature status counts?** 47 features: 13 Set, 25 To refine, 9 To plan.
19. **Default reminder ladder?** 3 days before the due date, when overdue, after 7 days, after 14 days.
20. **What does the assistant say when it has no support?** "Cannot confirm".

---

## Tough questions to prepare together

Agree on these answers as a team. Decide who answers which.

**1. Why not use an existing tool such as a project-management or task-tracking product?**
General tools track tasks. They do not model the consulting relationship: a plan the firm writes and the client answers, evidence that only a consultant can verify, a visible difference between "sent for review" and "verified", strict separation between clients, and an Arabic-first interface. Chapter 2 finds the pieces exist separately; the gap is their combination in this context.

**2. Why a local model? It will be slower and weaker than a cloud model.**
Because the first requirement is confidentiality. The clients are separate companies, often family businesses, and their plans must not reach an outside AI service. We accept lower speed and a smaller model as the price, we will measure both next semester, and the core workflow does not depend on the assistant.

**3. How do you prevent leaks between clients?**
Access is decided twice: a permission check in the application and row-level security in the database, on every table. A refused request gets "Not found". The same limits apply to notices, mail, search, exports and the assistant. Next semester an isolation sweep will test every record's address against every account that must be refused.

**4. What if the AI is wrong?**
The design assumes it can be. The assistant only answers from supplied passages, must cite them, and shows "cannot confirm" when there is no support. Its output is labelled, and it never approves, closes, changes or sends anything. A consultant makes every decision. How a wrong answer should be reported is an open question for the firm.

**5. How will you measure success?**
Against what the report sets: the scenario walkthroughs on the working system in both languages; the isolation sweep; whether the assistant's sources support its answers; response times against targets we will agree; accessibility checks; and usability with consultants and client users. We will report measured values only.

**6. What does the firm actually get?**
A view it does not have today: for every client and project, which recommendations have owners, which actions are late or stuck, which evidence is waiting for review and which work a consultant has verified. It also gets a record of the whole engagement, from inquiry to closing, and reports that count only verified work.

**7. Why Agile?**
The parts are connected and some are technically uncertain, especially access control and the local AI. Increments let us find problems early, test continuously and use feedback from the supervisor and the firm. The core action cycle comes first, so the most important part exists early.

**8. Is this already working? Are these real screens?**
This semester we present the plan and the design, Chapters 1 to 4. The figures show the interface design on sample data of a fictional firm and fictional clients. Developing and evaluating the system is next semester's work and will be reported in Chapter 5. We do not claim any results today.

**9. The title says "AI-assisted", but you say AI is not the main feature. Which is it?**
Both are true. The platform is the workflow; the AI assists it. That matches the literature, which supports AI that helps professionals while they keep the final judgement, and it matches what the firm needs most, which is follow-up.

**10. What is your contribution, if every piece already exists?**
The combination and its evaluation: one shared consultant and client workflow from finding to verified action, with client isolation enforced in the database, and an Arabic-first assistant that respects those same permissions and cites its sources. Chapter 2 shows this combination is rarely evaluated.

---

## Numbers and names to know

| Item | Value |
|---|---|
| Project title | Selah: An AI-Assisted Platform for Implementing and Tracking Consulting Recommendations |
| Meaning of the name | صِلَة, connection |
| Partner firm | Maayish Consulting |
| University and college | Imam Abdulrahman Bin Faisal University, College of Computer Sciences and Information Technology |
| Group | Group 30, six students |
| Supervisor | Dr. Dhiaa Abdulrab Ali Musleh |
| Committee | Dr. Irfan Ullah Abdurrab, Ms. Hanouf Algofari |
| Objectives | 5 |
| Out-of-scope items | 6 |
| References in the literature review | 31, in eight themes |
| Hospital study (Wrigstad et al.) | 289 recommendations; action on 45%, none on 33%, unknown 22% |
| Shamel platform (General Court of Audit) | more than 800 audited entities |
| WBS tasks and weeks | 6 tasks: 3, 4, 3, 3, 10, 4 weeks |
| Reserve | GP1: 3 weeks (13 of 16 used). GP2: 2 weeks (14 of 16 used) |
| Milestones | 6 |
| Budget | SAR 0, plus optional printing |
| Functional requirements | FR-01 to FR-22 |
| Core requirements | FR-04 to FR-08 |
| Non-functional areas | 7 |
| File size limit | 20 MB |
| Screen width | 768 pixels and wider |
| Reminder ladder (default) | 3 days before, when overdue, after 7 days, after 14 days |
| Check-ins after hand-over | 30, 60, 90 days |
| Access confirmation by administrators | every 90 days |
| Engagement-end reminder | within 30 days of the end |
| Methodology steps | 7 written results (Figure 4.1) |
| Feature areas | 9 |
| Decision points | 8 (Table 4.1) |
| Scenario walkthroughs | 9 |
| Account roles | 5 |
| Permission check | 6 questions, one policy table |
| File labels | shared, firm-only, client-private, personal |
| Stored action states | 8: draft, assigned, in_progress, blocked, awaiting_review, revision_requested, verified_complete, closed |
| Status words | 6: Not started, In progress, Waiting, Needs attention, Verified, Closed |
| Closing outcomes | 4: partly done, risk accepted, not applicable, replaced |
| Assistant flow | 7 steps (Figure 4.9) |
| Passage size | about 1,200 characters |
| Passages sent to the model | at most 12 |
| Files attached to a question | up to 3 |
| Kinds of masked numbers | 8 |
| Answer model | qwen3.5:4b, local, through Ollama |
| Embedding model | bge-m3 |
| Reference library (planned) | 6 sources |
| Feature status | 47 features: 13 Set, 25 To refine, 9 To plan |
| Web application | Next.js, TypeScript, shadcn/ui |
| Database | PostgreSQL 16, pgvector, row-level security |
| File store, virus scan, PDF | RustFS (S3-compatible), ClamAV, Gotenberg |
| AI service | Python, FastAPI |
| Reverse proxy | Caddy |
| Deployment | Docker Compose, 9 parts |
| Interface figures | 8 (Figures 4.11 to 4.18) |
| Design diagrams | architecture, permission model, ER diagram, state diagram, sequence diagram, two use-case diagrams, assistant flow |

---

## Notes for the team (not for the presentation)

These are points where the report may draw a question. Agree on an answer before the day.

- **Existing-software comparison.** Section 2.4 refers to "the software comparison", and the template asks for a feature table of existing applications. Check that the submitted report shows this table. If it does not, be ready to say which kinds of tools you compared and that the table will be added.
- **Risk management.** Section 3.1 mentions risk management in its opening line, but the plan has no separate risk section. If asked about risks, use the schedule constraints (Table 3.4), the reserve weeks and the re-estimation process.
- **Embedding model.** Chapter 2 cites two studies where E5 retrieved best in Arabic; the design uses bge-m3. Use the answer in Section 5 and promise the comparison in Chapter 5.
- **Tool list.** Table 3.6 lists "React, TypeScript" and "Cloudflare and Resend if selected", and mentions testing on mobile devices. Chapter 4 names Next.js (which is built on React) and excludes a phone layout. Say that Chapter 4 is the settled design.
- **Response-time targets** are not set in the report. Do not quote any figure.
- **Do not quote** test counts, answer times or defect counts from any working notes. None of them is in the report.
