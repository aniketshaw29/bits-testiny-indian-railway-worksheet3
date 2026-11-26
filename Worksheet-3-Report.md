# Software Testing Methodology — Laboratory Work Sheet-3
### Test Management with **Testiny** · Project: *Indian Railway*
**Department of Computer Science and Information Technology — BITS Pilani (WILP)**

---

## Fill in the details

| Sl. No | Name as appeared in Taxila | BITS ID No. |
|--------|----------------------------|-------------|
| 1 | _<< your name >>_ | _<< your BITS ID >>_ |

> ⚠️ **Every screenshot must be full screen and must show your Taxila name + BITS ID.** Screenshots without the username will not be evaluated. All work must be done inside the **Prayogshala** virtual lab.

---

## Table of Inspection Report

### Q1. Prayogshala / Virtual Lab usage screenshot *(before implementing Worksheet-3)* — **(−1 if missing)**
**Procedure:** see [`docs/01-prayogshala-access.md`](docs/01-prayogshala-access.md).

**Screenshot:**

> 📸 _Paste `screenshots/Q1_prayogshala_usage.png` here_ — Prayogshala virtual lab loaded, name + BITS ID visible.

---

### Q2. How to login to Testiny — **(1 mark)**
**Procedure:** see [`docs/02-testiny-login.md`](docs/02-testiny-login.md).

1. Inside Prayogshala, open **https://app.testiny.io**.
2. Sign in with email + password (or Google / Microsoft SSO); register + verify email if you have no account.
3. Enter/confirm your workspace and click **Sign in**.
4. The Testiny **dashboard** opens (Projects / Test Cases / Test Runs / Reports in the left sidebar).

**Screenshot:**

> 📸 _Paste `screenshots/Q2_testiny_login.png` here_ — Testiny dashboard after login, name + BITS ID visible.

---

### Q3. Creating the project **Indian Railway** in Testiny — **(1 mark)**
**Procedure:** see [`docs/03-create-project-indian-railway.md`](docs/03-create-project-indian-railway.md).

1. Sidebar → **Projects** → **+ New Project**.
2. Name = **Indian Railway**, Key = **IR**, add a description.
3. Click **Create**; the project opens.
4. Create the 10 test-suite folders used in Q5.

**Screenshot:**

> 📸 _Paste `screenshots/Q3_create_project_indian_railway.png` here_ — the Indian Railway project open, name + BITS ID visible.

---

### Q4. Identifying the UI fields — **(1 mark)**
**Procedure / write-up:** see [`docs/04-identifying-ui-fields.md`](docs/04-identifying-ui-fields.md).

**Code:** [`src/identify_ui_fields.py`](src/identify_ui_fields.py) — Selenium WebDriver script that opens the Indian Railway reservation page ([`web/railway-reservation.html`](web/railway-reservation.html)) and identifies all **24 UI fields** (tag, type, id, name, label, options) plus the four locator strategies (ID / NAME / CSS / XPath).

Run:
```bash
python -m pip install -r requirements.txt
python src/identify_ui_fields.py --headless
```
Captured output: [`src/sample_output.txt`](src/sample_output.txt).

**Screenshot:**

> 📸 _Paste `screenshots/Q4_identify_ui_fields.png` here_ — the code and/or its console output, name + BITS ID visible.

---

### Q5. Output all the test cases — **(1 mark)**
**Procedure:** see [`docs/05-output-all-test-cases.md`](docs/05-output-all-test-cases.md).

- Ready-made set: **140 test cases** in **10 suites** — tables in [`testcases/indian-railway-testcases.md`](testcases/indian-railway-testcases.md), import file [`testcases/testiny-import.csv`](testcases/testiny-import.csv).
- Import the CSV (**Test Cases → Import → CSV**) *or* add cases manually, then open the **Test Cases** grid with no folder filter to list them all.

**Screenshot:**

> 📸 _Paste `screenshots/Q5_output_all_test_cases.png` here_ — the full Test Cases grid of the Indian Railway project, name + BITS ID visible.

---

## Test-suite summary (140 test cases)

| # | Test Suite | Cases |
|---|------------|-------|
| 1 | User Login & Registration | 14 |
| 2 | Train Search | 14 |
| 3 | Seat Availability & Fare | 14 |
| 4 | Passenger Details & Booking | 14 |
| 5 | Payment | 14 |
| 6 | PNR Status & Enquiry | 14 |
| 7 | Ticket Cancellation & Refund | 14 |
| 8 | Tatkal, Concession & Special Quota | 14 |
| 9 | Non-functional, UI & Security | 15 |
| 10 | Gap Coverage (Additional) | 13 |
| | **Total** | **140** |

_By priority: High 81 · Medium 53 · Low 6. By type: Positive 52 · Negative 39 · Boundary 20 · Security 16 · UI/Usability 12 · Performance 1._
