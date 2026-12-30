# ServiceNow IRM RFP Seed Questions
**Source:** ServiceNow RFP Seeding Document — Integrated Risk Management (IRM), Australia Release (March 2026)  
**Scope:** IRM platform only. Separate seed docs exist in SSC for: TPRM, Privacy Management, BCM/DORA/Operational Resilience, Common Core (GRC Metrics/SAE)

## How to Use This File

These are ServiceNow-authored seed questions — written knowing exactly what the platform delivers. When a prospect's RFP question matches or closely paraphrases a seed question, rating confidence is high. When a prospect has modified a seed question (added "natively", "in real time", "without customization", etc.), flag the delta and apply the rating decision tree from rfp-response-workflow.md rather than inheriting the implied OOTB answer.

## SKU Flags Applied in This Document

| Flag | Meaning |
|---|---|
| ✅ IRM Pro | Safe to rate — included in IRM Pro |
| ⚠️ Enterprise | IRM Enterprise tier only — confirm before rating |
| ⚠️ Federal/CAM | CAM is a federal/public sector capability — not standard IRM Pro |
| ⚠️ Now Assist | Requires Now Assist for IRM add-on |
| ⚠️ UCF | Requires UCF license — confirm separately |
| ⚠️ Confirm | Capability exists but verify release availability or scope before rating |

---

## Risk Management ✅ IRM Pro (unless flagged)

- The solution should support dynamic user assignment in risk event response templates, allowing risk event owners, issue leads, and approvers to be assigned based on entity owner fields or entity stakeholder personas rather than static users, making risk event automation scalable across large, changing organizations.
- The solution should provide a dedicated Model Risk Management application that allows financial organizations to assess and manage risks in quantitative models with a guided, playbook-based lifecycle — covering initiation, pre-deployment, oversight, and retirement — and enables them to manage and govern mathematical and statistical models in a structured, auditable, and configurable way. ⚠️ Confirm — Model Risk Management is a specific application; verify availability and whether it requires separate licensing
- The solution must enable proactive identification, validation, and mitigation of model risks (model risk management). *(Advanced Risk)*
- The solution should automatically compute materiality and risk ratings from smart assessment questionnaire responses to determine a model's criticality tier, while allowing governance teams to manually override computed tiers with documented justification, ensuring both automation and human oversight in model governance.
- The solution should support configurable task scheduling for periodic risk assessments and validations, allowing rules to be set by model tier with custom frequencies (semi-annual, annual, custom), and should respect user-level overrides so automated rules don't override specific user preferences.
- The solution should enable pre-population of assessment responses from prior submissions, reducing the burden of repetitive data entry during periodic monitoring cycles and ensuring continuity of risk assessment records.
- The solution should be integrated with the ServiceNow Document Management System (DMS), enabling model documentation to be versioned and lifecycle-managed, ensuring that specification changes are tracked over time rather than replaced by untracked attachments.
- The solution should include an AI-powered risk identification agent that searches internal risk statements, leverages AI knowledge, performs optional external web searches, and asks contextual follow-up questions to suggest highly relevant risks for a given entity, reducing the manual effort of stakeholder workshops. ⚠️ Now Assist
- The solution should allow users to interactively refine AI-suggested risks through conversational edits — including removing or modifying suggested risks before they are committed — ensuring the final risk list reflects user judgment before it enters the formal risk workflow. ⚠️ Now Assist
- The solution must provide a dynamic, grid-based interface for risk assessment, offering a flexible and intuitive spreadsheet-style experience for power users that improves evaluation accuracy and productivity. *(Advanced Risk)*
- The solution must provide a configurable, grid-based view of entity-linked risks, controls, KRIs, and events to centralize information for faster, more efficient analysis.
- The solution should launch an out-of-the-box matrix report ("Entity Device Risk Profile Matrix") in the Risk Workspace, showing aggregated risk ratings, related controls, risk events, and issues for each entity in a single screen and centralizing all risk information for decision-making.
- The solution should support AI-driven risk assessment summarization from multiple LLM providers, including ServiceNow, Anthropic, Google Gemini, and OpenAI so users can select their preferred AI provider. ⚠️ Now Assist
- The solution must provide a one-click solution for summarizing risk event data from all relevant data (root causes, recovery actions, and losses) to support faster risk event interpretation and response. ⚠️ Now Assist; also note risk events require ⚠️ Enterprise
- The solution should support the creation of multi-dimensional, composite entities that combine two or more entities from different classes for better accountability.
- The solution should support the ability of the risk teams to collect information on an entity and multiple risks, then perform bulk assessments on multiple risks and controls later.
- The solution must provide ability to manage risks through entire lifecycle, from identification to retirement of risks.
- The solution must empower risk practitioners to create their own risk identification questionnaire using an intuitive assessment designer.
- The solution must provide an intuitive and contemporary experience for respondents, improving employee engagement and the thoroughness of completing risk identification tasks.
- The solution should include a risk appetite framework to allow customers to define their risk appetite statement, risk appetite in a quantitative and/or qualitative manner, and risk tolerance in a quantitative and/or qualitative manner.
- The risk appetite/tolerance standing should be visible to the control owner during review and assessment of risks they own.
- The solution should allow multiple risk assessment methodologies depending on the type of risk being assessed or the object being assessed.
- The solution must be able to facilitate risk assessments, including designing risk assessments, and assigning risk assessments on a scheduled basis.
- The solution must provide flexibility to complete risk assessments against any business entity including departments, facilities, applications, business processes, etc.
- The solution must be able to adapt risk metrics to changing risk posture, including vulnerabilities and security incidents.
- The solution must be able to assign risk scores quantitatively and qualitatively.
- The solution must be able to define Inherent SLE, Residual SLE, Inherent ARO, Residual ARO, Inherent ALE, Residual ALE. Resulting in Inherent Score, Residual Score, Calculated ALE, and Calculated Score.
- The solution must be able to aggregate inherent and residual risk scores in accordance with the defined business hierarchy.
- The solution must be able to create dashboards and reports for risk management.
- The solution must be able to assign mitigating controls to reduce inherent risks.
- The solution should allow for risk and control self-assessment (RCSA).
- The solution must allow automation of an annual RCSA campaign for each Line of Business to complete their risk and control evaluations.
- The solution must be able to automatically create issues for risk remediation/acceptance in case of failed risk monitoring.
- The solution must be able to provide risk response including, but not limited to, accept, avoid, mitigate, and transfer.
- The solution must allow risk responses to be defined as part of a holistic management plan of action.
- The solution must provide a consistent workflow for risk response strategies, including an approval configurator for multi-level and dynamic approvals.
- The solution must support associating issues and open risk response tasks with the appropriate risk response strategy.
- The solution must manage risk response strategies such as structured action plans with detailed tasks and assignments.
- The solution must be able to 'trend' risk levels over time to show dashboards of changes in risk posture as mitigating controls or other responses are applied.
- The solution must provide insight into risk exposure of the organization by leveraging continuous risk monitoring to automatically update risk scores.
- The solution should have simple first line user experiences inclusive of a portal to allow submission of risk assessments.
- The solution should give context of the risk assessment for the first line to better understand the purpose of the assessment.
- The solution should embed real-time metrics and visualization of mitigating risk data to allow the first line to understand the current state of the risk they own.
- The solution should provide a way to visualize the severity, total count, risk id and risk name of risks both inherent and residual with the ability to drill down for more details.
- The solution should allow risk metrics to be collected to identify when a threshold has been crossed and to track data types such as numbers, percentages, and monetary amount.
- The solution should include a dynamic risk heatmap to visualize inherent, residual, and risk trends on the heatmap based on the risk assessment methodology or a specific focused entity.
- The solution should allow for simulated risk assessments to allow flexibility to a customer when analyzing a change in scoring calculations before impacting real-time reporting.
- The solution must permit Target Risk Assessment through which risk targets can be set and assessed and progress to the set targets can be managed and monitored through a purpose-built workflow.
- The solution should allow for a flexible review and feedback workflow to be overlayed to risk and/or compliance activities for collaboration between the 1st and 2nd line of defense.

---

## Enhanced Risk Response Management — Loss Events Management ⚠️ Enterprise

> **SKU Gate:** Loss Events / Operational Loss is IRM Enterprise only. Do NOT rate any question in this section as supported for an IRM Pro customer. If Enterprise is not confirmed, mark entire section as Out of Scope (SKU).

- The solution must provide Loss Event Management and workflow capabilities.
- The solution should support the ability to ingest loss event data from other external systems (such as worker's comp or employee surveillance systems).
- The solution must provide loss event impact and root cause assessment capabilities with associated knowledge base article or help text guidance (such as bands of financial impact dollar ranges, tiers of numbers of customers impacted, and others).
- The solution should have embedded AI/ML capabilities to suggest grouping similar Loss Events to analyze and remediate in a consolidated manner.
- The solution must allow users to specify a static date for currency conversion in risk event entries instead of the date of impact.
- The solution must allow for overriding dates in the risk response template configuration to reflect the date of execution rather than the date of impact.

---

## Policy and Compliance Management ✅ IRM Pro (unless flagged)

- The solution should introduce a Control Objective Change Management Workflow with draft, review, and publish stages, preventing incomplete updates from impacting downstream controls, policies, and risks until changes have been formally approved and published.
- The solution should support major and minor revision types on control objective changes, automatically resetting associated controls to draft for major changes while preserving control states for minor, cosmetic updates — eliminating unnecessary rework across the attestation and review cycle.
- The solution should consolidate Unified Compliance Framework (UCF) and non-UCF control objectives into one streamlined workflow, reducing duplication and eliminating siloed control management. ⚠️ UCF license required for UCF content
- The solution should leverage dynamic approval configuration on control objective workflows, allowing organizations to define multi-level approval rules based on revision type, record classification, or other conditions, ensuring structured and traceable governance over control objective changes.
- The solution must ensure every control objective update follows the required review and approval process before publishing, reinforcing accountability and compliance integrity and providing stronger oversight.
- The solution must analyze large sets of control objectives, retrieve semantically similar objectives, remove redundant objectives, and automatically generate summarized control objective statements, reducing the manual effort, increasing standardization, eliminating redundancy, and improving auditability. ⚠️ Now Assist
- The solution should introduce an effective date field on control objectives, enabling compliance managers to schedule when approved changes take effect and auto-publish on the target date, providing greater planning flexibility and reducing manual intervention.
- The solution should use a GenAI-powered Control Objective Change Management Agent to analyze citation changes, identify impacted control objectives, and recommend updated descriptions and supplemental guidance — eliminating manual review effort and ensuring control objectives stay aligned with the latest regulatory requirements. ⚠️ Now Assist
- The solution should enable direct association of controls to citations (in addition to the existing control objective mapping), correcting compliance score roll-up calculations and providing accurate, entity-specific compliance reporting where shared control objectives span multiple jurisdictions or entities.
- The solution should include UCF control objectives as recommendations within the rationalization process, ensuring third-party framework content is considered alongside internal control objectives when identifying and eliminating duplicates, while auto-dismissing unretained UCF items rather than incorrectly retiring them. ⚠️ UCF license required
- The solution should enhance the policy exception approval experience by surfacing key details (valid from/to dates, reason) in a quick-summary card at the point of approval and enforce validation to ensure exceptions can only be raised on issues with an underlying control — reducing approver confusion and improving exception data integrity.
- The solution should introduce a Unified Content Accelerator with a DORA content pack available directly within the compliance workspace, enabling compliance admins to activate pre-built regulatory content in a few clicks and accelerating time-to-compliance for key regulatory frameworks. ⚠️ UCF / content pack license — confirm availability
- The solution must support flexible, rule-based, and dynamic approval configuration for both policy exceptions and extensions, reducing manual configuration overhead.
- The solution should be able to update compliance scores based on an average of both direct controls and downstream entities.
- The solution should allow users to temporarily turn off syncing of policies between SharePoint/Google Drive/OneDrive documents to avoid creating issues with downloading large policy texts.
- The solution should support two frequency fields for control attestations (creation date and completion date) for clarifying due dates for the business user.
- The solution should support deduplication of citations in UCF authority documents and retain the control objectives in the updated version. ⚠️ UCF license required
- The solution must align with the Cyber Risk Institute (CRI) profile, including detailed diagnostic statements (control objectives) and mapping to financial services regulatory references, with 2500+ regulations mapped to 318 control objectives. ⚠️ UCF / CRI content pack — confirm availability
- The solution must provide four tiers of applicability to accommodate institutions of different sizes.
- The solution must meet regulatory standards for the financial sector and be NIST 2.0 compliant.
- The solution should offer a level of natively available regulatory and control content to be adopted based on organizational requirements. ⚠️ UCF license required for pre-mapped content
- The solution must provide workflow capabilities to manage entire policy lifecycle from draft to retirement of policies.
- The solution must allow policies to be authored and redlined in SharePoint, OneDrive, or Google Drive.
- The solution must allow control overread/write access to cloud files based on configurable permissions.
- The solution must support creating a SharePoint, OneDrive, and/or Google Drive document from the policy form, with auto-syncing of updates between both applications.
- The solution must be able to map citations from authoritative requirements directly to policies and control objectives allowing customers to "test once comply with many".
- The solution must be able to relate risks to controls.
- The solution must provide SOX/PCI/other compliance management and reporting capabilities.
- The solution must be able to create dashboards and reports for compliance management.
- The solution must be able to integrate with and import content from the Unified Compliance Framework (UCF) and other content providers out of box. ⚠️ UCF license required
- The solution must be able to import existing policies and controls framework.
- The solution must be able to monitor failed controls and facilitate issues management.
- The issue management solution should incorporate AI/ML capabilities to suggest issue remediation or issue grouping. ⚠️ Now Assist
- The solution must be able to schedule evidence collection for compliance activities through automated continuous monitoring.
- The solution must be able to request risk assessment for a policy exception.
- The solution must be able to "follow" high visibility GRC activities with real-time updates, in case of management involvement.
- The solution must be able to "trend" a business unit's or the company's compliance levels to a specific requirement.
- The solution should support a flexible control architecture to support creation of multiple localized controls on the same high level control objective and entity.
- The solution should allow for a common controls framework to allow customers to define reliant entities to consume the outcome of the control testing. This framework gives customers the ability to "test once, rely on many".
- The solution should support granular attestation of individual control requirements rolling up to the overall control.
- The solution must support hybrid controls allowing a control to inherit effective outcomes from a common control while also being tested for system-specific attributes.
- The solution must allow for a many-to-many architecture within issue management so all leading factors of an issue can be documented in a consolidated form and remediated in a consolidated form.
- The solution must have a no-code, configurable approval engine to define the appropriate stakeholder as the final approval when outside the compliance team's expertise.
- The solution must provide additional reference information, such as control descriptions and key controls, for attestation respondents.
- The solution must enable respondents to easily handle multiple assessments simultaneously by opening them in one combined view.

---

## Policy Acknowledgement ✅ IRM Pro

- The solution should allow employees to receive notifications that they have to acknowledge that they have read and understood company policies that have been assigned to them.
- The solution should allow for employees to access the respective policies through an intuitive portal and/or through links that are contained within the body of the notification emails they receive.
- Policy owners and compliance teams should be able to see which employees have completed the task of reviewing and acknowledging that they have read and understood the policies that have been assigned to them.

---

## Regulatory Change Management ✅ IRM Pro (unless flagged)

- The solution must automate mapping of regulatory alerts to internal business controls to eliminate tedious manual matching tasks and make compliance faster and easier.
- The solution should be able to distill regulatory alerts into business-relevant summaries that highlight the most important changes so that the risk team spends less time interpreting complex updates and more time addressing impacted business operations. ⚠️ Now Assist
- The solution should be able to map regulatory alerts to control objectives, automating a highly manual, time-intensive task and making compliance easier.
- The solution should use an AI-powered Regulatory Alert Enrichment Agent to automatically search global regulatory sources in real time — fetching summaries, fines and penalties, key dates, taxonomy, and authoritative citations — delivering a complete regulatory picture in seconds rather than hours and eliminating manual research. ⚠️ Now Assist
- The solution should save AI-enriched regulatory alert insights to a new "Enriched Insights" field on the alert record, creating a living document that persists on the record and is used to improve downstream recommendation accuracy. ⚠️ Now Assist
- The solution should use an AI-powered Regulatory Alert Impact Scan Agent to automatically perform semantic search across the existing compliance library — identifying and recommending impacted citations, control objectives, controls, and policies — replacing a slow, error-prone manual process with instant, contextual recommendations. ⚠️ Now Assist
- The solution should extend the regulatory alert recommendation framework to include internal policies alongside citations, controls, and control objectives, ensuring that compliance teams can automatically identify which policies need to be reviewed, updated, or newly created when a new regulation arrives.
- The solution should use an AI-powered Action Plan Generation agent to automatically create execution-ready implementation plans upon alert approval, analyzing the alert's context, impacted areas, and historical regulatory patterns to generate structured regulatory tasks and pre-filled action tasks. ⚠️ Now Assist
- The solution should organize AI-generated regulatory action plans into structured task types — such as control updates, citation amendments, policy revisions, and business changes — with pre-filled instructions for each action task. ⚠️ Now Assist
- The solution should leverage historical regulatory alert intelligence when generating new implementation plans, learning from prior regulatory tasks and workflows to reuse proven implementation approaches. ⚠️ Now Assist
- The solution must allow the creation of multiple regulatory change tasks for each regulatory alert and the direct linking of impacted areas (e.g., Legal, HR, Finance), to their tasks from the alert view.
- The solution should enable the development of assessment templates to identify and address unique regulatory requirements (impact assessments) and business needs (risk-based assessments).
- The solution must provide AI-driven mapping of regulatory alerts and changes to authority document citations. ⚠️ Now Assist for AI-driven mapping; manual mapping is IRM Pro
- The solution must allow users to explore recommended citations, including confidence scores, update history, and contextual insights.
- The solution must automatically route regulatory issues to the appropriate domain experts or compliance teams.
- The solution must support routing criteria such as keywords, regulation type, or issue type, allowing assignment of both issue and alert ownership.
- The solution must proactively manage regulatory risks and obligations, eliminating manual processes.
- The solution should integrate with a variety of intelligence providers to feed the system with the most up to date regulations. ⚠️ Confirm — requires external provider connection and configuration
- The solution should allow for manual entry of regulatory alerts/changes.
- The solution should allow for bulk upload (from excel) of regulatory alerts/changes.
- The solution should offer a framework through workflow for management of regulatory changes.
- The solution should allow for an impact assessment to better understand how the regulatory change affects the business.
- The solution should allow for a taxonomy manager to define an internal taxonomy which can be mapped to external regulatory taxonomies to address standardization.
- The solution should allow for triage of regulatory events to identify events relevant to aspects of the business.
- The solution should allow for task-based actions and workflows to implement regulatory changes.
- The solution must come with OOB reports and dashboards showing regulatory feeds, queues for events, and queues for change implementations.

---

## Compliance Case Management ✅ IRM Pro (unless flagged)

- The solution should offer the ability for employees to raise sensitive confidential complaints anonymously while their identity remains completely hidden.
- The solution should provide AI-driven compliance case summarization that reads across all case fields, attachments, work notes, impacted areas, regulations, causes, consequences, and action tasks — generating a structured, instant summary with a single click. ⚠️ Now Assist
- The solution should present AI-generated summaries in structured sections covering case overview, events timeline, impact radius, evidence and work notes, causes and consequences, and actions and outcomes. ⚠️ Now Assist
- The solution should include a lesson learned section within the AI case summary that calculates a velocity analysis — showing how many days it took to detect, investigate, and remediate a case. ⚠️ Now Assist
- The solution should automatically assess and assign an investigation effort level to each compliance case by analyzing associated action tasks, work notes, and the number of attachments. ⚠️ Now Assist
- The solution should allow compliance analysts to review, edit, and save AI-generated summaries directly to the case record — ensuring human-in-the-loop validation. ⚠️ Now Assist
- The solution should provide an Anonymous Report Center accessible from the Employee Center, automatically signing users out of their session before submission.
- The solution should generate a downloadable report containing a unique report key and report number upon anonymous submission.
- The solution should provide a secure, two-way anonymous communication channel between the reporter and the compliance analyst.
- The solution should route anonymously submitted compliance cases directly into the compliance workspace, auto-populating all relevant case fields from the submission form.
- The solution should support the creation of assessment templates that can be tailored to regulatory or business needs and the ability to map specific templates to respective use types.
- The solution must organize cases into subtypes for improved analysis, prioritization, and action.
- The solution must categorize cases into subtypes to help compliance teams analyze subtype distribution and proportion more effectively.
- The solution must identify areas of concern for further action based on case subtype analysis.
- The solution must provide a new landing page for compliance case analysts, offering visual clarity on current metrics and trends.
- The solution must ensure organizations have access to information in a familiar format to facilitate better decision-making.
- The solution must streamline communication and enhance collaboration among distributed risk and compliance teams working on compliance cases and requests.
- The solution must identify subject matter experts to assist and collaborate in discussions.
- The solution must allow managers to access multiple discussions simultaneously using the docked windows feature.
- The solution should feature the capability to raise/generate compliance cases by employees/first line and from automated alerts/actions from various enterprise systems (ITSM, HR, CS, etc.).
- The solution should feature the capability to review, and disposition submitted compliance cases.
- The solution should offer the capability to discern net effect on compliance posture of the enterprise from valid compliance cases.
- The solution should provide the means to drive remedial actions following investigations of compliance cases and ensure non-compliant situations are remediated.
- The solution should allow for one-click PDF generation for ease of reporting on specific cases.
- The solution should allow for email generation from the platform to communicate to regulators, stakeholders, and external parties.

---

## Continuous Authorization and Monitoring (CAM) ⚠️ Federal/Public Sector

> **SKU Gate:** CAM is a federal/public sector specific capability supporting FedRAMP, NIST RMF, and ATO processes. This is NOT a standard IRM Pro feature for commercial customers. If this section appears in a commercial customer RFP, it may have been included from a template — confirm whether CAM is actually in scope before rating. If the prospect is a federal agency or federal contractor, verify CAM license separately.

- The solution should support configurable workflow frameworks, allowing admins to add, remove, or rename steps and run multiple parallel workflows (e.g., NIST RMF and FedRAMP simultaneously) through configuration rather than customization.
- The solution should enable request control tailoring, allowing authorized users to make delta changes to an approved package's control set without resetting the full authorization lifecycle.
- The solution should support inheritance from multiple providers within a single control instance.
- The solution should support OSCAL Assessment Plan (AP) import and export.
- The solution should support OSCAL POAM (Plan of Action & Milestones) import and export.
- The solution should offer a hierarchical control view within packages and engagements, enabling bulk inline editing.
- The solution should automate boundary operational status updates.
- The solution should support boundary hierarchy, allowing parent-child relationships between boundaries.
- The solution should provide a recall and reassign capability within the Control Tailoring request workflow.
- The solution should include a configurable OSCAL import with automated user and group mapping.
- The solution must allow direct initiation of evidence request tasks with the ability to add contextual details.
- The solution should provide multi-dimensional overlays that allow addition, subtraction, and custom actions (override/skip).
- The solution should offer a step-by-step playbook that guides users through the OSCAL package import process.
- The solution should provide a "next engagement date" field that is auto populated after related control tests are completed.
- The solution should provide complete authority-to-operate (ATO) reporting support.
- The solution must enable users to visualize the status of boundaries, packages, and tasks.
- The solution must offer configurable widgets, allowing users to tailor their view to their specific needs.
- The solution must provide built-in support for NIST's Open Security Control Assessment Language (OSCAL), including the import and export of the catalog model and SSP.
- The solution must improve the efficiency, accuracy, and consistency of security control assessments using standardized, machine-readable data formats.
- The solution must support SSP, profile, and catalog models.
- The solution must provide additional ATO generation in Word format for SSP, SAR, and POA&M.

---

## Continuous Controls and Risk Monitoring ✅ IRM Pro (unless flagged)

- The solution should provide real-time, native monitoring of Key Risk Indicators (KRIs), Key Control Indicators (KCIs), and Key Performance Indicators (KPIs).
- The solution should be able to natively monitor KRIs, KPIs, and KCIs within the platform on any type of data, on any type of process or asset.
- The solution should be able to integrate external data stores and technologies for continuously monitoring KCIs, KRIs, and KPIs outside the platform at scale. ⚠️ Confirm — external data integration requires configuration and potentially MID server
- The solution should be able to schedule evidence collection for compliance activities through assignment of tasks.
- The solution must be able to define the sample size of testing as a quantitative number or percentage of control transactions.
- The solution should be able to schedule evidence collection for compliance activities through automated continuous monitoring.
- The solution should be able to continuously monitor risks through scheduled evidence collection, either manually or automatically.
- The solution should be able to trend KCI, KPI, and KRI data over time with the native reporting engine.

---

## Audit Management ✅ IRM Pro (unless flagged)

- The solution must allow assessors to directly add context to evidence requests and send them to respondents in a single step, streamlining the evidence collection process.
- The solution must enable testers and auditors to define, execute, and track individual testing procedures for each control during control evaluations so that failures can be pinpointed faster and traced back to root causes.
- The solution must provide prebuilt content aligned with FFIEC and NYDFS standards, including authority documents, citations, and control objectives. ⚠️ UCF license required for prebuilt FFIEC/NYDFS content
- The solution should offer a lightweight Audit Engagement app for IT asset management (ITAM) users enabling evidence requests tied to asset records without a full IRM/Audit license.
- The solution should offer a configurable risk and controls matrix report that includes records like engagements, audit plans, etc. The matrix report framework should be useable with any records in any workspace.
- The solution should have flexible reporting options such as the ability to insert content from ServiceNow Reporting, view data relationships in their own tab, and the flexibility to increase the number and order of the columns.
- The solution must allow users to create a management report template using the Microsoft Word add-in.
- The solution must support compiling reports in Word for executives and management review and approval.
- The solution must enable the application of templates to multiple engagement reports.
- The solution must allow for planning, scoping, execution, and reporting on audit engagements within the system.
- The system must be able to design and generate an audit checklist.
- The solution must pull in associated risk and compliance data needed to complete an audit.
- The solution must be able to define test plans associated to control to define testing procedures for the auditors.
- The solution must have an evidence request process facilitated through workflow.
- The solution must allow reuse of all control test evidence and risk assessments from an audit context view.
- The solution must be able to define resources based on skillset and availability.
- The solution must involve project management functionality to track the audit and ensure it is delivered on time and within budget.
- The solution must be able to generate an audit report as needed.
- The solution must allow for formal approvals for the audit plan, evidence collection, and completion of audit fieldwork.
- The solution must come with OOB reports and dashboards for audit management and real-time status of audit outcomes.
- The solution should include native capabilities for workpaper management through an integration to OneDrive or SharePoint. ⚠️ Confirm — SharePoint/OneDrive integration for workpapers requires configuration

---

## Platform ✅ IRM Pro

- The solution must have a flexible data model that is capable of being changed without code change or customization.
- The solution must have one user interface, one code base, and one data model for all out-of-box and custom applications.
- The solution must have in-platform reporting and analytics capabilities that do not require third-party reporting tools.
- The solution must provide multiple configuration options — including no code, low code, and pro code — to help implement a solution to meet unique business needs.
- The solution must allow the administrator to apply configuration changes with zero downtime.
- The solution must provide the ability to provide a chatting feature which allows users to easily access GRC related work through an intelligent assistant that responds to requests through an intuitive portal.
- The solution must provide a means of engagement with various ServiceNow solutions through an interactive mobile application.

---

## Cloud Architecture ✅ IRM Pro

- The solution must provide high availability with warm standby and automated failover capability.
- The solution must provide automated horizontal scalability.

---

## Product Security ✅ IRM Pro

- If the solution is cloud-based, the vendor must own and operate the private cloud.
- The solution must not require VPN or special firewall holes required to access the service.
- The solution must be able to encrypt data in transit using TLS 1.2.
- The solution must be able to encrypt text fields and attachments.
- The solution must have ISO 27001 certification and SSAE 16 SOC 2 Type 2 attestation.
- The solution must secure our data in your data centers.
- The solution must support user access security: SSO or other IAM.
- The solution must have role-based access control and access control list configurability to define data access. Platform administrators should not have full view access rights to all data.

---

## Integration Support ✅ IRM Pro

- The solution must allow integration through Web Services (REST/SOAP), email, file (CSV, XLS, XML), LDAP, ODBC/JDBC, PowerShell, SSH, and Java.
- The solution must demonstrate a strong extensibility to other leading tools across the enterprise: HR, CSM, IT, and others.

---

## End-User Experience and Administration ✅ IRM Pro

- The solution must not require client software or browser plugins.
- The solution must be device agnostic (provide full application access from any device type, including laptop/desktop, smart phone/tablet, and native apps for iOS and Android).
- The solution must have a survey function that leverages a modern, responsive, and mobile-friendly design.
- The solution must provide a Kanban-style board for managing tasks.
- The solution must display the presence of users for collaboration and workload management.
- The solution must be configurable by trained customer personnel. Configuration must have no impact on upgradability to new versions.
- The solution must have native social IT and collaboration features, including feeds, activity streams, and chat.
- The solution must have the ability to install applications from a third party via API or other methods.
- The solution must include a form designer for forms, questionnaires, and assessments.
- The solution must have the ability for non-technical users to build intuitive mobile apps for business users without any coding skills.
- The solution should have persona-based experience tailored to the user logged in at that time. The experiences should span across the product suite to maintain consistency when working in the solution.

---

## Maintenance and Support ✅ IRM Pro

- The solution must allow planned maintenance with zero to minimal downtime.
- The solution must allow feature release upgrades with zero to minimal downtime.
- Upgrades and updates must be included in the cost of the solution.
- You must provide self-service options for automated instance management, including availability information.

---

## Vendor ✅ (Open-ended — narrative responses required)

> These questions require written narrative responses, not capability ratings. Prepare responses separately — these are not platform capability questions.

- Explain your company's purpose and vision.
- Provide examples of innovation that differentiates your customer-focused approach.
- Must have a demonstrated ecosystem of innovation that includes user meetings, an active user community, an active partner community, and other programs that allow us to solve technical and business problems.
- Must demonstrate a robust eco-system of partner-developed applications.

---

## Missing Seed Docs — Obtain from SSC

The following product areas have separate RFP seeding documents available in the Sales Success Center. Obtain and add as companion reference files when those SKUs are in scope:

| Product Area | SSC Document |
|---|---|
| Third-Party Risk Management | TPRM RFP Seeding Doc |
| Privacy Management | Privacy Mgmt RFP Seeding Doc |
| BCM / DORA / Operational Resilience | BCM/DORA/OR RFP Seeding Doc |
| Common Core / GRC Metrics / SAE | Common Core RFP Seeding Doc |
