# Demo Narrative 03: The Board AI Conversation
**Trigger:** AI governance pressure from the board  
**Primary Persona:** CISO / Chief Risk Officer  
**Supporting Personas:** GRC Manager, IT Risk Analyst  
**Slot:** 45–60 min  

---

## ⚠️ SKU Requirement
**This narrative requires AI Control Tower — a separate SKU from IRM.**  
Confirm AI Control Tower is in scope before using this narrative. If only IRM Pro is confirmed, use Narrative 02 and reference AI governance through the Policy & Compliance lens (NIST AI RMF as a framework) rather than AI Control Tower capabilities.

---

## The Setup (Before the Demo Starts)

The organization has deployed 23 AI models across business operations over the last 18 months — some built internally, most procured from vendors. Three weeks ago, the Board's Risk Committee asked a question nobody in the room could fully answer:

*"Which of our AI systems could cause us material harm if they failed, were manipulated, or produced a discriminatory outcome?"*

The answer involved a lot of "we think" and "we believe" and "we're working on an inventory." The Board set a 60-day deadline for a credible AI risk management framework. The CISO now owns it.

**The problem isn't the AI systems. The problem is that nobody has ever governed them.**

---

## Why Each Persona Cares

| Persona | Their Fear | What They Need to See |
|---|---|---|
| CISO / CRO | Personal accountability for AI-related incidents, regulatory exposure (EU AI Act, Colorado AI Act), board credibility | An enterprise-grade framework that works with their existing GRC investment |
| GRC Manager | Being handed a net-new governance program with no playbook and no tooling | Pre-built AI risk taxonomy, assessment templates, and control frameworks they don't have to author from scratch |
| IT Risk Analyst | Being asked to assess AI systems they didn't build, using frameworks they don't understand | Structured workflows and integration with the systems where AI models actually live |

---

## Story Arc — Platform Capabilities in Narrative Order

### Act 1: The Board Question (Minutes 1–10)
*Emotional beat: Exposure → Credible starting point*

Open with the question rather than the platform:

> "Your Board asked which AI systems could cause material harm.  
> Before you can answer that question, you need to answer a simpler one:  
> what AI systems do you actually have?"

Open **AI Control Tower** and show the AI model inventory. Not a spreadsheet — a governed registry with model metadata, business owner, deployment context, vendor or internal provenance, data inputs, and initial risk classification.

> "This is your answer to question zero. Before you can govern AI, you have to see it.  
> AI Control Tower gives you the inventory layer — and unlike a spreadsheet,  
> it's a living record that updates as new models are deployed."

**Capabilities surfaced naturally:**
- AI model inventory / registry
- Model metadata and classification
- Business owner and deployment context

**Transition line:** *"Now you know what you have. The Board's question was about harm. That means you need to know which of these models carry real risk."*

---

### Act 2: Which Ones Can Hurt Us? (Minutes 10–22)
*Emotional beat: Unknown exposure → Prioritized risk picture*

Navigate to the **AI risk assessment** workflow. Show a model being assessed against a structured risk framework — impact domains (financial, reputational, regulatory, operational, individual harm), likelihood factors, and data sensitivity.

Walk through a high-risk model — something like an AI-driven credit decisioning or HR screening model. Show how the inherent risk score is calculated, how it maps to regulatory classification (e.g., EU AI Act "high-risk" categories or Colorado AI Act covered systems), and how it drives the control requirements assigned to that model.

> "The Board didn't ask you to audit every AI model equally.  
> They asked you to find the ones that matter.  
> This assessment tells you which 3 of your 23 models need board-level attention —  
> and gives you the evidence trail to explain why those 3, not the other 20."

**Capabilities surfaced naturally:**
- AI risk assessment workflow
- Risk scoring and impact domain mapping
- Regulatory classification (EU AI Act / Colorado AI Act / NIST AI RMF)
- Control requirement assignment based on risk tier

**Transition line:** *"You've identified the high-risk models. The GRC Manager's question is: what controls are we supposed to have — and do we actually have them?"*

---

### Act 3: Do Our Controls Actually Work? (Minutes 22–35)
*Emotional beat: Framework anxiety → Structured assurance*

Show the **AI control framework** — pre-built controls mapped to NIST AI RMF, ISO 42001, or the EU AI Act (whichever resonates with the audience). Point out that these aren't custom-built by the GRC team — they come with the platform.

Navigate to a specific high-risk model and show its assigned controls: bias and fairness testing, human oversight requirements, explainability documentation, model drift monitoring, incident response procedures.

Show a control that's currently failing or untested — and walk through what happens: issue created, owner assigned, remediation task generated, evidence required before closure.

> "The AI Act doesn't tell you what good looks like for your specific model.  
> This framework does. And critically — it tells you which controls you're missing  
> before the regulator asks."

Then show **Now Assist for IRM** generating a control gap narrative — a plain-language summary of the model's current compliance posture against its assigned framework. Point to this as what goes to the Board, not a spreadsheet.

**Capabilities surfaced naturally:**
- Pre-built AI control frameworks (NIST AI RMF, ISO 42001, EU AI Act)
- Control assignment and testing workflow
- Issue creation from failed controls
- Now Assist narrative generation for executive reporting

**Transition line:** *"The CISO can now answer the Board's harm question. But the analyst is worried about something else — what happens when a model behaves unexpectedly after it's deployed?"*

---

### Act 4: Something Goes Wrong (Minutes 35–48)
*Emotional beat: Inevitable incidents → Managed response*

Introduce an AI incident scenario — a model producing outcomes that appear biased, a model drift event flagged by monitoring, or a vendor AI system behaving outside of its contracted parameters.

Show the **AI incident management** workflow: the event is logged against the specific model record, the risk assessment is automatically flagged for reassessment, the business owner and model risk team are notified, and the incident is linked to the relevant control that should have prevented it.

> "AI incidents aren't rare — they're inevitable.  
> The question isn't whether your models will behave unexpectedly.  
> The question is whether you have a structured response when they do —  
> and whether you can show the regulator that you caught it, contained it,  
> and closed the loop."

Show how the incident feeds back into the model's risk profile — updating the residual risk score, triggering a re-assessment if severity warrants it, and creating an auditable record of organizational response.

**Capabilities surfaced naturally:**
- AI incident logging and workflow
- Model risk profile update on incident
- Automated re-assessment trigger
- Audit trail for regulatory response

---

### Act 5: The 60-Day Answer (Minutes 48–58)
*Emotional beat: Deadline pressure → Board-ready response*

Close by returning to the Board's original question and showing how you answer it — not with a presentation, but with a live view.

Pull up the **AI governance executive dashboard**: model inventory by risk tier, control coverage percentage, open incidents by severity, regulatory exposure summary (EU AI Act categories, Colorado AI Act covered systems), and remediation progress.

> "In 60 days, you walk back into that Board meeting.  
> Not with a slide deck built the night before.  
> With a live dashboard that answers their question in real time —  
> and that you'll be able to show them every quarter from now on."

Then land the strategic point:

> "Every other team in your organization is trying to move faster with AI.  
> Your job as the risk function isn't to slow them down.  
> It's to give them a framework that lets them move fast and stay governable.  
> That's what this platform does."

---

## Payoff Statement

> "The Board's question was about harm. But the real question underneath it was:  
> does our risk function understand AI well enough to govern it?  
> This platform doesn't just answer the Board's question.  
> It demonstrates that your GRC program has grown up to meet the AI moment."

---

## Demo Gotchas / Prep Notes

- Know your audience's regulatory context before this demo — EU AI Act language resonates in financial services and EU-operating companies; Colorado AI Act is more relevant for US-domiciled insurers and lenders; NIST AI RMF is the safest universal framing
- The AI Control Tower inventory is most compelling when it has 10+ models pre-loaded with varied risk tiers — a single model doesn't tell the governance story
- Now Assist narrative generation is a strong closer but needs to be pre-tested in the demo instance — the output quality varies depending on how well the model record is populated
- If the prospect already has an AI inventory (in a spreadsheet or Archer): acknowledge it and pivot to "you have the data, we give you the governance layer around it" — don't imply they've been negligent
- Common objection: "we don't have enough AI models to justify a dedicated governance platform" — counter with: "you have 23 today. How many will you have in 18 months? And which of those will your regulator ask about first?"

---

## Connecting This Narrative to the Broader IRM Story

AI governance is the newest pressure, but it doesn't exist in isolation. The strongest version of this demo closes by showing how AI risk sits inside the enterprise risk hierarchy — an AI incident that creates operational risk, which triggers a control failure, which rolls up into the board risk report. That's the IRM integration story: AI Control Tower isn't a standalone tool, it's the newest module in a risk management program your prospect is already trying to build.

