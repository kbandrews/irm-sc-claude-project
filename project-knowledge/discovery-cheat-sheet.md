# IRM Discovery Question Cheat Sheet
**For:** ServiceNow IRM Solutions Consultants  
**Use:** Pre-call research AND live discovery — questions are marked accordingly  
**Goal:** Surface the right narrative trigger and confirm SKU scope before building any demo

> 📋 **How to use this:** Work through Universal Questions first — they tell you which narrative to lead with and which SKUs to confirm. Then layer in Vertical-Specific Questions to sharpen the story and make the prospect feel like you know their world.

---

## Part 1: Universal Questions

These apply to any account, any vertical. Use them to route to the right narrative and confirm scope.

**Legend:**  
🔍 = Pre-call research (answer before the call if possible)  
🗣 = Ask live on the call  
→ = What you're listening for

---

### Program Maturity

| | Question | Listen For → Narrative |
|---|---|---|
| 🔍 | What GRC tooling do they currently use? (check LinkedIn, press releases, RFP history) | Spreadsheets / manual → Narrative 02 is your hook. MetricStream / Archer → competitive situation, use platform connectivity story |
| 🔍 | Have they had any public regulatory actions, consent orders, or enforcement activity in the last 24 months? | Any public finding → strong opening for Narrative 02 |
| 🗣 | How does your team currently track the status of your control environment — is there a single source of truth, or is it spread across systems? | "Spread across" / "multiple tools" / "spreadsheets" → Narrative 02 spine |
| 🗣 | When your examiner or auditor asks for evidence of a control test, how long does it take your team to pull that together? | "Days" or "weeks" → evidence collection pain, Act 2 of Narrative 02 |
| 🗣 | If I asked you right now which of your controls are failing, how quickly could you answer that? | Hesitation or "we'd have to run a report" → compliance posture dashboard moment |

---

### Regulatory Pressure

| | Question | Listen For → Narrative |
|---|---|---|
| 🔍 | What regulatory bodies examine this organization? (OCC, Fed, NAIC, CMS, OIG, SEC, state regulators) | Heavily examined → Narrative 02 resonates strongly |
| 🔍 | Any recent exam cycles, MRAs, or audit findings in public filings or news? | Recent MRA / finding → direct Narrative 02 trigger |
| 🗣 | When did you last have a regulatory exam, and how did it go? | "We had a finding" / "we're remediating right now" → Narrative 02, start here |
| 🗣 | How do you currently stay current on regulatory changes that affect your compliance program? | "We subscribe to a newsletter" / "legal tells us" / "we find out late" → Narrative 05 / RCM trigger |
| 🗣 | Has your organization been affected by any new AI-specific regulations — Colorado AI Act, EU AI Act, state privacy laws with AI provisions? | Any "yes" or "we're worried about this" → Narratives 03 + 05 |

---

### Vendor / Third-Party Risk

| | Question | Listen For → Narrative |
|---|---|---|
| 🔍 | Does the organization rely heavily on third-party vendors for core operations — SaaS platforms, data processors, outsourced services? | Yes → TPRM angle, Narrative 01 potential |
| 🗣 | How many vendors are in your current third-party risk program, and how do you manage assessments today? | "Spreadsheet" / "email" / "we're behind on assessments" → Narrative 01 |
| 🗣 | Have you had a vendor incident or third-party breach in the last two years — even a near miss? | Any "yes" → Narrative 01, use their story not the hypothetical |
| 🗣 | If one of your critical vendors disclosed a breach today, how long would it take you to know what data they had access to and what controls they were supposed to have in place? | "Hours" = good; "days" or "we'd have to dig" → Narrative 01 Act 1 hook |
| 🗣 | **Confirm SKU:** Is third-party risk management currently in scope for this evaluation, or is it on the roadmap? | Confirms whether to run Narrative 01 or hold TPRM for a follow-up |

---

### AI Governance

| | Question | Listen For → Narrative |
|---|---|---|
| 🔍 | Has the company disclosed AI use in annual reports, investor calls, or press releases? How many AI systems are mentioned? | Any disclosed AI use → AI governance is relevant |
| 🔍 | Is the company subject to the Colorado AI Act, EU AI Act, or sector-specific AI regulation (e.g., CMS AI guidance, NAIC Model Bulletin)? | Yes → Narrative 03 + Narrative 05 |
| 🗣 | Has your board or risk committee asked specifically about AI risk in the last 12 months? | "Yes" or "it's coming" → Narrative 03 opening hook |
| 🗣 | Do you have an inventory of the AI systems your organization uses — both internally built and vendor-provided? | "No" / "partial" / "we think we do" → AI Control Tower Act 1 moment |
| 🗣 | Who currently owns AI governance in your organization — is it a risk function, IT, legal, or is it still being figured out? | "Still being figured out" → strong Narrative 03 opening |
| 🗣 | **Confirm SKU:** Is AI governance / AI Control Tower part of this evaluation? | Hard confirm before building any AI governance narrative |

---

### Business Continuity

| | Question | Listen For → Narrative |
|---|---|---|
| 🔍 | Is the organization subject to business continuity or operational resilience requirements from regulators? (DORA, OCC, Fed, state insurance BCM rules) | Yes → BCM angle worth exploring |
| 🗣 | How does your BCM program connect to your vendor risk program today — if a critical vendor went down, how quickly would your BC team know the blast radius? | "They don't really connect" → Narrative 04 CMDB/dependency mapping moment |
| 🗣 | **Confirm SKU:** Is BCM / operational resilience in scope for this evaluation? | Hard confirm before including BCM in any narrative |

---

### Narrative Selector — What You Heard → What to Show

| If you heard... | Lead with... | Confirm before proceeding |
|---|---|---|
| Regulatory exam / MRA / audit finding | Narrative 02 | IRM Pro — safe to proceed |
| "We can't keep up with regulatory changes" | Narrative 05 → bridge to 02 | IRM Pro — safe to proceed |
| Vendor incident / third-party breach | Narrative 01 | **TPRM SKU** |
| Board AI question / AI regulation pressure | Narrative 03 | **AI Control Tower SKU** |
| AI regulation + regulatory change together | Narratives 05 + 03 | **AI Control Tower** for 03; RCM is IRM Pro |
| Multi-domain / "we need the whole platform" | Narrative 04 | **TPRM + BCM** |
| "We have ServiceNow already" | Lead with: "the platform you already own" | Confirm which IRM modules are already licensed |
| MetricStream / Archer is incumbent | Any narrative + competitive landmines | Don't change the story — add contrast lines at each capability moment |

---

## Part 2: Vertical-Specific Questions

---

### Insurance / Health Plan

**Regulatory context:** State insurance department exams, NAIC model laws, CMS (for Medicare/Medicaid plans), HHS/OCR (HIPAA), Colorado AI Act (high-risk AI in consequential insurance decisions), NAIC Model Bulletin on AI use.

**Pre-call research:**
- 🔍 Check NAIC iSite+ or state insurance department websites for recent market conduct exams or financial exams
- 🔍 Look for any public enforcement actions related to algorithmic pricing, claims denials, or prior authorization AI
- 🔍 Identify which states they operate in — Colorado, California, Illinois have the most active AI-specific insurance regulation

**Live discovery:**

| Question | Listen For → |
|---|---|
| How does your compliance team manage the requirements from multiple state insurance departments simultaneously — do you have a unified view across jurisdictions? | "No" / "per-state spreadsheets" → Narrative 02, multi-entity scoping moment |
| How often are you examined, and is it a market conduct exam, financial exam, or both? | Recent exam → Narrative 02 hook |
| Are you using AI or algorithmic models in any part of your underwriting, claims processing, or prior authorization workflows? | "Yes" → Colorado AI Act / NAIC AI Bulletin directly applicable — Narrative 03 + 05 |
| Have you received any regulatory inquiry specifically about your use of AI in claims or underwriting decisions? | "Yes" → immediate Narrative 03 hook — "your regulator is already asking" |
| Do you have a documented process for consumer notification when AI is used in a consequential decision? | "No" or "we're working on it" → Colorado AI Act compliance gap — Narratives 03 + 05 |
| Your vendors — especially claims processors, utilization management firms, and pharmacy benefit managers — do they handle PHI? How do you assess their controls? | PHI + third parties → Narrative 01 and/or Narrative 04 (health plan scenario is directly applicable here) |
| How does your BCM program connect to your vendor relationships — if your largest claims processor went down, how quickly would you know the recovery timeline? | "It doesn't really" → Narrative 04 service dependency mapping |
| Are you subject to DORA if you operate in Europe, or any state-level operational resilience requirements? | Yes → BCM angle, confirm SKU |

**Narrative 04 note:** The health plan scenario is purpose-built for health plan audiences — claims processing vendor, PHI, HIPAA, service dependency. Use it directly with minimal adaptation.

---

### Healthcare Provider

**Regulatory context:** CMS Conditions of Participation, Joint Commission accreditation, OIG (fraud/waste/abuse), state health department licensing, HIPAA (OCR), clinical AI guidance (FDA for SaMD, CMS for clinical decision support), 21st Century Cures Act (information blocking), state surprise billing laws.

**Pre-call research:**
- 🔍 Check CMS enforcement database for recent CoP violations or survey deficiencies
- 🔍 Check OIG exclusion database and any recent corporate integrity agreements (CIAs)
- 🔍 Check Joint Commission Quality Check for accreditation status
- 🔍 Look for any press coverage of denied claims AI, diagnostic AI tools, or patient safety incidents linked to technology

**Live discovery:**

| Question | Listen For → |
|---|---|
| Is your compliance program managing Joint Commission, CMS, and state requirements separately, or do you have a unified control framework? | "Separately" → Narrative 02, cross-framework mapping moment |
| When did you last have a Joint Commission survey or CMS survey, and were there any findings? | Recent finding → Narrative 02 direct trigger |
| Do you have a Corporate Integrity Agreement with OIG currently? | "Yes" → immediate urgency — control testing and evidence requirements are contractually mandated |
| Are you using any AI-assisted clinical tools — diagnostic imaging AI, clinical decision support, prior authorization AI? | "Yes" → FDA Software as a Medical Device (SaMD) and CMS clinical decision support guidance apply — Narrative 03 |
| Who in your organization owns the governance of clinical AI tools — is it IT, clinical informatics, compliance, or risk? | "Nobody really owns it yet" → Narrative 03 opening hook |
| How do you manage the risk of vendors who have access to PHI — EHR vendors, revenue cycle management firms, cloud infrastructure providers? | Large vendor footprint with PHI → Narrative 01 or 04 |
| If OCR came to you tomorrow for a HIPAA breach investigation, how long would it take to produce a complete audit trail of vendor access and control attestations? | "Days or weeks" → Narrative 01 Act 2 |
| How does your compliance team currently track regulatory changes — new CMS rules, updated CoPs, state surprise billing amendments? | Manual tracking / late discovery → Narrative 05 |

**Sector note:** Clinical AI governance is a rapidly growing pressure point — CMS finalized requirements for AI use in prior authorization in 2024, and FDA's SaMD framework creates documentation obligations most provider compliance teams aren't ready for. This is an underserved narrative gap worth developing.

---

### Life Sciences / Pharma

**Regulatory context:** FDA (21 CFR Part 11, GxP, drug approval, device approval), EMA (EU), ICH guidelines, SOX (public companies), DEA (controlled substances), state pharmacy boards, AI in drug discovery / clinical trials / manufacturing quality, FDA's AI/ML action plan for software in medical devices.

**Pre-call research:**
- 🔍 Check FDA Warning Letters database for recent GxP or Part 11 violations
- 🔍 Check SEC EDGAR for recent SOX material weaknesses or auditor commentary on IT controls
- 🔍 Check FDA's 483 Observation database for inspection findings
- 🔍 Look for any press coverage of clinical trial data integrity issues or manufacturing quality incidents

**Live discovery:**

| Question | Listen For → |
|---|---|
| How does your team manage the intersection of GxP compliance and your broader IT control framework — are they separate programs or unified? | "Separate" → Narrative 02, cross-framework unification moment |
| Have you received any FDA Warning Letters or 483 Observations related to data integrity, electronic records, or system validation in the last three years? | "Yes" → Narrative 02 direct trigger — examiner-ready evidence chain is your hook |
| Your validated systems — how do you demonstrate that controls are operating effectively in a way that satisfies both Part 11 and your internal audit? | "We run two separate processes" → evidence reuse, Narrative 02 Act 2 |
| Are you using AI in any part of your drug discovery, clinical trial management, or manufacturing quality workflows? | "Yes" → FDA AI/ML action plan, ICH E6(R3) for AI in clinical trials — Narrative 03 |
| How do you currently govern the validation lifecycle of AI/ML models used in regulated processes — who owns that, and how is it documented? | "We're figuring it out" / "it lives in IT" → Narrative 03 hook — board-level accountability for AI in regulated contexts |
| Do you work with CROs, CMOs, or other third parties who have access to your clinical or manufacturing data? How do you assess their controls? | Large CRO/CMO footprint → Narrative 01, TPRM angle |
| How do you stay current on FDA guidance updates, ICH revisions, and EMA changes — is there a process, or does it depend on who happens to notice? | "Depends on who notices" → Narrative 05 / RCM |
| Are you subject to DORA if you operate in Europe? | Yes → BCM/OR angle, confirm SKU |

**Sector note:** Part 11 / GxP validation and AI governance are converging — FDA's 2024 AI/ML action plan explicitly addresses AI in drug development and manufacturing. This is a strong Narrative 03 hook for pharma that doesn't rely on general "board AI pressure" language — the regulatory obligation is specific and documented.

---

### Other Verticals — Placeholder Sections

> **For SCs in other verticals:** Expand these sections with the same format used above — pre-call research sources, live discovery questions, and "listen for" annotations tied to narrative selection.

---

### Financial Services / Banking
**Regulatory context:** OCC / Federal Reserve / FDIC examination, SR 11-7 (model risk), Basel III, BSA/AML, SEC/FINRA (broker-dealers), DORA (EU operations), state banking departments.

*[Expand with vertical-specific questions — see format above]*

---

### Technology / SaaS
**Regulatory context:** SOC 2 Type II, ISO 27001, FedRAMP (government contracts), CCPA/CPRA, EU AI Act (if deploying AI products in Europe), SEC cybersecurity disclosure rules (if public).

*[Expand with vertical-specific questions — see format above]*

---

### Energy / Utilities
**Regulatory context:** NERC CIP (critical infrastructure), FERC, state PUC, EPA, NRC (nuclear), OT/ICS security risk.

*[Expand with vertical-specific questions — see format above]*

---

### Government / Public Sector
**Regulatory context:** NIST RMF, FedRAMP, FISMA, CMMC (defense contractors), OMB AI guidance, state-level AI policies.

*[Expand with vertical-specific questions — see format above]*

---

## Part 3: SKU Confirmation Questions

Use these to confirm scope cleanly without making it feel like an interrogation. Ask them naturally after you've surfaced a pain point — not as a checklist.

| SKU | Confirmation question |
|---|---|
| TPRM | "Is third-party risk management part of what you're evaluating here, or is that a separate initiative?" |
| AI Control Tower | "Is AI governance something you're looking to address in this purchase, or is that a future phase?" |
| BCM / Operational Resilience | "Is business continuity management in scope for this conversation, or is that owned by a different team?" |
| Now Assist for IRM | "Are you looking at AI-assisted capabilities — things like automated risk summaries or AI-generated policy drafts — or is the focus on the core platform first?" |
| IRM Enterprise (Risk Events) | "Are operational loss events and risk event tracking part of your requirements?" |

---

## Quick Reference — What Heard → What Confirmed → What to Build

| Heard in discovery | SKU confirmed | Build this |
|---|---|---|
| Exam finding / audit gap | IRM Pro | Narrative 02 |
| Exam + "we hear about regs too late" | IRM Pro | Narratives 02 + 05 combined |
| Vendor breach / third-party incident | IRM Pro + TPRM | Narrative 01 |
| Board AI pressure / AI regulation | IRM Pro + AI Control Tower | Narrative 03 |
| AI regulation + regulatory change | IRM Pro + AI Control Tower | Narratives 05 + 03 |
| Full platform / "show me everything" | IRM Pro + TPRM + BCM | Narrative 04 |
| Existing ServiceNow + expanding into IRM | Whatever is confirmed | Lead with "platform you already own" — platform connectivity is your primary differentiator |
