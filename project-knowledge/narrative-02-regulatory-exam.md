# Demo Narrative 02: The Regulatory Exam
**Trigger:** Regulatory exam / audit finding  
**Primary Persona:** GRC Manager / Director  
**Supporting Personas:** CISO, IT Risk Analyst  
**Slot:** 45–60 min  

---

## The Setup (Before the Demo Starts)

The organization just received a Matter Requiring Attention (MRA) from their primary regulator — or in a non-financial services context, a significant finding from an external audit. The finding: control testing is inconsistent, evidence is incomplete, and the organization cannot demonstrate that its control framework maps to its regulatory obligations in a way the examiner can follow.

The examiner gave them 90 days to remediate. The GRC team is staring at a spreadsheet-based control inventory with 847 rows, six different testing templates across three business units, and no clear owner for 200+ controls.

**The question isn't whether they have controls. The question is whether they can prove it.**

---

## Why Each Persona Cares

| Persona | Their Fear | What They Need to See |
|---|---|---|
| GRC Manager | Owns the remediation response — their credibility is on the line | A defensible, auditor-ready control framework they can run, not just document |
| CISO | Regulatory relationship, potential fines, board exposure | Executive visibility into remediation progress, not status update meetings |
| IT Risk Analyst | Doing the actual control testing and evidence collection | Efficiency — stop duplicating effort across frameworks, stop chasing evidence manually |

---

## Story Arc — Platform Capabilities in Narrative Order

### Act 1: The Examiner's Question (Minutes 1–10)
*Emotional beat: Exposure → Structure*

Start not in the platform but with a question:

> "Your examiner asks: show me how your SOX controls map to your ISO 27001 framework.  
> How long does that take you to answer today?"

Let the audience answer — or sit in the uncomfortable silence. Then open the **Policy and Compliance workspace** and show the regulatory content library. Pull up a regulation (e.g., NIST CSF or a banking regulation) and show how controls are already mapped to it — not by the customer, but pre-built in the platform.

> "This isn't something your team built. This is what you start with.  
> The question becomes: what do you add to it, not how do you build it from scratch."

**Capabilities surfaced naturally:**
- Regulatory content library (UCF / pre-built frameworks)
- Control-to-regulation mapping
- Policy and Compliance workspace

**Transition line:** *"The framework is there. But an examiner doesn't want to see a mapping document. They want to see evidence that controls actually operate."*

---

### Act 2: Can You Prove It? (Minutes 10–25)
*Emotional beat: Documentation gap → Continuous assurance*

This is the heart of the story. Navigate to a control record and show the full evidence chain: the control statement, the testing procedure, the last test result, the evidence attachments, the tester, the date, the sign-off.

Then contrast it with the reality most prospects are living:

> "Right now, your team is pulling evidence from ServiceNow, from Jira, from SharePoint,  
> from emails. By the time it reaches the examiner, it's already stale.  
> Here, the evidence is collected where the work happens — automatically."

Show **automated evidence collection** — a control linked to a configuration test or a change record, with evidence pulled directly from the system of record without anyone manually exporting it.

Then show what happens when a control fails — automatic issue creation, owner notification, remediation task, evidence of remediation. The audit trail writes itself.

**Capabilities surfaced naturally:**
- Control record with evidence chain
- Automated evidence collection
- Continuous controls monitoring
- Issue creation and remediation workflow
- Audit trail / timestamps

**Transition line:** *"Now the GRC Manager can show the examiner a live control environment, not a point-in-time snapshot. But the examiner also asked about consistency across business units."*

---

### Act 3: Consistency Across the Enterprise (Minutes 25–38)
*Emotional beat: Fragmentation → Single source of truth*

Show the **compliance posture dashboard** filtered by business unit, then by regulation, then by control family. Make the point visually — one view across the entire enterprise, not six spreadsheets reconciled manually.

> "When your examiner asks 'how does your Chicago office manage this control differently  
> from your London office?' — you don't schedule a meeting. You filter a view."

Then demonstrate **scoping** — showing how the same control framework can be applied to different entity types (business units, applications, legal entities) with different testing frequencies and ownership, all managed centrally.

**Capabilities surfaced naturally:**
- Compliance posture dashboard
- Multi-entity scoping
- Cross-framework control mapping
- Reporting by BU / regulation / control family

**Transition line:** *"The CISO wants to know: when the examiner comes back in 90 days, how do we show progress?"*

---

### Act 4: The Remediation Story (Minutes 38–50)
*Emotional beat: Reactive response → Managed remediation*

Pull up the **remediation tracking view** — all open findings from the exam, each with an owner, a due date, a status, and linked evidence of remediation. Show how this is generated directly from the exam findings, not manually entered into a separate tracker.

Walk through one finding end-to-end: the original examiner finding, the remediation plan created in the platform, the tasks assigned, the evidence collected upon completion, and the final sign-off that closes the loop.

> "When the examiner comes back in 90 days, you don't send them a PowerPoint deck.  
> You give them read-only access to this view. Every finding. Every remediation.  
> Every piece of evidence. Timestamped. Owned. Closed."

**Capabilities surfaced naturally:**
- Remediation tracking and workflow
- Exam/audit finding management
- Evidence of remediation
- Examiner-ready reporting

---

### Act 5: Next Time (Minutes 50–58)
*Emotional beat: Crisis response → Continuous compliance*

Close by reframing the story from reactive to proactive. Show the **continuous monitoring dashboard** — controls tested on a rolling basis, issues surfaced before the examiner arrives, compliance posture visible in real time.

> "This exam was painful because your compliance program runs in cycles.  
> You test before the exam. You remediate after.  
> The goal of this platform is to make compliance continuous —  
> so the examiner walks in and you've been ready for 11 months."

---

## Payoff Statement

> "The MRA isn't the problem. The MRA is the symptom.  
> The problem is a compliance program that only runs when someone external forces it to.  
> This platform doesn't just help you respond to the examiner.  
> It means the next examiner finds nothing to write up."

---

## Demo Gotchas / Prep Notes

- Pre-load at least one control with a failed test result and a completed remediation so you can show the full closed-loop story
- The regulatory content library demo is most powerful when you pick a regulation the prospect has actually mentioned — ask during discovery which frameworks they're subject to and load that one
- Avoid the temptation to show too much of the policy authoring workflow mid-narrative — it's a rabbit hole that kills momentum; save it for follow-up if asked
- If the audience is heavily audit-focused: swap Act 4 to lead with Audit Management integration — showing how exam findings flow directly into the audit workpaper without re-entry

