# Common IRM RFP Questions — Pre-Built Responses

These are pre-researched, defensible responses to questions that appear frequently across IRM/TPRM RFPs. Use as a starting point — always review against the specific question wording and confirmed SKU scope before using.

All responses reflect the **Australia release** unless noted.

---

## Policy & Compliance Management (IRM Pro — Always Safe)

**Q: Does the platform support mapping controls to multiple regulatory frameworks simultaneously?**
Rating: Fully Supported (OOTB)
Response: ServiceNow Policy & Compliance Management supports many-to-many mapping between control objectives and regulatory citations via the Unified Compliance Framework (UCF). A single control can be cited against multiple authority documents simultaneously, eliminating duplicate controls and providing a single point of remediation across frameworks. UCF content (pre-mapped authority documents) requires a UCF license — confirm whether UCF is included in scope.

---

**Q: Can the platform automatically notify control owners when a control test is due?**
Rating: Fully Supported (OOTB)
Response: ServiceNow Policy & Compliance Management includes configurable notification workflows that alert control owners, managers, and delegates based on scheduled assessment dates and overdue thresholds. Notifications are sent via email and in-platform alerts and are configurable by role, frequency, and escalation path without custom development.

---

**Q: Does the platform support evidence collection and attachment for control testing?**
Rating: Fully Supported (OOTB)
Response: Control test records in ServiceNow Policy & Compliance support direct file attachment, URL linking, and integration with the ServiceNow document management capability. Evidence is versioned and time-stamped, associated with the specific test instance, and accessible to auditors through the Audit Management module without requiring separate retrieval.

---

**Q: Can compliance posture be reported at the enterprise level, business unit level, and control level?**
Rating: Fully Supported (OOTB)
Response: ServiceNow Policy & Compliance Management supports hierarchical compliance reporting through the GRC entity model. Compliance posture — including control coverage, test results, and issue status — is reportable at the enterprise, entity (business unit or department), policy, and individual control levels via the built-in compliance dashboards and Platform Analytics indicators.

---

## Risk Management — Advanced (IRM Pro — Always Safe)

**Q: Does the platform support qualitative and quantitative risk assessment?**
Rating: Fully Supported (OOTB)
Response: ServiceNow Advanced Risk Management supports both qualitative (likelihood × impact matrix) and quantitative risk scoring within the same platform. Risk Assessment Methodologies (RAMs) are configurable to use qualitative scales, numeric scoring, or calculated factors. Multiple RAMs can coexist to support different risk domains or business units.

---

**Q: Can the platform generate a risk heatmap?**
Rating: Fully Supported (OOTB)
Response: The Advanced Risk Management workspace includes a configurable risk heatmap displaying inherent and residual risk by likelihood and impact. The heatmap is filterable by entity, risk category, and time period and is available in both the Risk Manager workspace and as a Platform Analytics dashboard component.

---

**Q: Does the platform support risk appetite and tolerance tracking?**
Rating: Fully Supported (OOTB)
Response: ServiceNow Advanced Risk Management includes configurable risk appetite statements and tolerance thresholds at the entity level. When a risk's residual score breaches its tolerance threshold, the platform generates automated alerts and can trigger workflow actions including escalation and mandatory response tasks.

---

**Q: Can risks be linked to controls, issues, and audit findings?**
Rating: Fully Supported (OOTB)
Response: ServiceNow IRM uses a shared data model across Risk, Policy & Compliance, and Audit Management modules. Risks are natively linkable to related control objectives, open issues, remediation tasks, and audit observations — providing a traceable chain from risk to control to evidence without custom integration.

---

## Audit Management (IRM Pro — Always Safe)

**Q: Does the platform support a risk-based audit planning process?**
Rating: Fully Supported (OOTB)
Response: ServiceNow Audit Management supports risk-based audit planning through integration with the Risk Management module. Audit scope and prioritization can be driven by risk scores, control test failures, and open issues from the compliance program. Audit plans, engagements, and fieldwork are managed within the Audit Workspace.

---

**Q: Can the platform track audit findings and remediation to closure?**
Rating: Fully Supported (OOTB)
Response: Audit observations and findings in ServiceNow Audit Management include configurable remediation workflows with task assignment, due date tracking, evidence requirements, and escalation. Finding status is tracked from identification through remediation and closure, with full audit trail and history.

---

## TPRM (Separate SKU — Confirm Before Use)

**Q: Does the platform support tiered vendor risk classification?**
Rating: Fully Supported (OOTB) ⚑ Requires TPRM SKU
Response: ServiceNow TPRM supports configurable vendor tiering based on inherent risk scoring. Inherent risk is calculated from questionnaire responses, vendor attributes, and engagement data. Tier assignment drives assessment frequency, depth of due diligence, and monitoring cadence automatically.

---

**Q: Can vendors complete assessments without a ServiceNow license?**
Rating: Fully Supported (OOTB) ⚑ Requires TPRM SKU
Response: ServiceNow TPRM includes an Engagement Portal that allows vendors to complete assessments, upload evidence, and respond to requests without a ServiceNow license or account. The portal is accessible via a secure, time-limited URL delivered by email. Branding and domain customization are supported with configuration.

---

**Q: Does the platform support continuous monitoring of third-party risk?**
Rating: Supported with Configuration ⚑ Requires TPRM SKU; external risk intelligence provider required for automated feeds
Response: ServiceNow TPRM supports continuous monitoring through integration with external risk intelligence providers (e.g., BitSight, SecurityScorecard, Sayari). Integration configuration is required to connect a specific provider. Once connected, risk score changes can trigger automated reassessment workflows and alert notifications. Without an external provider, monitoring is event-driven rather than continuous.

---

**Q: Can the platform support a federated third-party risk model where business units own their vendor relationships?**
Rating: Supported with Configuration ⚑ Requires TPRM SKU
Response: ServiceNow TPRM supports a federated engagement model where business units initiate and manage vendor engagements while a central TPRM team maintains program governance and policy. Role-based access controls, engagement ownership fields, and configurable approval workflows enable this separation. Configuration of roles, entity hierarchies, and workflow routing is required to match the specific federated model.

---

## RCM / Regulatory Change Management (IRM Pro — Always Safe)

**Q: Does the platform support automated ingestion of regulatory updates?**
Rating: Supported with Configuration
Response: ServiceNow Regulatory Change Management (RCM) supports ingestion of regulatory content via RSS/Atom feeds and UCF integration. Configuration is required to connect specific regulatory feed sources. Once configured, new regulatory content is automatically ingested and can trigger impact assessment workflows that map changes to existing controls and policies.

---

**Q: Can the platform map a new regulation to existing controls automatically?**
Rating: Supported with Configuration
Response: ServiceNow RCM includes an impact analysis workflow that maps incoming regulatory changes to existing control objectives and policy statements via the UCF citation model. Automated mapping suggests affected controls based on the regulation's subject matter tags; final mapping requires reviewer confirmation. The degree of automation depends on UCF content coverage for the specific regulatory authority.

---

## AI Control Tower (Separate SKU — Confirm Before Use)

**Q: Does the platform provide an inventory of AI models used across the enterprise?**
Rating: Fully Supported (OOTB) ⚑ Requires AI Control Tower SKU
Response: ServiceNow AI Control Tower provides a centralized AI system inventory using the CMDB AI asset class. AI systems are catalogued with attributes including model provider, use case, data classification, deployment environment, and business owner. Inventory can be populated manually, via discovery, or through an intake request workflow.

---

**Q: Does the platform support AI risk assessments aligned to NIST AI RMF or EU AI Act?**
Rating: Supported with Configuration ⚑ Requires AI Control Tower SKU
Response: ServiceNow AI Control Tower includes a Smart Assessment Engine integration that supports AI risk assessments configurable to specific frameworks. NIST AI RMF and EU AI Act questionnaire templates can be configured or imported. Assessment results are linked to the AI system record and generate risk scores and recommended controls. Template configuration is required for specific framework alignment.

---

## Now Assist for IRM (Add-On — Confirm Before Use)

**Q: Does the platform use AI to assist with policy authoring or gap analysis?**
Rating: Fully Supported (OOTB) ⚑ Requires Now Assist for IRM add-on
Response: Now Assist for IRM includes generative AI capabilities for policy authoring (drafting policy statements from prompts), control gap analysis (summarizing gaps between a policy and its control coverage), and assessment summarization (synthesizing assessment responses into a narrative). These capabilities are available in the Australia release and require the Now Assist for IRM add-on license.

---

## Platform / General

**Q: Does the platform support SSO / SAML integration?**
Rating: Fully Supported (OOTB)
Response: ServiceNow supports SAML 2.0-based SSO integration with all major identity providers including Microsoft Entra ID (Azure AD), Okta, PingFederate, and others. SSO configuration is handled at the platform level and applies to all ServiceNow applications including IRM modules. Configuration by a ServiceNow admin or implementation partner is required.

---

**Q: Does the platform provide role-based access control (RBAC)?**
Rating: Fully Supported (OOTB)
Response: ServiceNow's access control model is built on roles, groups, and ACLs. IRM modules ship with predefined roles (e.g., sn_risk.manager, sn_compliance.manager, sn_audit.manager) and support custom role creation. ACLs control read, write, create, and delete access at the table and field level. No custom development is required for standard role-based access.

---

**Q: Does the platform provide audit trail and change history?**
Rating: Fully Supported (OOTB)
Response: ServiceNow maintains a complete audit trail for all record changes via the sys_audit table. Field-level history is configurable per table and is enabled by default for all IRM record types. Change history includes timestamp, user, field changed, old value, and new value, and is accessible to authorized users directly from the record.

---

**Q: Is the platform available as a SaaS/cloud deployment?**
Rating: Fully Supported (OOTB)
Response: ServiceNow is delivered exclusively as a cloud-based SaaS platform. All instances are hosted in ServiceNow's managed infrastructure across multiple global data center regions. There is no on-premises deployment option.

---

## Edge Cases and Frequently Misrated Questions

See `rating-edge-cases.md` for guidance on questions that are commonly over- or under-rated.
