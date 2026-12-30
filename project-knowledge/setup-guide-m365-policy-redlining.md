# M365 Policy Redlining Setup Guide
## ServiceNow IRM — Compliance Workspace
**Release:** Australia | **Last Validated:** May 2026

---

## Overview

Policy redlining enables collaborative policy authoring in Compliance Workspace using Microsoft OneDrive or SharePoint as the document backend. Policy owners, contributors, reviewers, and approvers can co-edit Word documents in real time, with version history maintained in ServiceNow.

> **Important:** Policy redlining is only available in Compliance Workspace — not in the ServiceNow AI Platform interface.

---

## Prerequisites

### ServiceNow SKU Requirements
- **IRM Pro** (includes Policy & Compliance Management with Compliance Workspace)
- **Integration Hub** entitlement — **required and NOT included in IRM Pro or Compliance Workspace**. You must have Automation Engine or Integration Hub Pro/Enterprise. Confirm this before starting — without it, spoke calls will fail at runtime even if everything else is configured correctly.

### Spokes Required
Install both from the ServiceNow Store before starting:

| Spoke | Minimum Version |
|---|---|
| Microsoft OneDrive Spoke | 2.1.1 |
| Microsoft OneDrive Spoke for Document Service Framework | 1.0.5 |

Verify installation: **All → Flow Designer** → confirm OneDrive actions appear in the spoke library.

### Microsoft 365 Tenant Requirements
You need an M365 tenant with **SharePoint Online** included. Options:

| Option | Cost | Notes |
|---|---|---|
| ServiceNow corporate M365 (IT-granted app registration rights) | Free | Best option — file an IT ticket requesting the **Application Developer** role in Entra ID |
| M365 Developer Program sandbox (E5) | Free | 90-day renewable; good for demo use. See setup note below |
| M365 Business Basic | ~$6/month | Permanent; recommended for long-term demo stability |

> **M365 Developer Program sandbox note:** Membership alone is not enough. You must provision the **E5 sandbox** at `developer.microsoft.com/en-us/microsoft-365/profile`. The sandbox tenant domain will be `{yourname}.onmicrosoft.com`. The tenant display name may default to an organization name that looks unexpected (e.g. a company name) — this is normal and does not affect functionality.

---

## Phase 1 — Azure App Registration (Outside ServiceNow)

Log into `portal.azure.com` with your **M365 tenant admin account** (e.g. `admin@{yourtenant}.onmicrosoft.com`) — not your ServiceNow work account. Verify you are in the correct tenant by checking the tenant name and domain in the top right before proceeding.

### Step 1.1 — Register the App
1. **Microsoft Entra ID → App registrations → New registration**
2. Name: `ServiceNow Policy Redlining` (or similar)
3. Supported account types: **Single tenant** (your organization only)
4. Leave Redirect URI blank → **Register**
5. **Copy and save immediately:**
   - **Application (Client) ID** ← goes into ServiceNow Client ID field
   - **Directory (Tenant) ID** ← goes into ServiceNow Auth/Token URLs

### Step 1.2 — Add a Client Secret
1. App → **Certificates & secrets → New client secret**
2. Set description and a long expiry (1-2 years recommended for demo stability)
3. **Copy the secret Value immediately** — it is only shown once

> ⚠️ **Common mistake:** Azure shows both a **Secret ID** (a GUID) and a **Value** (a long string). The **Value** is what goes into ServiceNow. The Secret ID is for Azure internal use only.

### Step 1.3 — Add the Redirect URI
1. App → **Authentication → Add a platform → Web**
2. Redirect URI: `https://{your-instance}.service-now.com/oauth_redirect.do`
3. Check both **Access tokens** and **ID tokens**
4. **Configure**

### Step 1.4 — Add API Permissions
1. App → **API permissions → Add a permission → Microsoft Graph → Delegated permissions**
2. Add all of the following:

| Permission | Purpose |
|---|---|
| `openid` | Authentication |
| `profile` | User identity for redlining |
| `Files.ReadWrite` | Create/edit policy documents |
| `offline_access` | Token refresh without re-auth |
| `User.Read` | User profile access |

3. Click **Grant admin consent for [tenant name]**
4. Confirm all permissions show a green **Granted** checkmark

> ✅ **Verification:** All permissions show green checkmarks with "Granted for [tenant]"

---

## Phase 2 — ServiceNow Spoke Installation

1. **All → System Applications → All Available Applications → All**
2. Search for and install both required spokes (see Prerequisites above)
3. Verify: **All → Flow Designer** → confirm OneDrive actions appear in spoke library

---

## Phase 3 — OAuth Application Registry Configuration

### Step 3.1 — Find the Correct Registry Record

> ⚠️ **Critical:** The OneDrive spoke creates multiple Application Registry records on install. You must identify and edit the correct one — editing the wrong record is the most common cause of authentication failures.

1. **All → System OAuth → Application Registry**
2. Filter for records with names containing `OneDrive Spoke Auth`
3. Identify the record being used by the Connection & Credential Alias:
   - **All → Connections & Credentials → Connection & Credential Aliases**
   - Open `OneDrive (id-sn_onedrive_spoke.OneDrive)`
   - Note which OAuth Entity it references

### Step 3.2 — Update the Correct Registry Record

Update these fields with your Azure values:

| Field | Value |
|---|---|
| **Client ID** | Your Application (Client) ID from Azure Step 1.1 |
| **Client Secret** | Your secret Value from Azure Step 1.2 |
| **Authorization URL** | `https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/authorize` |
| **Token URL** | `https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token` |
| **Refresh Token URL** | `https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token` |

> ⚠️ **All three URL fields must use your specific Tenant ID.** Any field left with `/common/` will cause `AADSTS50194` errors. The spoke installs with `/common/` as the default — replace it everywhere.

### Step 3.3 — Verify OAuth Entity Scopes

On the Application Registry record → **OAuth Entity Scopes** related list. Confirm these scopes are present (add any missing ones by navigating directly to `oauth2_entity_scope.list`):

- `openid`
- `profile`
- `Files.ReadWrite.All`
- `offline_access`
- `User.Read`
- `Sites.ReadWrite.All`

> ✅ **Verification:** All scopes listed, URLs contain tenant-specific GUID (not `/common/`)

---

## Phase 4 — OneDrive User Provisioning (Critical — Read Carefully)

OneDrive for Business requires each user account to be provisioned before API calls will work. A valid token and correct permissions will still fail with a permission error if the user's OneDrive has not been initialized.

### Step 4.1 — Confirm User Has an E5 License
1. `admin.microsoft.com → Users → Active users`
2. Open the user account → **Licenses and apps** tab
3. Confirm **Microsoft 365 E5 Developer** (or equivalent) is assigned with SharePoint enabled

> ⚠️ **Do not use the global admin account for the OAuth token.** The global admin account in M365 Developer sandbox tenants frequently fails OneDrive provisioning. Use a regular licensed user instead.

### Step 4.2 — Install the Users Sample Data Pack (Developer Sandbox Only)
If using the M365 Developer Program sandbox:
1. Go to `developer.microsoft.com/en-us/microsoft-365/profile`
2. Under Sample data packs, click **Users** → install
3. This creates 16 pre-licensed sample users (e.g. `AlexW@{yourtenant}.onmicrosoft.com`)

### Step 4.3 — Initialize OneDrive via Browser (Required)
API calls alone cannot trigger OneDrive provisioning. The user must sign in via browser first:

1. Open a **private/incognito browser window**
2. Go to `https://office.com`
3. Sign in as the user who will own the OAuth token (e.g. `AlexW@{yourtenant}.onmicrosoft.com`)
4. Click **OneDrive** from the app launcher waffle menu
5. Complete any first-run setup screens
6. Confirm the OneDrive file browser loads

### Step 4.4 — Verify via Graph Explorer
1. `developer.microsoft.com/en-us/graph/graph-explorer`
2. Sign in as the same user
3. Run: `GET https://graph.microsoft.com/v1.0/me/drive`
4. Confirm response returns a drive object with `id`, `driveType`, and `webUrl`

> ✅ **Verification:** Graph Explorer returns a full drive object — no errors

---

## Phase 5 — Generate the OAuth Token

1. **All → Connections & Credentials → Connection & Credential Aliases**
2. Open **`OneDrive (id-sn_onedrive_spoke.OneDrive)`**
3. In the **Connections** related list, delete any existing connection records
4. Click **New** to create a fresh connection
5. When the OAuth popup appears, sign in as the provisioned user (e.g. `AlexW@{yourtenant}.onmicrosoft.com`)
6. Authorize the app when prompted

### Verify via Flow Designer
1. **All → Flow Designer → New → Action**
2. Add a step → search `OneDrive` → select **Create Folder**
3. Set **Folder Name** = `Test Folder`, **Parent Item ID** = `root`, **Source** = `root`
4. **Test → Run Test**
5. Confirm:
   - **Status** = `Success`
   - **Folder ID** = a GUID
   - **Web URL** = a live OneDrive URL

> ✅ **Verification:** All three output values populated with no errors

---

## Phase 6 — GRC System Properties

1. **All → Policy and Compliance → Administration → GRC Properties**
2. **"Select a file sharing service to host documents and attachments"** → set to `OneDrive`
3. **"Default folder path where documents and attachments will be located"** → set to `ServiceNow_Policy_Docs` (or preferred folder name)
4. **Save**

> ✅ **Verification:** Properties save without error

---

## Phase 7 — Role Assignment

Every user who participates in the redlining demo (owner, reviewer, approver) needs these roles:

| Role | Purpose |
|---|---|
| `mp_document_user` | Create/update/delete policy redlining document records |
| `sn_compliance.user` | General compliance workspace access |
| `sn_compliance_ws.corporate_compliance_analyst` | Policy authoring in Compliance Workspace |

For dynamic approval: approvers also need `mp_document_user` + `sn_grc.business_user`

**All → User Administration → Users** → open each demo persona user → **Roles** tab → add all roles.

> ✅ **Verification:** Log in as the policy owner user → navigate to Compliance Workspace → open a policy → confirm **"Enable document editing"** button is visible in the Policy text related list

---

## Phase 8 — Demo Data Prep

1. **All → Policy and Compliance → Compliance Workspace**
2. **List icon → Compliance library → My policies**
3. Open or create a policy in **Draft** state with your demo user as **Owner**
4. Open the **Policy text** related list
5. Click **Enable document editing → Create new document**
6. Complete the OneDrive OAuth popup if prompted
7. Confirm the Word document link appears in the policy record
8. Click the link — confirm it opens in Word Online
9. Make an edit, return to ServiceNow, click **Update** — confirm the change syncs back

> ✅ **Final verification:** Document round-trip is working end to end

---

## Demo Flow

| Step | Action | Who |
|---|---|---|
| 1 | Open draft policy in Compliance Workspace | Policy Owner |
| 2 | Enable document editing → Create new document | Policy Owner |
| 3 | Word opens in browser via OneDrive | Policy Owner |
| 4 | Collaborators edit simultaneously | Contributors |
| 5 | Request Review | Policy Owner |
| 6 | Reviewer gets task in My Pending Tasks | Reviewer |
| 7 | Reviewer redlines in Word, submits review | Reviewer |
| 8 | Complete Publishing Checklist | Policy Owner |
| 9 | Request Approval → Awaiting Approval → Published | Approver |

---

## Pre-Demo Day Checklist

- [ ] Open draft policy → confirm OneDrive doc link is still live
- [ ] Click doc link → confirms it opens in Word Online
- [ ] Make a small edit → confirm it syncs back via the **Update** link
- [ ] Run through **Request Review** flow to confirm no errors
- [ ] Run Flow Designer **Create Folder** test to confirm OAuth token is still valid
- [ ] If token expired: delete the connection record, recreate it, re-authorize as your M365 service account

---

## Troubleshooting Reference

| Error | Cause | Fix |
|---|---|---|
| `AADSTS700016: Application not found in directory` | Wrong tenant in Auth URL, or wrong Client ID in Application Registry | Verify Client ID matches Azure app; verify all URL fields use tenant-specific GUID not `/common/` |
| `AADSTS50194: Not configured as multi-tenant` | Auth/Token URL still has `/common/` | Replace `/common/` with your Tenant ID in all three URL fields |
| `Invalid username or password/token` | OAuth token not yet generated | Complete the Connection & Credential Alias OAuth flow |
| `Tenant does not have a SPO license` | M365 account doesn't include SharePoint Online | Use an M365 plan that includes SharePoint Online |
| `Does not have enough permission` | OneDrive not provisioned for the user | Initialize OneDrive via browser login first; use a regular user account not the global admin |
| `provisioningNotAllowed` | User has no M365 license assigned | Assign E5 license in admin.microsoft.com |
| `itemNotFound` on `/me/drive` | OneDrive not yet initialized | Sign into OneDrive via browser as that user; retry Graph query after |
| OAuth popup blank or redirect error | Wrong record being edited in Application Registry | Identify which record the Connection Alias actually uses; edit that specific record |

---

## Configuration Reference Template

Fill this in during setup and keep it with your instance notes:

| Item | Your Value |
|---|---|
| M365 Tenant Domain | `{yourtenant}.onmicrosoft.com` |
| Directory (Tenant) ID | _(from Azure Entra ID → Overview)_ |
| Azure App Name | ServiceNow Policy Redlining |
| Azure App Client ID | _(from Azure App registration → Overview)_ |
| OAuth Service Account | _(regular licensed user, not global admin)_ |
| OneDrive Folder Path | `ServiceNow_Policy_Docs` |
| ServiceNow OAuth Record Name | _(identify via Connection Alias → OAuth Entity reference)_ |
| Redirect URI | `https://{your-instance}.service-now.com/oauth_redirect.do` |
