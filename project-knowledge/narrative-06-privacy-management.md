# Privacy Management — Demo Narrative Framework
**Demo Slot:** 45 minutes | **Full Slot:** 60 minutes
**Use for:** Any Privacy Management demo — especially incumbent-displacement deals (OneTrust, TrustArc, BigID) where the prospect already owns IRM
**Instance:** your demo instance | **Release:** Australia (default)

---

## ⚠️ SKU Scope — Confirm Before Building

**Privacy Management is an IRM add-on, sometimes bundled.** Confirm it is in scope before promising any of the capabilities below. Related scope traps specific to privacy demos:

| Capability | Where it lives | Handling |
|---|---|---|
| Privacy data inventory (RoPA / Processing Activities) | Privacy Management | Core — safe once Privacy is confirmed |
| DPIA / PIA / Transfer Impact Assessment | Privacy Management (Smart Assessment Engine) | Core |
| Data Subject Rights (DSR / PDR) | Personal Data Rights — included with Privacy Management add-on | Core |
| Privacy Cases / Breach Management | Privacy Case Management — included with Privacy Management add-on | Core |
| Policy & Notice lifecycle | Policy & Compliance (IRM Pro) | Safe if they own IRM Pro |
| Multi-framework authority documents | Privacy Content Accelerator + P&C | Core |
| **Consent & Preference Management (cookie banners, preference center)** | **NOT a ServiceNow capability** | **Integration with OneTrust/TrustArc, not replacement. See note below.** |
| **Vendor / Third-Party privacy risk** | **TPRM — separate SKU** | Don't demo unless TPRM confirmed. Acknowledge as integration point only. |
| AI model ↔ processing activity linkage | **AI Control Tower — separate SKU** | Only if AICT confirmed. |
| Now Assist for IRM (DSR summarization, DPIA drafting) | **Add-on** | Only if confirmed. Plant lightly if relevant. |

### The Consent Management gap — handle proactively

ServiceNow Privacy Management does **not** provide consent-capture UX — no cookie banner, no customer-facing preference center. What it does natively is **document lawful basis and consent context** inside processing activities. For consent UX, ServiceNow integrates with purpose-built tools rather than replacing them.

**This is the single most common derailer in a privacy demo.** Handle it one of two ways depending on the deal:
- **If consent is explicitly out of scope** (e.g., the prospect keeps it on their incumbent tool): get that alignment confirmed *before* the demo and surface it on the coverage slide, not mid-demo. Let the customer's sponsor frame it if they will.
- **If consent comes up unprompted:** acknowledge it cleanly and immediately — "that's an area where we integrate rather than replace" — and move on. Do not get defensive or dwell.

Never let the consent gap be *discovered* mid-demo. Name it on your terms, early, or answer it crisply when asked.

---

## Two Themes to Weave Throughout

These two messages differentiate ServiceNow against standalone privacy tools and should recur at every capability moment. They are especially powerful in a displacement deal.

1. **Out-of-the-box first.** At each capability, note that it ships OOTB and that the customer should *adopt* the model rather than customize it — this keeps them on the upgrade path. Standalone privacy tools carry heavy configuration burden; the platform's opinionated model is a feature, not a limitation.

2. **Content evolves with regulation.** ServiceNow ships new authority-document content packs (CCPA, LGPD, DPDPA, NIST Privacy, etc.) as regulations emerge. The customer *activates* content rather than authoring and maintaining it by hand. Contrast directly with the manual content maintenance a standalone tool requires.

---

## Required Intake (privacy-specific)

In addition to the standard SKU / personas / trigger / time / account questions in `narrative-00-how-to-use.md`, confirm:

1. **Is Privacy Management confirmed in scope?** (It's an add-on — don't assume.)
2. **Is this a displacement deal or greenfield?** Are they running an incumbent privacy tool (OneTrust, TrustArc, BigID) today? Displacement changes the entire framing toward consolidation.
3. **Do they already own IRM?** If yes, the "Privacy joins what you already run" platform story is your strongest close. Confirm which adjacent products they run (IRM Pro, TPRM, SecOps, ITSM).
4. **Is consent in or out of scope?** See the consent note above — settle this before the demo.
5. **Audience altitude — executive or practitioner?** Executives want breadth and outcomes; practitioners want workflow depth. This narrative defaults to a breadth-first capability survey; deepen individual acts for a practitioner room.
6. **Has a POC already happened?** If core capability is already validated, the goal shifts from proving capability to inspiring a new stakeholder — lean into breadth and the platform story.

---

## Pre-Demo Conversation (5 minutes — before opening the platform)

Don't open the platform first. Open with a question that surfaces their current pain. For a displacement deal:

> *"Before I show you anything — when your IT team onboards a new business application today, what's the process for your privacy team to find out about it and assess it? Is there a defined workflow, or does someone have to notice and tell you?"*

Listen for the gap between IT's world and the privacy team's world — that gap is your opening. Then bridge:

> *"What I want to show you is what it looks like when your privacy program lives on the same platform your IT team already uses to manage applications and assets — not connected to it through an API, but actually running on it. Let me show you what that looks like."*

**If a POC already happened and a new stakeholder is in the room,** reframe the opening toward inspiration:

> *"You've already validated the core capability. What I want to do today is widen the lens — show you the full breadth of what the platform does across your privacy program, so you can see where this goes beyond what you tested."*

---

## Slide Intro (5 minutes — optional but recommended for executive rooms)

If the audience knows the incumbent tool but not ServiceNow's broader footprint, open with 3–4 slides:

1. **Cover** — Privacy Management / [Customer name]
2. **Coverage map** — two columns: topics covered live | topics framed separately (consent, TPRM if applicable). This is your air cover on scope — it lets the room see the agenda without anyone having to verbally raise the consent gap.
3. **Privacy joins what you already run** — if they own IRM: the platform fabric (IRM, TPRM, SecOps, ITSM), shared controls/risks/policies, native Privacy Case ↔ Security Incident linkage, shared vendor data model with TPRM.
4. **Two principles you'll see reinforced** — Adopt out of the box | Content evolves with regulation.

> **🗣 BRIDGE:** *"That's the framing. Let me get into the platform — starting with how privacy data gets onto your radar in the first place."*

---

## ACT 1 — Data Mapping & Inventory (8 minutes)
*Emotional beat: "This is our actual data, not a spreadsheet."*

**Navigate to:** Privacy Workspace → Home → Processing Activity tab → filter to a mature lifecycle state (Monitor)

> **🗣 SAY:** *"This is the Privacy Workspace — your privacy team's operational home. Four tabs: Processing Activities, Risk & Compliance, Operations, Privacy Cases. This isn't a report someone ran this morning — it's live. When a processing activity changes state or a control attestation comes back, it updates automatically."*

**Open a fully-built processing activity in Monitor state** (pick one rich with information objects, data subjects, and regulatory details).

> **🗣 SAY:** *"What you're looking at isn't a spreadsheet someone maintains by hand. This is your CMDB and your business processes, with the privacy context layered on top. The information objects on this activity are classified, sensitivity-tagged, and queryable across every processing activity. If your privacy office gets a regulator request asking where a specific category of personal data is processed, that's a one-click query, not a six-week project."*

Walk three things on the record:
- **Information Objects** — what personal data is processed
- **Data Subjects** — who it's about (flag vulnerable categories where present)
- **Regulatory Details panel** — high-risk indicators (vulnerable populations, large-scale, innovative tech, automated decision-making, cross-source matching)

> **🗣 SAY:** *"The platform knows when you're processing data about vulnerable populations and raises the review thresholds accordingly. These high-risk flags aren't manual — they're driven by the assessment responses."*

**Open the Data Lineage / Hierarchy tab.**

> **🗣 SAY:** *"This is the data lineage view. When personal data flows from one activity downstream into another, we track that relationship. When a data subject withdraws consent or files a deletion request, you can trace every downstream system their data reached without a fire drill."*

> **⚡ PAUSE.** *"When a regulator asks where personal data goes after it's collected, you show them — you don't describe it from memory or assemble a spreadsheet."*

> **🟢 OOTB:** *"The whole data model — processing activities, information objects, data subject types, the high-risk flags — is out of the box. Your team populates it; the schema comes from the platform. As we ship updates, you stay on the upgrade path automatically."*

> **🗣 TRANSITION:** *"Now let me show you how a new system gets onto this radar in the first place — that's Privacy by Design."*

---

## ACT 2 — DPIA + Privacy by Design (6 minutes)
*Emotional beat: "We catch risk at intake, not after."*

**Navigate to:** Employee Center → GRC Tasks → Privacy Impact Assessment intake form (show the entry point only)

> **🗣 SAY:** *"This is how a new application gets registered. A product owner submits this when they're standing up a system that touches personal data. They don't need a Privacy Management license — they respond inside the ServiceNow instance they already use."*

**Navigate to a completed Privacy Impact Assessment** and walk it.

> **🗣 SAY:** *"Privacy by Design isn't a slogan here — it's a gated workflow. High-risk screening responses auto-escalate to a full DPIA and route to your privacy team. The controls that need to be in place get pre-suggested based on the answers. You catch privacy issues at intake, not after the system is built."*

Reference **Transfer Impact Assessment** for international transfers (GDPR Chapter V).

> **🗣 SAY:** *"For international transfers, the TIA documentation stays linked to the processing activity — it doesn't live in a separate file."*

> **🟢 OOTB:** *"The DPIA template, screening logic, and auto-application of controls are all out of the box. You configure the questions if needed — but the workflow driving them is the platform's."*

> **🗣 TRANSITION:** *"Say the DPIA tells us this system is subject to several regulations at once. Here's how the platform handles that — and how it adapts as new laws land."*

---

## ACT 3 — Multi-Regulation + Evolving Content (8 minutes)
*Emotional beat: "We stop maintaining regulations by hand." — the incumbent contrast moment*

**Navigate to:** Privacy Workspace → Risk & Compliance tab → Authority Documents

> **🗣 SAY:** *"For an organization operating across jurisdictions — GDPR, HIPAA, CCPA, LGPD, India's DPDPA, individual US state laws — the wrong way to manage compliance is to run separate programs in parallel and reconcile them at audit time. Here, you map your controls once and the framework does the satisfaction rollup."*

**Drill into one authority document** — citations → control objectives → controls. Then **open a control on a processing activity** and show it satisfies multiple authority documents at once.

> **🗣 SAY:** *"One control attestation rolls up to multiple frameworks in a single update. Your team attests once; the platform tells you which frameworks that satisfies and which still need attention."*

**Show the Privacy Content Accelerator** (activation UI).

> **🗣 SAY:** *"This is the real operational difference from a standalone tool over time. When a new regulation lands, you don't kick off an internal project to figure out what citations and controls to load — we ship that content as a pack. You activate it. Your existing processing activities re-evaluate against the new framework automatically."*

Light mention of **Policy & Notice lifecycle** if they own IRM Pro. Don't dwell.

> **🟢 OOTB:** *"Multiple frameworks ship pre-built. The control objectives, citations, and satisfaction logic are all out of the box. Activate what you need; don't author it."*

> **🗣 TRANSITION:** *"Now let's look at what happens when a data subject exercises their rights."*

---

## ACT 4 — Data Subject Rights Management (8 minutes)
*Emotional beat: "The orchestration burden disappears." — often the strongest single act*

**Navigate to:** Personal Data Rights Workspace → Requests list → open an in-flight request (Access or Erasure)

> **🗣 SAY:** *"This is a data subject exercising a right — say, a request for access to everything you hold about them. The clock starts the moment it lands."*

**Open the Action Tasks tab** — show the auto-generated tasks routed to data owners. Click into one.

> **🗣 SAY:** *"These tasks weren't manually routed. The Data Owner Registry maps asset types to data owners. When the request came in, the platform read it, identified which assets were in scope, found the data owners, and generated the tasks — assigned to the right people, with a full audit trail. From receipt to assignment in seconds."*

> **⚡ EMPHASIZE:** *"Most DSR programs spend 60 to 80 percent of their total effort just on routing and triage — figuring out who owns the data, building the work, chasing fulfillment. That work disappears here. Your team focuses on the actual fulfillment, not the orchestration."*

> **🟢 OOTB:** *"The request types, the action-task generation, the Data Owner Registry routing — all out of the box. Your team populates the registry once; the platform does the rest."*

> **🗣 TRANSITION:** *"That's a routine right being exercised. Let me show you what happens when something goes wrong — a potential breach."*

---

## ACT 5 — Incident & Breach Management (6 minutes)
*Emotional beat: "Our notification clock runs itself."*

**Navigate to:** Privacy Workspace → Privacy Cases tab → open a case in Investigate state

> **🗣 SAY:** *"Your incident surface runs from a misdirected email with one record, to a lost laptop, to a system exposure. Each triggers different obligations. GDPR is 72 hours from awareness. HIPAA is 60 days plus a media threshold at 500 individuals. Some US states require 30 days. Without a system like this, you're tracking those clocks in spreadsheets and hoping nothing slips. Here, every case has its notification clock running automatically against the regulations that apply to the data subjects involved."*

Walk the lifecycle: Detect → Investigate → Assess Breach → Notify → Remediate. Show or initiate the **Breach Assessment** (jurisdictional notification analysis).

**SecOps integration** (if they own SecOps):

> **🗣 SAY:** *"When your CSIRT logs a security incident that touches personal data, the link from Security Incident to Privacy Case is automatic. Your CISO and your CPO see the same incident from their respective angles."*

**RadarFirst plant** (often unknown to prospects):

> **🗣 SAY:** *"One thing worth mentioning that doesn't always come up — for jurisdictional breach analysis, we integrate with RadarFirst. You initiate the breach assessment from ServiceNow, send it to RadarFirst for the multi-jurisdictional notification determination, and the report comes back into the platform. It's an option, not a requirement — but worth knowing it exists."*

> **🟢 OOTB:** *"The case lifecycle, breach assessment, anonymous reporting, and SecOps integration are all out of the box. RadarFirst is a configurable partner integration."*

> **🗣 TRANSITION:** *"Last stop — let me pull up to executive altitude and show you what all of this rolls up to."*

---

## ACT 6 — Reporting, Dashboards & Audit Readiness (5 minutes)
*Emotional beat: "We can answer the regulator with evidence, anytime." — most compressible act*

**Navigate to:** Privacy Workspace → Home (the four tabs now read in context)

> **🗣 SAY:** *"These four tabs are live dashboards. Processing activities by lifecycle and criticality. Control posture and framework satisfaction. Assessment workload and overdue items. Open cases and notification windows. This is what your privacy team operates from daily — and it's the same data your auditor sees."*

**Drill into an open issue** tied to a control failure → show the **activity log / audit trail**.

> **🗣 SAY:** *"Two things matter here. First — this isn't a separate audit module. The data your team uses daily is the data your auditor sees. No end-of-quarter scramble to extract from operational systems into a reporting layer. Second — every state change, every attestation, every approval is in the activity log with the user and timestamp. When a regulator asks how you managed a risk over the past three years, the platform tells the truth, with evidence."*

Reference **Platform Analytics** for custom board-level dashboards.

---

## CLOSE (2 minutes)

Return to the home page. Let the dashboard sit on screen.

> **🗣 SAY:** *"What you're looking at is your privacy program — not a tool you manage separately from your business, but something that runs with it. Your applications, your processes, all in one place. Your assessments go to business owners already in ServiceNow. Your issues route to the teams who can fix them. Your audit trail is built automatically. Two themes throughout — out of the box first, and content that evolves with regulation."*

For a displacement deal, close with the question that forces the comparison:

> **🗣 ASK:** *"When you think about renewing [incumbent tool] — what would it take for moving to ServiceNow to be the right decision?"*

**Let them answer. Then stop talking.**

---

## Demo Instance Prep Checklist (generic)

Confirm the following are in place before the demo. Use data themed to the prospect's industry where possible.

- [ ] Privacy Workspace home renders with all 4 tabs populated with meaningful data
- [ ] 3–4 processing activities across lifecycle states (Discover, Review, Monitor), at least one fully built out
- [ ] At least one processing activity showing **upstream/downstream data lineage** — the strongest single visual; do not skip
- [ ] At least one processing activity with **regulatory details / high-risk flags** populated
- [ ] At least one **completed PIA/DPIA** to walk through, showing auto-applied controls
- [ ] Multiple **authority documents** activated (GDPR, HIPAA, CCPA, etc.) with citations and control objectives visible
- [ ] **Privacy Content Accelerator** activation UI reachable (for the evolving-content moment)
- [ ] At least one **in-flight DSR/PDR** with auto-generated action tasks and a populated **Data Owner Registry**
- [ ] At least one **Privacy Case** in Investigate state, ideally with a breach assessment
- [ ] At least one **open issue** tied to a control failure (for the Act 6 drilldown)
- [ ] Employee Center → GRC Tasks PIA submission path tested (for Act 2)
- [ ] If showing SecOps linkage: a Privacy Case linked to a Security Incident
- [ ] A clean backup tab open on Privacy Workspace home for recovery

---

## Timing Guide

| Section | Time |
|---|---|
| Pre-demo conversation | 5 min |
| Slide intro (optional) | 5 min |
| Act 1: Data Mapping & Inventory | 8 min |
| Act 2: DPIA + Privacy by Design | 6 min |
| Act 3: Multi-Regulation + Evolving Content | 8 min |
| Act 4: DSR Management | 8 min |
| Act 5: Incident & Breach | 6 min |
| Act 6: Dashboards + Audit Readiness | 5 min |
| Close | 2 min |
| **Demo total (with slides)** | **~53 min** |

If running behind: compress Act 6 first (execs grasp dashboards quickly), then Act 2 if the DPIA capability is already validated or lower priority.

---

## Adaptation Notes

### Displacement vs. greenfield
- **Displacement** (incumbent privacy tool in place): lead with the consolidation story. The "Privacy joins what you already run" platform framing and the OOTB / evolving-content themes are your differentiators. Close on the renewal-comparison question.
- **Greenfield** (no privacy tool today): lead with the operational pain of manual privacy management — spreadsheets, email-driven intake, no single source of truth. The platform story still applies but the comparison is against manual process, not a competitor.

### Executive vs. practitioner room
- **Executive:** breadth-first as written. Lean on dashboards (Act 6) and the platform story. Keep workflow detail light.
- **Practitioner:** deepen Acts 1, 4, and 5 — the data model, the DSR workflow, and the breach lifecycle. Compress the slide intro and the platform-story framing; this audience cares about how the work gets done.

### Industry flavor
Theme the demo data to the prospect's industry for resonance:
- **Healthcare / Pharma:** clinical trial subjects, patients, pharmacovigilance, HCP data, patient assistance programs; HIPAA + GDPR + clinical trial regs
- **Financial Services:** customers, account holders, KYC data, marketing consent; GLBA + CCPA + GDPR
- **Retail / Consumer:** customers, loyalty members, marketing data; CCPA/CPRA + state laws + GDPR

### Competitive (incumbent privacy tool)
Don't change the story — add one contrast line at each capability moment around the cost and friction of running a standalone tool alongside ServiceNow (two data models, a sync layer to maintain, a second portal for business owners). Don't dwell; plant the friction point and move on.

### If only IRM Pro is in scope (Privacy not yet purchased)
This becomes a "what Privacy Management would unlock" conversation rather than a live capability tour. Show what they can document today with Policy & Compliance, then frame the privacy-specific capabilities (Processing Activities, DSR, Privacy Cases, DPIA) as the add-on value. Do not demo privacy-add-on features as if already owned.
