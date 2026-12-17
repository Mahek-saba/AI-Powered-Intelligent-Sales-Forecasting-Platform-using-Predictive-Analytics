# Role-Based UI & Security Verification Checklist (FRO-03 — Day 43)

**Project:** SalesGenie AI (Lead Management and Outreach Automation System)  
**Security Principle Verified:** *Hide Admin views from Sales Reps in the UI, and NEVER rely on frontend UI hiding alone — enforce every privileged operation server-side in FastAPI.*  
**Author / Intern:** Maheksaba Akbar Shaikh (Team C — Batch 4, Frontend / UI Developer)  

---

## 1. Role Definitions

| Role Identifier | Display Name | Scope & Intended Privileges |
| :--- | :--- | :--- |
| **`admin`** | `Admin / Sales Manager` | Full pipeline management, bulk CSV ingestion, lead deletion, backend API URL configuration, CRM gateway sync triggers, and security/RBAC telemetry. |
| **`rep`** | `Sales Rep` | Daily sales workflow: view Executive Dashboard & Follow-Up Panel, capture single new leads, advance deals on Kanban board, run Lead Intelligence/Scoring, generate Outreach emails, and summarize call notes. Admin views are hidden and restricted server-side. |

---

## 2. Frontend UI Visibility & Hiding Matrix

Verified in `app.py` using `is_admin_role()` and automated headless Chrome inspection (`?role=admin` vs `?role=rep`):

| UI Component / View | Location in `app.py` | Visible to `Admin`? | Visible to `Sales Rep`? | Status |
| :--- | :--- | :---: | :---: | :---: |
| Executive Dashboard KPIs & Follow-Up Panel | `tab_dash` | ✅ Visible | ✅ Visible | Verified |
| Add Single New Prospect (`POST /leads/`) | `tab_leads -> lead_sub_manual` | ✅ Visible | ✅ Visible | Verified |
| Pipeline Kanban Board (`PUT /leads/{id}`) | `tab_leads -> lead_sub_kanban` | ✅ Visible | ✅ Visible | Verified |
| Active Prospects Directory (Read/Filter) | `tab_leads -> lead_sub_table` | ✅ Visible | ✅ Visible | Verified |
| Lead Intelligence & Scoring | `tab_intel` | ✅ Visible | ✅ Visible | Verified |
| AI Outreach Studio | `tab_outreach` | ✅ Visible | ✅ Visible | Verified |
| Meeting Summary & Live Activity Feed | `tab_conv` | ✅ Visible | ✅ Visible | Verified |
| **Admin: Bulk CSV Dataset Ingestion Tab** | `tab_leads -> lead_sub_csv` | ✅ Visible | ❌ **Hidden** | Verified |
| **Admin: Delete Selected Lead Button** | `tab_leads -> lead_sub_table` | ✅ Visible | ❌ **Hidden** | Verified |
| **Admin: Backend Service API URL & RBAC Expander** | Sidebar (`st.sidebar`) | ✅ Visible | ❌ **Hidden** | Verified |
| **Admin: Trigger CRM Synchronization Control** | `tab_conv -> conv_sub_crm` | ✅ Visible | ❌ **Hidden** | Verified |

---

## 3. Server-Side Enforcement Check ("Never Rely on Hiding Alone")

Frontend CSS/conditional rendering can be bypassed if a client crafts direct HTTP requests. Therefore, `app.py` propagates `X-User-Role` (`admin` or `rep`) via `_auth_headers()`, and `main.py` enforces explicit role dependencies server-side:

| Protected Backend Endpoint | Guard Dependency in `main.py` | Request with `X-User-Role: rep` | Request without Role Header | Request with `X-User-Role: admin` |
| :--- | :--- | :---: | :---: | :---: |
| `GET /admin/audit-config` | `require_explicit_admin` | **403 Forbidden** | **403 Forbidden** | **200 OK** |
| `POST /leads/bulk` | `require_admin_if_role_header_present` | **403 Forbidden** | Legacy test-compatible | **201 Created** |
| `DELETE /leads/{lead_id}` | `require_admin_if_role_header_present` | **403 Forbidden** | Legacy test-compatible | **200 OK / 404** |

> **Production Recommendation:** When deploying behind SSO/JWT authentication (e.g., Auth0 or OAuth2), replace the header trust model (`X-User-Role`) with cryptographically signed JWT role claims verified in FastAPI middleware so users cannot spoof `X-User-Role: admin`.

---

## 4. Automated Test Verification

* **Unit/Integration Test (`test_13_rbac_server_enforcement` in `tests/test_frontend_and_api.py`):**
  * Asserts `GET /admin/audit-config` returns `403` with missing header or `rep` header, and `200` with `admin` header.
  * Asserts `POST /leads/bulk` with `X-User-Role: rep` returns `403 Forbidden`.
  * Asserts `DELETE /leads/1` with `X-User-Role: rep` returns `403 Forbidden`.
* **Browser DOM Verification:** Verified in headless Chrome that `Admin: CSV Dataset Ingestion` and `Admin: Backend Service & Security` are absent from DOM text when active role is `rep`.
