# SalesGenie AI — End-User Guide (FRO-06 — Day 48)

**Platform:** Lead Management and Outreach Automation System (SalesGenie AI)  
**Prepared By:** Maheksaba Akbar Shaikh — Frontend / UI Developer (Team C, Batch 4)  

---

## 1. Getting Started & Launching the Application

1. Open a terminal inside the project directory and activate your Python virtual environment (if using one).
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Launch both the FastAPI backend (`http://localhost:8000`) and Streamlit frontend (`http://localhost:8501`) together:
   ```bash
   python run_all.py
   ```
4. Open **`http://localhost:8501`** in your web browser.

---

## 2. Sidebar Controls: Role, Appearance & Active Prospect

On the left sidebar, you have quick access to workspace controls:

* **Workspace Role (`🛡️ Admin / Sales Manager` vs `👤 Sales Rep`):**
  * **Admin / Sales Manager:** Full access including Bulk CSV Import, Lead Deletion, CRM Sync Gateway controls, and Backend Service configuration.
  * **Sales Rep:** Focused sales view hiding Admin-only configuration tabs and bulk/delete controls (also enforced server-side via `X-User-Role`).
* **Appearance & Theme:**
  * Switch seamlessly between **`🌙 Dark Mode`** and **`☀️ Light Mode`**, plus choose from 4 accent palettes (`Cyber Indigo`, `Emerald Luxe`, `Cosmic Violet`, `Oceanic Sapphire`).
* **Active Prospect Target:**
  * Select any company from the dropdown to bind it across Intelligence, Outreach, and Conversation tabs, and click **`🔄 Refresh Prospect Directory`** whenever you want to clear cache and reload fresh backend data.

![Sales Rep Role-Restricted View](screenshots/sales_rep_rbac_view.png)  
*Figure 1: Sales Rep Role view showing Admin tabs (`Admin: CSV Dataset Ingestion` & Backend configuration) safely hidden.*

---

## 3. Leads Management & Pipeline Kanban Board

Navigate to the **`📋 Leads Management`** tab to manage your sales pipeline:

1. **➕ Add New Prospect:** Enter company details, contact name, business email, industry, size, funding stage, and strategic pain point, then click **Save Prospect to Database**.
2. **🗂️ Pipeline Kanban:** View leads grouped across four pipeline columns (**New**, **Contacted**, **Qualified**, **Proposal Sent**). Click **`Move → Next Stage`** under any card to update its status immediately in the backend database (`PUT /leads/{id}`).
3. **📑 Active Prospects Directory:** Search by company/contact name, filter by industry or funding stage, and select a target prospect. *(Admins also see a delete option here.)*
4. **📂 Admin: CSV Dataset Ingestion *(Admin Only)*:** Download the CSV template, upload bulk prospect spreadsheets, preview parsed rows, and click **Bulk Ingest Valid Records**.

![Pipeline Kanban Board](screenshots/kanban_board_dark.png)  
*Figure 2: Sales Pipeline Kanban Board displaying deal stage counts and one-click stage advancement.*

---

## 4. Lead Intelligence & Qualification Scoring

Navigate to **`🧠 Lead Intelligence & Scoring`**:

1. Verify the target lead selected at the top dropdown.
2. Click **`⭐ Compute Qualification Score (0-100)`** to classify the lead into **Very Hot (90+)**, **Hot (70–89)**, **Warm (50–69)**, or **Cold (<50)** with conversion probability and rationale.
3. Click **`🔍 Generate AI Company Profile Analysis`** to view stated business needs, high-value opportunities, and market trends.

---

## 5. Outreach Studio & AI Email Generator

Navigate to **`✉️ Outreach Studio`**:

1. Review the **Strategic Angle**, **Recommended Follow-Up Window**, and **Personalization Highlights** cards generated from the prospect's score and profile.
2. Select a Tone (`Professional`, `Friendly`, or `Urgent`) and click **`✨ Generate Personalized Email`**.
3. Edit the generated **Subject Line** and **Message Body** inside the studio editor, copy the markdown draft, or click **`📤 Dispatch to Prospect`** *(checks backend SMTP availability truthfully)*.

---

## 6. Conversations, Meeting Summary, CRM Sync & Activity Feed

Navigate to **`💬 Conversations & Intel`** to access four productivity panels:

* **🎙️ Call Notes & AI Summary:** Paste call notes (or click **Load Sample Transcript**) and click **Summarize Call & Extract Action Items** to receive an Executive Summary, interactive Action Items checklist, Key Discussion Points, and Follow-Up commitment.
* **📂 Conversation Records:** Inspect stored interaction summaries and pipeline conversation coverage metrics.
* **🔄 CRM Sync Status:** View queued vs synced record telemetry and HubSpot field mapping schema. *(Admins also access the Bidirectional CRM Synchronization gateway trigger.)*
* **⚡ Recent Activity Feed:** Browse a chronological timeline of prospect onboarding, scoring runs, and meeting summaries with category filters.

---

## 7. Executive Dashboard & Priority Follow-Up Panel

Navigate to **`📊 Executive Dashboard`** for leadership metrics in both Dark and Light mode:

* **KPI Cards with Trend Badges:** Track Total Prospects, Hot Leads, Warm Leads, Cold Leads, and Conversion Rate with semantic trend badges (`↑`, `●`, `↓`).
* **Pipeline Visualizations:** View bar charts by Qualification Status and Industry Sector.
* **📅 Priority Follow-Up Panel:** Quickly see recommended next actions across top accounts alongside the **Top Ranked Prospects Leaderboard**.

![Executive Dashboard Light Mode](screenshots/dashboard_light.png)  
*Figure 3: Executive Dashboard rendered in Light Mode (`☀️ Light Mode`) with WCAG AA accessible contrast and trend badges.*

![Executive Dashboard Dark Mode](screenshots/dashboard_dark.png)  
*Figure 4: Executive Dashboard rendered in Dark Mode (`🌙 Dark Mode`) showing KPIs and pipeline charts.*

![Mobile Responsive View](screenshots/mobile_375px_dark.png)  
*Figure 5: Mobile viewport (`375px`) verifying zero horizontal overflow and responsive card stacking.*
