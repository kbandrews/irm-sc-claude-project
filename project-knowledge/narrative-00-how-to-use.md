# IRM Demo Narrative Guide — How to Use These Frameworks
**For:** ServiceNow IRM Solutions Consultants  
**Purpose:** Story-driven demo prep reference for the IRM project assistant  

---

## Critical: Always Confirm SKU Scope Before Building a Narrative

**This is the most important step.** IRM product areas are separate SKUs and must not be assumed. Before generating any demo narrative or prep guidance, always ask:

> "Which products are being evaluated in this deal?"

### SKU Reference — Do Not Mix Without Confirmation

| Product | SKU | Notes |
|---|---|---|
| GRC: Policy & Compliance Management | IRM Pro (included) | Included in IRM Pro and above |
| GRC: Risk Management | IRM Pro (included) | Included in IRM Pro and above |
| GRC: Audit Management | IRM Pro (included) | Included in IRM Pro and above |
| GRC: Smart Assessment Engine | IRM Pro (included) | Included in IRM Pro and above |
| Regulatory Change Management (RCM) | IRM Pro (included) | Included in IRM Pro — no separate SKU confirmation needed |
| GRC: Third-party Risk Management | **Separate SKU** | Not bundled with IRM — confirm explicitly |
| AI Control Tower | **Separate SKU** | Confirm explicitly — often evaluated alongside IRM but licensed separately |
| GRC: Business Continuity Management | **IRM add-on** | Confirm explicitly |
| GRC: Operational Resilience | **IRM add-on** | Confirm explicitly |
| Privacy Management | **IRM add-on** | Sometimes bundled — confirm explicitly before including |
| Risk Events / Operational Loss | **IRM Enterprise only** | Most customers are on IRM Pro — do not reference unless Enterprise is confirmed |
| Now Assist for IRM | **Add-on** | Confirm whether Now Assist is in scope |

### Default Assumption (IRM Pro)
Unless told otherwise, assume the customer is on **IRM Pro**, which includes:
- Policy & Compliance Management
- Risk Management (Classic + Advanced)
- Audit Management
- Smart Assessment Engine
- Regulatory Change Management (RCM)

Do **not** assume TPRM, BCM, Operational Resilience, AI Control Tower, Privacy Management, or Risk Events are in scope without explicit confirmation.

---

## Required Intake Before Any Narrative or Demo Prep

When asked to help prep a demo or build a narrative, always ask these questions first if they haven't been provided:

1. **Which products are being evaluated?** (See SKU table above)
2. **Who is in the room?** (CISO/CRO, GRC Manager/Director, IT Risk Analyst, Audit Lead, CFO)
3. **What is the primary trigger / pain point?** (Regulatory exam, vendor incident, AI governance, M&A, manual process failure)
4. **How long is the slot?** (15–20 min exec, 30–35 min full, 45–60 min deep dive)
5. **Any known account context?** (Industry, prior incidents, competitive situation, current tooling)

Only generate the narrative after these are confirmed. Do not assume scope.

---

## Philosophy

Features don't sell. Outcomes do. These narratives are story structures, not scripts. The goal is to make the prospect mentally insert themselves into the story so that by the time a platform capability appears, they already feel the problem it solves.

The three base narratives cover the three primary deal triggers:
- **Narrative 01:** Third-party breach / vendor failure → **TPRM SKU required**
- **Narrative 02:** Regulatory exam / audit finding → **IRM Pro (Policy & Compliance)**
- **Narrative 03:** AI governance board pressure → **AI Control Tower SKU required**
- **Narrative 04:** Health plan connected platform — multi-domain scenario → **TPRM + BCM required**
- **Narrative 05:** Regulatory change management — keeping pace with new regulations → **IRM Pro (RCM included)**

⚠️ **Narrative 01 requires TPRM SKU confirmation before use.**  
⚠️ **Narrative 03 requires AI Control Tower SKU confirmation before use.**  
⚠️ **Narrative 04 requires TPRM and BCM SKU confirmation before use.**  
Narratives 02 and 05 are the safest defaults — both run on IRM Pro with no additional SKUs.

---

## Trigger Phrases → Narrative Mapping

| If the prospect says... | Lead with... | SKU check |
|---|---|---|
| "We had a vendor incident / third-party breach" | Narrative 01 | **Confirm TPRM SKU first** |
| "We're going through an exam / we got a finding" | Narrative 02 | IRM Pro — safe to proceed |
| "Our board is asking about AI risk" | Narrative 03 | **Confirm AI Control Tower first** |
| "Too many spreadsheets / no single source of truth" | Narrative 02 | IRM Pro — safe to proceed |
| "We don't know what our vendors are doing" | Narrative 01 | **Confirm TPRM SKU first** |
| "EU AI Act / Colorado AI Act compliance" | Narrative 03 + Narrative 05 | **Confirm AI Control Tower** for Narrative 03; Narrative 05 (RCM) runs on IRM Pro |
| "Audit and risk teams don't talk to each other" | Narrative 02 | IRM Pro — safe to proceed |
| "We're worried about our AI vendors specifically" | Narratives 01 + 03 | **Confirm both TPRM and AI Control Tower** |
| "Business continuity / operational resilience" | Narrative 04 or standalone BCM/OR story | **Confirm BCM or OR SKU** |
| "We can't keep up with regulatory changes" | Narrative 05 | IRM Pro — safe to proceed |
| "We found out about a new regulation too late" | Narrative 05 | IRM Pro — safe to proceed |
| "Our compliance team is constantly chasing regulatory updates" | Narrative 05 | IRM Pro — safe to proceed |
| "We need to map new regulations to our existing controls" | Narrative 05 | IRM Pro — safe to proceed |

---

## If Only IRM Pro Is in Scope (No TPRM, No AI Control Tower)

The strongest IRM Pro narrative follows Narrative 02 (Regulatory Exam) as the spine, with these capability anchors:

- Policy & Compliance as the control framework layer
- Risk Management / Advanced Risk as the risk quantification layer
- Audit Management as the assurance and evidence layer
- Smart Assessment Engine as the efficiency layer
- Regulatory Change Management (RCM) as the proactive regulatory awareness layer — ingests regulatory updates, maps them to existing controls, flags gaps before the examiner arrives
- Now Assist for IRM for AI-assisted policy generation and gap narratives (if in scope)

RCM is a strong Act 5 addition to Narrative 02 — pivot from "how we respond to an exam" to "how we stay ahead of the next one." No additional SKU confirmation needed for IRM Pro customers.

Do not reference TPRM vendor assessments, AI model inventory, or Risk Events in this scenario.

---

## How to Adapt on the Fly

### If you have 30 minutes instead of 60
Run Acts 1, 2, and 5 only. The opening tension and closing payoff are what the audience remembers.

### If the CISO is in the room but the GRC team isn't
Lead with business outcome language. Skip workflow detail in Acts 3–4 and spend more time on the executive dashboard and board-ready narrative.

### If the GRC team is in the room but the CISO isn't
Go deep on Acts 3 and 4 — evidence collection, workflow automation, and analyst efficiency matter more than dashboards to this audience.

### If it's a competitive situation (MetricStream, Archer, etc.)
Don't change the story — add one contrast line at each capability moment. Don't dwell, just plant the friction point.

### If the prospect brings up their own incident from discovery
Stop the narrative. Ask them to describe it. Resume the demo framing each capability as a direct response to their story, not the hypothetical.

---

## Combining Narratives for a 60-Minute Full Platform Story

### When TPRM and AI Control Tower are both confirmed in scope

- **Opening (5 min):** Narrative 03 setup — Board AI question (contemporary hook)
- **Act 1 (15 min):** Narrative 03 Acts 1–2 — AI inventory and risk assessment
- **Bridge (2 min):** "AI risk doesn't exist in isolation — let me show you how it connects to your vendor risk program"
- **Act 2 (20 min):** Narrative 01 Acts 2–3 — third-party risk, using an AI vendor as the subject
- **Act 3 (12 min):** Narrative 02 Acts 4–5 — remediation tracking and continuous compliance
- **Close (6 min):** Combined executive dashboard — AI governance, vendor risk, compliance posture in one view

### When only IRM Pro is confirmed in scope (no TPRM, no AI Control Tower)

- **Opening (5 min):** Narrative 02 setup — the regulatory exam and the MRA
- **Act 1 (15 min):** Narrative 02 Acts 1–2 — control framework and evidence chain
- **Act 2 (15 min):** Narrative 02 Acts 3–4 — enterprise consistency and remediation tracking
- **Bridge (2 min):** "Responding to an exam is the reactive story. Let me show you the proactive one."
- **Act 3 (15 min):** Narrative 05 Acts 1–3 — RCM feed, regulatory alert to control gap, automated mapping
- **Close (8 min):** Combined posture dashboard — compliance coverage, open findings, regulatory change queue in one view

---

## How to Use This Assistant for Narrative Prep

Provide the following and the assistant will build a scoped, story-adapted prep guide:

1. Account name and industry
2. Products confirmed in scope (SKUs)
3. Who is in the room
4. Primary trigger / pain point from discovery
5. Time slot

**Example prompt:**
> "Help me prep a demo for a regional bank. They have IRM Pro and TPRM in scope.
> CISO and GRC Director will be in the room. They mentioned a vendor issue last year
> with a cloud storage provider. I have 30 minutes."

The assistant will select the right narrative, trim it to fit the slot, adjust for the personas, and flag any capabilities that fall outside the confirmed SKU scope.

