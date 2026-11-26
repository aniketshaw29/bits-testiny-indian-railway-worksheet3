# BITS — Software Testing Methodology · Worksheet-3

### Test Management with **Testiny** — Project: *Indian Railway*

This repository contains the complete, offline-prepared deliverables for **Laboratory Work Sheet-3** of the
**Software Testing Methodology** course: step-by-step procedures for every question, a **runnable** Selenium
UI-field identifier for an IRCTC-style reservation page, and a **140-test-case** suite ready to import into the
Testiny test-management tool.

> **Tool:** [Testiny](https://www.testiny.io) — web-based test management (test cases, suites, runs, reports).
> The worksheet objective mentions *TestLink*; its questions (Q2–Q5) are carried out in **Testiny**, so this repo targets Testiny.

---

## What is in here

| Path | Description |
|------|-------------|
| [`Worksheet-3-Report.md`](Worksheet-3-Report.md) | **Main deliverable** — the worksheet report in the institute's table layout; fill in name/ID and paste screenshots. |
| [`SUBMISSION_GUIDE.md`](SUBMISSION_GUIDE.md) | Exactly what **you** must still do in Prayogshala (the 5 username'd screenshots) and how to assemble the `.docx`. |
| **Q1–Q5 procedures** | |
| [`docs/01-prayogshala-access.md`](docs/01-prayogshala-access.md) | Q1 — Prayogshala / virtual-lab usage. |
| [`docs/02-testiny-login.md`](docs/02-testiny-login.md) | Q2 — how to log in to Testiny. |
| [`docs/03-create-project-indian-railway.md`](docs/03-create-project-indian-railway.md) | Q3 — create the **Indian Railway** project. |
| [`docs/04-identifying-ui-fields.md`](docs/04-identifying-ui-fields.md) | Q4 — identifying the UI fields (write-up + code). |
| [`docs/05-output-all-test-cases.md`](docs/05-output-all-test-cases.md) | Q5 — output all the test cases. |
| **Q4 — runnable code** | |
| [`web/railway-reservation.html`](web/railway-reservation.html) | Offline IRCTC-style reservation form (the application under test). |
| [`src/identify_ui_fields.py`](src/identify_ui_fields.py) | Selenium WebDriver script that identifies all 24 UI fields + the 4 locator strategies. |
| [`src/sample_output.txt`](src/sample_output.txt) | Captured console output from a real headless run. |
| [`requirements.txt`](requirements.txt) | Python dependency (`selenium`). |
| **Q3 + Q5 — test cases** | |
| [`testcases/indian-railway-testcases.md`](testcases/indian-railway-testcases.md) | Full test-case document — 140 cases in 10 suites, as readable tables. |
| [`testcases/testiny-import.csv`](testcases/testiny-import.csv) | Testiny-importable CSV of all 140 test cases. |
| [`screenshots/`](screenshots/) | Drop your 5 username'd screenshots here. |

---

## Quick start (Q4 code)

```bash
python -m pip install -r requirements.txt     # selenium >= 4.15
python src/identify_ui_fields.py              # visible Chrome
python src/identify_ui_fields.py --headless   # no window
```
Selenium 4.6+ auto-manages ChromeDriver — no manual driver setup. The script prints every UI field of the
reservation page and demonstrates `By.ID`, `By.NAME`, `By.CSS_SELECTOR`, `By.XPATH`.

```
Total interactive UI elements discovered: 24
...
RESULT: 24 UI fields successfully identified on the page.
```

## Test-case suite at a glance (140 cases · 10 suites)

| Suite | Cases | | Suite | Cases |
|---|---|---|---|---|
| User Login & Registration | 14 | | PNR Status & Enquiry | 14 |
| Train Search | 14 | | Ticket Cancellation & Refund | 14 |
| Seat Availability & Fare | 14 | | Tatkal, Concession & Special Quota | 14 |
| Passenger Details & Booking | 14 | | Non-functional, UI & Security | 15 |
| Payment | 14 | | Gap Coverage (Additional) | 13 |

*By priority:* High 81 · Medium 53 · Low 6  **|**  *By type:* Positive 52 · Negative 39 · Boundary 20 · Security 16 · UI/Usability 12 · Performance 1

---

## ⚠️ Still required from you
The five screenshots **must** be taken inside the **Prayogshala** virtual lab and **must show your Taxila name + BITS ID** (full screen) — screenshots without the username are not evaluated, and work done outside Prayogshala is not accepted. See [`SUBMISSION_GUIDE.md`](SUBMISSION_GUIDE.md).

**Course:** Software Testing Methodology · **Lab:** Work Sheet-3 · **Weightage:** 5 marks · **Deadline:** 24-11-2026
