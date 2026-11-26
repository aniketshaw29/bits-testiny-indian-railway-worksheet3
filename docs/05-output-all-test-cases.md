# Q5 · Output All the Test Cases

> **Marks:** 1 · **Deliverables:** Procedure + screenshot of all the test cases listed in the Testiny **Indian Railway** project.

A complete, ready-to-use set of **140 test cases** across **10 test suites** has been authored for the Indian Railway project:
- Readable tables: [`testcases/indian-railway-testcases.md`](../testcases/indian-railway-testcases.md)
- Testiny import file: [`testcases/testiny-import.csv`](../testcases/testiny-import.csv)

## Option A — Import the ready-made test cases (fastest)
1. Open the **Indian Railway** project → **Test Cases**.
2. Click the **⋯ / Import** menu → **Import from CSV**.
3. Upload [`testcases/testiny-import.csv`](../testcases/testiny-import.csv).
4. In the column-mapping step, map:
   | CSV column | Testiny field |
   |---|---|
   | Title | Title |
   | Precondition | Precondition |
   | Steps | Steps (or Description) |
   | Expected Result | Expected result |
   | Priority | Priority |
   | Type | Type / custom field |
   | Suite | Folder (if offered) / tag |
   | ID | Reference / external id |
5. Confirm → Testiny creates all 140 test cases. If "Suite → Folder" mapping is not offered, create the 10 folders first (Q3 step 6) and import per folder, or sort/group the grid by the **Suite** column afterwards.

## Option B — Create test cases manually
1. Open a test suite folder (e.g. *User Login & Registration*).
2. Click **+ New Test Case**, then fill **Title, Precondition, Steps, Expected result, Priority** from the table in [`indian-railway-testcases.md`](../testcases/indian-railway-testcases.md).
3. Repeat for each suite until all cases are added.

## Output all the test cases (the deliverable view)
1. In the **Indian Railway** project click **Test Cases**.
2. Switch to the **grid / list view** and clear any folder filter so **all** cases are shown.
3. (Optional) Group or sort by **Folder/Suite** and add the **Priority** and **Type** columns so the full set is visible.
4. The list now shows all 140 test cases of the project — this is the "Output All the Test Cases" view.
5. (Optional) Use **Export → CSV** to download the full list as evidence.

## Verification
- The Test Cases grid shows the full count (≈140) for the Indian Railway project.
- All 10 suites/folders are represented.

## What the screenshot must show
- The Testiny **Test Cases** grid of the Indian Railway project with the test cases listed (case count visible).
- Full screen with your **Taxila name + BITS ID** visible.

> 📸 Save as `screenshots/Q5_output_all_test_cases.png` → report row **"5. Screenshot"**.
