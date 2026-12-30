# Rating Edge Cases — IRM RFP

These are questions that are frequently misrated — either inflated to OOTB when configuration is required, or understated when the capability actually ships enabled. Use this file when a question is ambiguous.

---

## Frequently Over-Rated (OOTB → Should Be Config or Custom)

**"Does the platform support real-time risk score updates when a new finding is submitted?"**
→ Risk scores recalculate based on workflow triggers and scheduled jobs, not instantaneously on every write. If the question says "real-time" or "immediately," rate Config unless you can confirm the specific trigger behavior in the current release.

**"Does the platform integrate natively with [specific system]?"**
→ "Native integration" in ServiceNow means a supported connector exists in the ServiceNow Store or ships with the product. Always verify. Ariba, SAP, Veeva, Workday, and most ERP/clinical systems are Config or Customization/Integration — they are not native OOTB connections. ServiceNow ITSM integrations (CMDB, Incident, Change) are native.

**"Can the platform send automated notifications when a vendor's risk score changes?"**
→ Only when a risk intelligence provider feed is connected and configured. Without an external provider, this is not automated. Rate: Supported with Configuration (requires provider setup) or Supported with Customization/Integration (if provider requires custom connector).

**"Does the platform support custom reporting and dashboards?"**
→ Platform Analytics supports configurable dashboards, but building custom dashboards requires admin configuration. Rate Config, not OOTB, unless the question asks whether reporting capability exists at all.

**"Can the platform generate a board-ready risk report?"**
→ This is Config. The platform provides report and dashboard components, but assembling a board-ready report requires configuration of indicators, layout, and export format.

**"Does the platform support document generation (e.g., audit reports, policy documents)?"**
→ Document generation (producing a formatted Word or PDF output) requires configuration of a document template. Rate Config. The capability exists but is not pre-built for every use case.

**"Does the platform support 21 CFR Part 11 compliance?"**
→ ServiceNow offers a validated configuration offering (VCO) for Life Sciences customers. This is not OOTB — it requires the VCO engagement and specific platform configuration. Rate Config and flag for verification with Life Sciences specialist. Do not simply rate OOTB.

---

## Frequently Under-Rated (Config → Is Actually OOTB)

**"Does the platform provide a risk register?"**
→ The Risk Register is an OOTB view in the Risk Management workspace. No configuration required to view and manage risks. Rate OOTB.

**"Does the platform support workflow-based issue remediation?"**
→ Issue and remediation task workflows ship enabled in Policy & Compliance and Audit Management. Rate OOTB.

**"Does the platform support multiple languages?"**
→ ServiceNow ships with multilingual support (i18n). Language packs are available for major languages. Rate OOTB with a note that specific languages depend on available language packs.

**"Does the platform support mobile access?"**
→ ServiceNow has native mobile apps for iOS and Android. IRM modules are accessible via mobile. Rate OOTB — but note that mobile experience is optimized for specific workflows and may not surface all desktop views.

**"Does the platform support role-based access to sensitive risk data?"**
→ RBAC ships enabled. Rate OOTB.

---

## Questions That Require Clarification Before Rating

**"Does the platform support AI-powered risk assessment?"**
→ Ambiguous. Could mean: (a) Now Assist for IRM (add-on required), (b) AI-assisted assessment scoring (SAE capability — IRM Pro), or (c) AI Control Tower model risk assessment (separate SKU). Ask the prospect what they mean before rating.

**"Can the platform support our existing assessment questionnaire templates?"**
→ Depends on format. SAE supports custom questionnaire templates configurable in the platform — this is Config. If they mean importing a Word/Excel questionnaire as-is without reformatting, that is not supported and needs honest framing.

**"Does the platform support continuous monitoring?"**
→ Ambiguous. If they mean automated external risk intelligence feeds → requires external provider + Config. If they mean ongoing internal control monitoring via indicators and scheduled assessments → OOTB. Clarify before rating.

**"Does the platform provide a vendor portal?"**
→ Only with TPRM SKU. If TPRM is confirmed, rate OOTB. If TPRM is not confirmed, this is Out of Scope (SKU). Do not rate as "Not Supported" — it is supported, just not in the confirmed scope.

**"Does the platform support GxP / validated system requirements?"**
→ Requires Life Sciences VCO engagement — see 21 CFR Part 11 note above. Flag for verification before responding.

---

## SKU Confusion Patterns

These questions sound like IRM Pro capabilities but actually require separate SKUs:

| Question sounds like... | Actually requires... |
|---|---|
| "Monitor our vendors' security posture" | TPRM + external risk intelligence provider |
| "Manage our AI model inventory" | AI Control Tower SKU |
| "Track operational losses" | IRM Enterprise (Risk Events) |
| "Manage business continuity plans" | BCM add-on |
| "Maintain records of processing activity" | Privacy Management add-on |
| "Send questionnaires to our suppliers" | TPRM SKU (Engagement Portal) |
| "Score our vendors on inherent risk" | TPRM SKU |

When these questions appear and the SKU is not confirmed in scope:
- Do NOT rate as OOTB or Config
- Rate as "Out of Scope — requires [SKU name]" or flag in a separate section
- Offer to include the capability summary for the SKU separately if there's a path to adding it
