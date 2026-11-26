# Submission Guide — Worksheet-3 (Testiny / Indian Railway)

This repo contains **everything that can be prepared offline**. Five items still need **you** inside the BITS Prayogshala lab, because the marking rule is:

> *Capture your observation in full screen covering your username. Screenshots without Username will not be evaluated.*

No one but you can produce those screenshots (they must show **your** Taxila name + BITS ID). Here is the exact checklist.

## Step 0 — Fill your details
Edit [`Worksheet-3-Report.md`](Worksheet-3-Report.md) → replace `<< your name >>` and `<< your BITS ID >>`.

## Step 1 — Capture the 5 screenshots (inside Prayogshala)
Do all of this **inside https://prayogshala.bits-pilani.ac.in**, keep your **name + BITS ID visible** in every full-screen capture, and save into [`screenshots/`](screenshots/):

| File | Shows | Follow |
|------|-------|--------|
| `Q1_prayogshala_usage.png` | Prayogshala lab loaded (before starting) | [docs/01](docs/01-prayogshala-access.md) |
| `Q2_testiny_login.png` | Testiny dashboard after login | [docs/02](docs/02-testiny-login.md) |
| `Q3_create_project_indian_railway.png` | "Indian Railway" project created | [docs/03](docs/03-create-project-indian-railway.md) |
| `Q4_identify_ui_fields.png` | UI-field code and/or its console output | [docs/04](docs/04-identifying-ui-fields.md) |
| `Q5_output_all_test_cases.png` | Test Cases grid listing all cases | [docs/05](docs/05-output-all-test-cases.md) |

### For Q4 you can produce **real** output
```bash
python -m pip install -r requirements.txt
python src/identify_ui_fields.py --headless     # prints the 24 identified UI fields
```
Screenshot that console (with your name/ID visible). A reference capture is in [`src/sample_output.txt`](src/sample_output.txt).

### For Q3 + Q5 (Testiny)
- Create project **Indian Railway** (Q3).
- Import [`testcases/testiny-import.csv`](testcases/testiny-import.csv) via **Test Cases → Import → CSV** (140 cases), or add cases manually from [`testcases/indian-railway-testcases.md`](testcases/indian-railway-testcases.md).
- Open the Test Cases grid with no folder filter and screenshot it (Q5).

## Step 2 — Assemble the final worksheet
The institute expects the completed **Word (.docx)** worksheet uploaded to **Taxila**:
1. Open the original `Testlink worksheet.docx`.
2. Fill the **Name / BITS ID** row.
3. Under each question paste the matching **Procedure** text (from `docs/`) and the **Screenshot**.
4. For Q4 also paste the **code** (`src/identify_ui_fields.py`).
5. Save and upload to the **Taxila (eLearn)** portal before the deadline (**24-11-2026**).

> `Worksheet-3-Report.md` mirrors the worksheet layout — use it as the fill-in template / copy source.

## Notes
- The worksheet objective names *TestLink*, but the questions (Q2–Q5) are performed in **Testiny** — this repo targets Testiny as the questions require.
- All experiments must be conducted on Prayogshala; work done elsewhere is not evaluated.
- Do not share this with other students — copying attracts penalty.
