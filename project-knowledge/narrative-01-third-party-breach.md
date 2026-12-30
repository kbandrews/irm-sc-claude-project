# Demo Narrative 01: The Third-Party Breach
**Trigger:** Third-party vendor breach or failure  
**Primary Persona:** CISO / Chief Risk Officer  
**Supporting Personas:** GRC Manager, IT Risk Analyst  
**Slot:** 45–60 min  

---

## ⚠️ SKU Requirement
**This narrative requires TPRM (Third-party Risk Management) — a separate SKU from IRM.**  
Confirm TPRM is in scope before using this narrative. If only IRM Pro is confirmed, use Narrative 02 instead.

---

## The Setup (Before the Demo Starts)

A critical SaaS vendor — one that processes customer PII and integrates directly into the company's core operations — has disclosed a breach. It's a Friday afternoon. The CISO has 30 minutes before a call with Legal and the Board's Risk Committee. They need to answer three questions they currently cannot:

1. What data did this vendor have access to?
2. What controls were we relying on them to maintain?
3. Which of our other vendors have similar access and similar risk profiles?

Right now, the answers are in spreadsheets, email threads, and a SharePoint folder nobody has touched in eight months.

**This is where the demo begins.**

---

## Why Each Persona Cares

| Persona | Their Fear | What They Need to See |
|---|---|---|
| CISO / CRO | Board exposure, regulatory notification timelines, "did we know?" scrutiny | Real-time visibility, defensible process, executive reporting |
| GRC Manager | They own the vendor program and are about to be asked why this wasn't caught | That the platform would have surfaced this risk before the breach, not after |
| IT Risk Analyst | They'll be doing the forensics — mapping vendor access, pulling contracts, reassessing controls | Workflow efficiency, evidence trail, audit-readiness |

---

## Story Arc — Platform Capabilities in Narrative Order

### Act 1: The Call Comes In (Minutes 1–10)
*Emotional beat: Chaos → First moment of control*

Open in the **TPRM Workspace**. Don't explain what it is — just say:

> "It's Friday at 4pm. Your CISO just called you. The vendor is Acme Cloud Services.  
> In the old world, you'd be digging through spreadsheets right now.  
> In this world — here's what you already know."

Show the vendor profile: contract dates, data classification, inherent risk tier, last assessment score, open findings. Let the completeness of that single screen land before moving on.

**Capabilities surfaced naturally:**
- Vendor profile / entity record
- Data classification and access scope
- Inherent risk tier and scoring history

**Transition line:** *"The CISO now has something to take into that Board call. But the GRC Manager has a harder question to answer — why didn't we see this coming?"*

---

### Act 2: Should We Have Known? (Minutes 10–22)
*Emotional beat: Defensiveness → Confidence in the process*

Switch to the **assessment history** for the vendor. Show the last inherent risk questionnaire, the control attestations, any open issues or exceptions. If there's a gap — controls that were attested but never verified — let that land naturally rather than hiding it.

> "This is the moment every GRC manager dreads. But look at what the platform gives you:  
> a complete, timestamped audit trail of every assessment, every attestation, every exception.  
> You didn't miss this — you had an open finding on control X, dated six weeks ago,  
> with a remediation task assigned. That's a defensible position."

Then pivot to **continuous monitoring** — show how the platform can be configured to automatically trigger a reassessment when a vendor's risk score crosses a threshold, rather than waiting for the annual cycle.

**Capabilities surfaced naturally:**
- Assessment history and audit trail
- Control attestation and exception tracking
- Continuous monitoring / automated triggers
- Issue and remediation workflow

**Transition line:** *"Now the CISO has the vendor covered. But the Risk Committee is going to ask: what about everyone else like them?"*

---

### Act 3: Who Else Is Exposed? (Minutes 22–35)
*Emotional beat: Isolated incident → System-wide confidence*

This is the most powerful moment in the demo. Run a **risk intelligence report** filtered by data classification tier and control effectiveness score. Show a list of vendors with similar access profiles and similar or lower assessment scores.

> "In the old world, answering this question takes two weeks and three people.  
> In this world, it takes about 30 seconds — and you have it before the Board call ends."

Then show how that list can be converted directly into a **bulk reassessment campaign** — automated questionnaires sent to all vendors in the tier, with SLA tracking and escalation built in.

**Capabilities surfaced naturally:**
- Risk intelligence reports and scoring
- Vendor segmentation / filtering
- Bulk assessment campaigns
- SLA and escalation workflows

**Transition line:** *"The CISO has the story. The GRC Manager has the process. Now let's show the analyst what their Monday morning looks like."*

---

### Act 4: The Monday Morning Response (Minutes 35–48)
*Emotional beat: Overwhelm → Structured, manageable workflow*

Switch to the **analyst persona**. Show the task queue generated from the bulk campaign — pre-populated with vendor context, assessment templates, due dates, and escalation paths. No inbox triage, no manual tracking.

Walk through one vendor assessment end-to-end: questionnaire sent, response received, automated scoring, issue flagged, remediation task created and assigned, notification sent.

> "Your analyst isn't chasing vendors over email.  
> They're managing exceptions — which is the work that actually matters."

**Capabilities surfaced naturally:**
- Analyst task workspace
- Assessment questionnaire workflow (end-to-end)
- Automated scoring and issue creation
- Notification and escalation

---

### Act 5: The Board Report (Minutes 48–55)
*Emotional beat: Reactive mode → Strategic posture*

Close by pulling up the **executive dashboard** — portfolio risk heatmap, vendor risk trends over time, open issues by severity and owner. Frame it as what the CISO presents to the Board Risk Committee, not as a product feature.

> "The Board asked three questions on Friday afternoon.  
> This dashboard answers all three — in real time, not in a PowerPoint built over the weekend.  
> And next quarter, when they ask again, the answer will be current on the day they ask."

**Capabilities surfaced naturally:**
- Executive dashboard / portfolio heatmap
- Risk trend reporting
- Board-ready narrative framing

---

## Payoff Statement (Closing Line)

> "The breach happened. You can't control that.  
> What you can control is whether your organization spends the next three weeks in reactive chaos  
> or responds with a defensible, documented process in 72 hours.  
> That's the difference between a vendor management program and a vendor risk management program."

---

## Demo Gotchas / Prep Notes

- Make sure demo instance has a vendor with mixed assessment scores — one strong, one with open findings — so the contrast is visible
- The bulk reassessment campaign needs at least 3 vendors pre-configured to show the scalability point
- Avoid showing the vendor portal from the third-party side unless specifically asked — it adds time without advancing the story
- If asked about integration with external risk intelligence feeds (BitSight, SecurityScorecard): confirm this is supported via the TPRM integrations in Zurich, but don't demo it unless you've pre-configured it — the setup story is distracting mid-narrative

