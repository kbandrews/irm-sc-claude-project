# Demo Narrative 04: Health Plan — Connected Platform Story
**Account profile:** Regional health plan (adapt name, regulators and vendors to the deal)  
**Trigger:** Multi-domain platform evaluation — vendor risk cascading across compliance, enterprise risk, IT, and BCM  
**Primary Persona:** CISO / Chief Risk Officer  
**Supporting Personas:** GRC Manager, IT Risk Lead, Business Continuity Manager  
**Slot:** 35 minutes  
**Competitive context:** Anti-MetricStream — "one platform, one data model, no integration tax"

---

## ⚠️ SKU Requirements

**This narrative requires TPRM and BCM — both separate SKUs from IRM Pro.**  
Confirm both are in scope before using this narrative. If only IRM Pro is confirmed, use Narrative 02 instead and drop Sections 5–6.

---

## The Setup (Before the Demo Starts)

One of the health plan's critical claims processing vendors is up for their annual reassessment. During that reassessment, the team identifies significant control gaps around how this vendor handles protected health information (PHI) — encryption at rest, access controls, breach notification SLAs.

What follows is not a finding that gets emailed around, entered into a spreadsheet, and manually tracked across five systems. It's a thread that runs through every layer of the risk program — third-party risk, policy and compliance, enterprise risk, IT controls, and business continuity — without leaving the platform.

**The core message:** One platform, one data model, no integration tax.

---

## Why Each Persona Cares

| Persona | Their Fear | What They Need to See |
|---|---|---|
| CISO / CRO | A vendor PHI gap that becomes a regulatory breach, board exposure, personal accountability | Real-time risk visibility, platform connectivity, defensible process |
| GRC Manager | Managing five separate tools to track one finding across compliance, risk, and audit | Evidence reuse, cross-framework traceability, single source of truth |
| IT Risk Lead | IT asset context living in a separate system from GRC — no shared data model | CMDB-native risk context, GRC indicators, no integration project required |
| BCM Manager | Service disruption blindsides them because vendor risk didn't connect to continuity planning | Live service dependency mapping, BIA linked to live vendor and IT data |

---

## Demo Timing Overview

| Time | Section | Duration | Cumulative |
|---|---|---|---|
| 0:00 | Opening — Platform Context & Scenario Setup | 3 min | 3 min |
| 0:03 | Third-Party Risk Management | 6 min | 9 min |
| 0:09 | Policy & Compliance Management | 6 min | 15 min |
| 0:15 | Enterprise Risk Management | 6 min | 21 min |
| 0:21 | IT Governance & Risk Management | 5 min | 26 min |
| 0:26 | Business Continuity & Disaster Recovery | 5 min | 31 min |
| 0:31 | Closing — Platform Differentiators & Recap | 4 min | 35 min |

---

## Pre-Demo Checklist

Verify the following in your instance before the call.

- **Vendor profile:** A claims processing vendor with PHI handling (e.g., "Meridian Claims Processing")
- **Vendor assessment:** A completed or in-progress reassessment with findings flagging PHI control gaps
- **Issue record:** At least one issue generated from the vendor assessment findings
- **Policy record:** A data privacy / PHI handling policy with a lifecycle state you can walk through
- **Related controls:** 2–3 controls tied to PHI data handling, mapped to the policy
- **Enterprise risk:** A third-party concentration risk or data privacy risk on the register with scoring
- **Risk heatmap:** Populated with enough risks to show meaningful visualization
- **IT controls:** GRC indicators tied to CMDB assets connected to the vendor integration
- **BCM service:** A business service (claims processing) with dependency mapping and a continuity plan
- **IRM Workspace:** Configured and clean as your landing page

---

## Story Arc

### Section 1: Opening — Platform Context (Minutes 0:00–0:03)
*Emotional beat: Feature overload anxiety → One coherent story*

> **🗣 SAY:** *Thank you for having us today. Rather than showing you five separate products, I want to walk you through how your risk and compliance teams would actually work day-to-day on the ServiceNow platform. Everything I show you today lives on a single platform with a single data model — and I think that distinction will become very clear as we move through the scenario.*

Set the scenario:

> **🗣 SAY:** *Here is our scenario: One of your critical claims processing vendors is up for their annual reassessment. During that reassessment, your team identifies significant control gaps around how this vendor handles protected health information. What we're going to follow is how that finding flows naturally — from third-party risk, into your policy and compliance program, up to your enterprise risk register, across your IT controls, and into your business continuity planning. No swivel-chairing between systems. No CSV exports. One platform.*

> **💻 SHOW:** IRM Workspace — unified landing page with task inbox, risk posture summary, and role-based navigation. Let it breathe for a moment.

> ⚡ **LANDMINE:** *Everything you see here is out-of-the-box configuration. No custom coding, no professional services required to stand this up. Your team can configure these workspaces to match their roles.*

---

### Section 2: Third-Party Risk Management (Minutes 0:03–0:09)
*Emotional beat: Unknown vendor exposure → Structured, defensible vendor program*

**Vendor Profile & Tiering**

> **💻 SHOW:** Navigate to the vendor profile. Show the entity overview, vendor tier, inherent risk classification, and relationship to downstream entities (business services, applications).

> **🗣 SAY:** *This is our claims processing vendor. As a Tier 1 vendor handling PHI for your members, they're on a regular reassessment cycle. You can see their tier, their inherent risk classification, and critically — you can see what business services and applications depend on this vendor. That context is live from the platform, not maintained in a separate spreadsheet.*

> ⚡ **LANDMINE:** *This entity relationship view is native to the platform. You're not maintaining a separate vendor inventory — the relationships between vendors, services, and your IT environment are all connected through a common data model.*

**Assessment & Findings**

> **💻 SHOW:** Open the vendor reassessment. Walk through questionnaire responses, highlighting 2–3 findings related to PHI handling gaps (encryption at rest, access controls, breach notification timelines).

> **🗣 SAY:** *During the reassessment, your team identified three areas of concern: the vendor lacks encryption at rest for PHI data stores, their access control reviews aren't performed quarterly as required, and their breach notification SLA doesn't meet your 72-hour requirement. Each of these findings generates an issue directly from the assessment — no rekeying, no copy-paste into another system.*

**Issue Creation & Remediation**

> **💻 SHOW:** Show the issue created from the assessment finding — assignment, remediation plan, target date, and the link back to the vendor and specific assessment finding.

> **🗣 SAY:** *Here is the issue that was generated. Notice it's already linked to the vendor, the specific assessment question, and the finding. Your team assigns a remediation owner, sets a target date, and tracks progress — all within the same system. This issue is going to be our thread as we move through the rest of the demo, because it doesn't live in isolation. It connects to your policies, your risk register, and your continuity planning.*

> ⚡ **LANDMINE:** *This is all happening in one system. No need to export findings to a spreadsheet, email them to the compliance team, and then manually enter them into a separate risk tool. That integration tax adds weeks to your remediation cycle and introduces data quality issues.*

**Capabilities surfaced naturally:** Vendor profile / entity record, inherent risk tier and scoring history, assessment questionnaire workflow, automated issue creation from findings, remediation tracking.

---

### Section 3: Policy & Compliance Management (Minutes 0:09–0:15)
*Emotional beat: "Do our own policies cover what we're requiring of vendors?" → Traceability*

**Policy Lifecycle**

> **💻 SHOW:** Navigate to a PHI data handling or third-party data protection policy. Show the policy record with lifecycle state, version history, and O365 integration.

> **🗣 SAY:** *The vendor finding raises an immediate question: does our own data handling policy adequately address the controls we're expecting of our vendors? Here is your PHI data handling policy — its lifecycle state, when it was last reviewed, version history. For organizations like yours where multiple stakeholders collaborate on policy language, we integrate directly with Microsoft 365. Your policy team authors and redlines in Word, with version tracking flowing back into ServiceNow automatically.*

> ⚡ **LANDMINE:** *The O365 integration is native and out-of-the-box. Your policy team works in the tools they already know — Word and Outlook — while ServiceNow manages the lifecycle, approvals, and attestation. There's no separate document management system to maintain.*

**Control Mapping & Testing**

> **💻 SHOW:** Show controls mapped to the policy. Open one control — show the test procedure, evidence collection, and test results.

> **🗣 SAY:** *This policy maps to a set of controls your team tests on a regular cycle. Here is the control for PHI encryption at rest — the same control the vendor assessment just flagged. You can see the test procedure, the evidence collected, and the test result. If evidence was already collected for another control or during an audit engagement, it can be reused here — your team isn't duplicating effort.*

> ⚡ **LANDMINE:** *Evidence reuse is a significant efficiency gain. When your team collects evidence for SOX or internal audit, that same evidence can satisfy multiple control tests across policies and frameworks. Other platforms require you to upload the same document multiple times into separate modules.*

**Authority Documents & Frameworks**

> **💻 SHOW:** Briefly show how the policy and controls map to an authority document (HIPAA, NIST, state regulations). Show the traceability — don't deep dive.

> **🗣 SAY:** *For traceability, every control maps back to your authority documents — whether that's HIPAA, NIST, state privacy regulations, or your own internal standards. When a regulation changes, you can trace the impact across policies, controls, and the entities they apply to.*

**Capabilities surfaced naturally:** Policy lifecycle management, O365 authoring integration, control-to-policy mapping, control testing and evidence collection, evidence reuse, authority document traceability.

---

### Section 4: Enterprise Risk Management (Minutes 0:15–0:21)
*Emotional beat: Isolated finding → Enterprise risk picture*

**Risk Register & Scoring**

> **💻 SHOW:** Navigate to the enterprise risk register. Show a third-party concentration risk or data privacy risk. Demonstrate inherent vs. residual risk scoring and how the TPRM issue informs the risk record.

> **🗣 SAY:** *Now let's zoom out to the enterprise view. Your CISO and CRO need visibility into how individual findings roll up to enterprise-level risk. Here is your third-party data privacy risk on the register. The issue we created from the vendor assessment is linked here — it directly informs the risk scoring. This is not a manual update. When issues are created, resolved, or escalated, the risk picture updates in real time.*

**Risk Heatmap & Visualization**

> **💻 SHOW:** Show the risk heatmap. Point out where third-party risk sits relative to appetite. Drill into a risk to show linked issues, controls, and entities.

> **🗣 SAY:** *Your risk heatmap gives leadership an immediate visual of where you stand relative to your risk appetite. You can see our third-party risk trending toward the upper boundary. Clicking into it takes you directly to the related issues, controls, and vendor entities — no separate report to pull, no pivot table to build. This is live.*

> ⚡ **LANDMINE:** *These dashboards and heatmaps are all out-of-the-box. You're not writing custom queries or integrating a third-party BI tool to get executive-level risk visualization. Your team configures the scoring methodology, and the platform handles the rollup.*

**KRIs and Monitoring**

> **💻 SHOW:** Show 1–2 KRIs or KPIs. Demonstrate trending and how threshold breaches trigger automated workflows.

> **🗣 SAY:** *You can also define Key Risk Indicators that provide ongoing monitoring — for example, a KRI tracking the percentage of Tier 1 vendors with overdue assessments. When this crosses your defined threshold, the platform can automatically notify risk owners, create tasks, or escalate — without someone manually checking a spreadsheet every month.*

**Capabilities surfaced naturally:** Enterprise risk register, inherent/residual risk scoring, TPRM-to-risk linkage, risk heatmap, KRIs and automated threshold workflows.

---

### Section 5: IT Governance & Risk Management (Minutes 0:21–0:26)
*Emotional beat: IT and risk operating in silos → CMDB as the shared foundation*

> ⏱ **If running long, compress to 3 minutes — focus on CMDB connectivity and GRC indicators only.**

**CMDB Connectivity**

> **💻 SHOW:** Show IT assets and applications in the CMDB connected to the vendor. Demonstrate that the same CMDB IT uses for ITSM and ITOM is the source of truth for risk context.

> **🗣 SAY:** *Now here is where the platform story becomes especially powerful. The vendor we've been discussing integrates with your claims processing application, which runs on specific infrastructure in your environment. That infrastructure is already mapped in your CMDB — the same CMDB your IT operations team uses for incident management, change management, and asset management. We're not asking your team to build a separate IT asset inventory for risk. It already exists.*

> ⚡ **LANDMINE:** *This is a fundamental architectural difference. Our CMDB is shared across IT operations, security, and risk. When your IT team updates an asset, your risk team sees it immediately. When a vulnerability is discovered on a server, the risk context — which vendor depends on it, which business service it supports, which policies govern it — is already there. No integration project required.*

**GRC Indicators & Continuous Monitoring**

> **💻 SHOW:** Show a GRC indicator tied to a CMDB asset. Demonstrate how threshold breaches (e.g., vulnerability SLA breach, incident count) automatically elevate risk or trigger compliance workflows.

> **🗣 SAY:** *GRC indicators let you set thresholds on your IT environment that automatically inform your risk posture. If the number of open critical vulnerabilities on infrastructure supporting your claims processing vendor exceeds your threshold, the platform can automatically elevate the associated risk, create an issue, or notify the control owner. Continuous monitoring — not quarterly check-the-box.*

**Capabilities surfaced naturally:** CMDB-native risk context, IT asset-to-vendor linkage, GRC indicators, automated risk elevation on threshold breach.

---

### Section 6: Business Continuity & Disaster Recovery (Minutes 0:26–0:31)
*Emotional beat: Vendor risk and operational resilience as separate programs → Single connected picture*

> ⏱ **If running long, compress to 3 minutes — focus on service mapping and BIA, skip scenario analysis.**

**Service Dependency Mapping**

> **💻 SHOW:** Show the claims processing business service with its dependency map — applications, infrastructure, third parties, people, and facilities.

> **🗣 SAY:** *Now let's bring this back to resilience. Your claims processing service is critical to your members and your business. Here is the service dependency map showing every component that supports it — applications, infrastructure, the third-party vendor we've been discussing, the people who manage it, and the facilities where it operates. When any of these components are impacted, you need to know the blast radius immediately.*

> ⚡ **LANDMINE:** *This service dependency map is not a Visio diagram someone built six months ago and forgot about. It's live from the platform, drawing from the same CMDB and entity relationships we've been using throughout this demo. When something changes — a new vendor, a server migration, a staffing change — the dependency map reflects it automatically.*

**Business Impact Analysis**

> **💻 SHOW:** Show the BIA for the claims processing service. Highlight RTO, RPO, and criticality assessment.

> **🗣 SAY:** *Your BIA defines the recovery objectives for this service — your Recovery Time Objective, your Recovery Point Objective, and the criticality to your business. For a claims processing service at a health plan, downtime directly impacts member care and regulatory compliance. These parameters drive your continuity planning.*

**Continuity Plans & Scenario Analysis**

> **💻 SHOW:** Open the continuity plan for the service. If time permits, briefly show a scenario (critical vendor disruption) and how the plan is activated.

> **🗣 SAY:** *And here is the continuity plan. In our scenario, if this vendor were to experience a significant disruption — not just a control gap, but an actual service outage — your team has a documented plan for how to maintain claims processing. Scenario analysis lets you model different disruption types and validate that your plans are adequate before an incident occurs.*

**Capabilities surfaced naturally:** Business service dependency mapping, live CMDB-driven BIA, continuity plan management, scenario analysis and plan activation.

---

### Section 7: Closing (Minutes 0:31–0:35)
*Emotional beat: Five modules → One connected platform*

> **🗣 SAY:** *Let me bring it all together. In the last 30 minutes, we followed a single scenario from a vendor reassessment finding all the way through your compliance program, your enterprise risk register, your IT controls, and your business continuity planning. Every screen I showed you lives on one platform with one data model. There was no integration middleware, no CSV exports, no swivel-chairing between systems. That is not a vision statement — that is what you just saw.*

> **💻 SHOW:** Return to the IRM Workspace landing page while delivering the closing.

**Key differentiators to reinforce:**
- **Single platform, single data model:** Risk, compliance, IT, and business continuity share the same foundation. No integration tax.
- **OOTB configuration:** Everything you saw today is configurable by your team without custom code or professional services engagements.
- **CMDB as shared source of truth:** IT operations and risk teams work from the same asset inventory. Context is native, not bolted on.
- **Evidence reuse:** Collect once, satisfy many. Reduces audit fatigue and accelerates compliance cycles.
- **Two major releases per year:** Your platform evolves continuously with seamless upgrades. You are never stuck on a stale version.
- **Consumerized experience:** Role-based workspaces, mobile, virtual agent. Risk and compliance become part of daily work, not a separate burden.

> **🗣 SAY:** *I wanted to make the most of our 35 minutes by showing you the connected experience rather than a deep dive on any one module. We can absolutely go deeper on any of these areas in a follow-up session. For now — what questions do you have, and which areas are most important to your team?*

---

## Payoff Statement

> "Every risk and compliance tool your organization buys promises integration.  
> Most deliver a connector with a quarterly sync and a professional services bill.  
> What you just saw isn't integration — it's a shared data model.  
> One vendor finding. Five risk domains. One platform.  
> That's not a feature. That's an architecture."

---

## Contingency Notes

**If you're running long:** If you hit 0:21 without starting IT GRC, combine Sections 5 and 6 into a single 7-minute block. Show CMDB connectivity to the vendor entity (IT GRC) and the service dependency map with BIA (BC/DR). Skip GRC indicators and scenario analysis. Preserves the connectivity story while buying back 3 minutes.

**If the audience latches onto one domain:** Let them. Engagement trumps coverage. Acknowledge the remaining domains verbally and offer a follow-up session. Better to win the room on one area than to rush through five and leave no impression.

**If they ask about Now Assist / AI:** Briefly mention Now Assist capabilities within IRM — AI-generated risk summaries, intelligent issue triage and owner recommendations, policy drafting assistance. Position it as the next layer of value on top of the platform foundation they just saw. Do not over-rotate on AI unless they specifically ask — the platform connectivity story is your primary message today.

**If they ask about pricing or licensing:** Redirect to the AE. Say: *"Great question — [AE name] can walk you through the licensing structure in detail. What I can tell you is that everything you saw today is available with the IRM Professional, TPRM, and BCM licenses we're proposing."*
