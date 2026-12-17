# UI Gap Audit & Issue List (FRO-01 — Day 41)

**Project:** SalesGenie AI (Lead Management and Outreach Automation System)  
**Module Scope:** Dashboard, Kanban, Follow-up Panel, Leads Management, Intelligence & Conversations  
**Author / Intern:** Maheksaba Akbar Shaikh (Team C — Batch 4, Frontend / UI Developer)  
**Audit Date:** Days 41–50 Sprint  

---

## Executive Summary

A comprehensive UI/UX, performance, security, and accessibility audit was executed across `app.py` (Streamlit frontend) prior to the final stabilization sprint. Eight concrete defects/gaps were identified across page load speed, missing pipeline Kanban & follow-up widgets, role-based access exposure, color contrast, light-mode absence, and small-viewport (`320px`) overflow. All 8 issues have been remediated and verified in Days 42–48.

---

## Identified UI Defects & Resolution Tracker

| Issue ID | Severity | Area / Module | Defect Description (Audit Finding) | Linked Task | Remediation Implemented | Status |
| :--- | :---: | :--- | :--- | :---: | :--- | :---: |
| **UI-01** | High | Global / All Tabs | `fetch_leads()`, `/health`, and `/analytics/dashboard` executed uncached synchronous HTTP calls on every Streamlit rerun; repeated `404` checks ran on unscored leads causing slow tab switches. | **FRO-02** | Added `@st.cache_data(ttl=20..45)` helpers (`cached_health_check`, `cached_fetch_leads`, `cached_dashboard_metrics`, `cached_get_endpoint`), cache invalidation on mutations via `clear_data_caches()`, and `st.spinner(...)` loading states. | ✅ Resolved |
| **UI-02** | High | Leads Management | No Pipeline Kanban board existed to visualize and advance leads across stages (`New`, `Contacted`, `Qualified`, `Proposal Sent`). | **FRO-04** | Added `🗂️ Pipeline Kanban` sub-tab inside `tab_leads` with stage columns, lead count badges, per-column empty states, and `Move ->` buttons integrated with `PUT /leads/{lead_id}`. | ✅ Resolved |
| **UI-03** | Critical | Sidebar / Admin Controls | Sidebar Backend URL configuration (`⚙️ Backend Service API`), Bulk CSV ingestion, Lead Deletion, and CRM Sync Gateway trigger were visible to all users with no RBAC role separation or backend enforcement. | **FRO-03** | Added Workspace Role switcher (`admin` vs `rep`), hid Admin tabs/controls from `Sales Rep` via `is_admin_role()`, propagated `X-User-Role` headers, and added FastAPI `HTTP 403` guards in `main.py`. | ✅ Resolved |
| **UI-04** | Medium | Executive Dashboard | Dashboard KPI cards displayed static numbers without semantic trend badges or a dedicated Priority Follow-Up Panel summarizing next actions. | **FRO-04** | Added accessible `.trend-badge-up`, `.trend-badge-neutral`, and `.trend-badge-down` badges to all 5 KPI cards and implemented `📅 Priority Follow-Up Panel` in `tab_dash`. | ✅ Resolved |
| **UI-05** | Medium | Styling & Accessibility | Muted text used `#64748B` on `#080C14` (~4.16:1 contrast, below WCAG 2.1 AA 4.5:1 threshold) and lacked keyboard `:focus-visible` outlines. | **FRO-04** | Upgraded `--text-muted` to `#94A3B8` (dark) / `#475569` (light) ensuring `> 6.8:1` contrast, darkened badge backgrounds (`#047857`, `#B45309`, `#0369A1`), and added high-contrast `3px solid` `:focus-visible` focus rings. | ✅ Resolved |
| **UI-06** | Medium | Theme Engine | `THEME_PALETTES` only modified accent highlights over dark `#080C14`; no genuine Light Mode existed for cross-theme testing. | **FRO-05** | Implemented dual `COLOR_MODES` (`🌙 Dark Mode` and `☀️ Light Mode`) with semantic CSS variables across cards, inputs, sidebar, tabs, Kanban, and timelines. | ✅ Resolved |
| **UI-07** | Low | All Modules | Empty/offline states relied on unstyled default `st.info` text and lacked consistent error/retry containers. | **FRO-04** | Added standardized `render_empty_state()` and `render_error_state()` components (`role="status"` / `role="alert"`) across Kanban, Directory, Intelligence, Conversations, Activity Feed, and Dashboard. | ✅ Resolved |
| **UI-08** | Medium | Responsive Layout | Fixed hero padding (`30px 36px`), inline 2-column CSS grids (`grid-template-columns: 1fr 1fr`), and non-wrapping tab lists caused cramping/overflow on narrow viewports (`320px`–`480px`). | **FRO-05** | Added `.sg-grid-2` stacking rule, `clamp()` responsive typography, `flex-wrap: wrap` tab lists, `overflow-x: hidden`, and `@media (max-width: 768px)` / `(max-width: 480px)` rules verified across 16 viewports. | ✅ Resolved |

---

## Verification Evidence
* All 15 automated frontend/API tests pass (`python -m unittest tests/test_frontend_and_api.py -v`).
* Live 16-viewport Light & Dark mode audit executed via headless Chrome (`docs/16_Viewport_Audit_Report.md`).
