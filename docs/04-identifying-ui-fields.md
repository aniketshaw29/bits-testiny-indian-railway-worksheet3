# Q4 · Identifying the UI Fields

> **Marks:** 1 · **Deliverables:** **code** + screenshot of the code output.

## What "identifying the UI fields" means
Before test cases can be written (or automated) for the **Indian Railway** reservation system, a tester must first *identify* each UI field of the application under test — its control type and a reliable **locator** (id, name, CSS, XPath). This question asks for **code** that locates and lists those fields.

## The application under test
An offline, self-contained practice page models the IRCTC-style reservation form:
[`web/railway-reservation.html`](../web/railway-reservation.html). It contains the full set of fields — login (username, password, captcha), journey search (from/to station, date, class, quota), passenger details (name, age, gender, berth, nationality, concession, mobile, email), payment mode, and PNR enquiry.

## The code
[`src/identify_ui_fields.py`](../src/identify_ui_fields.py) — a **Selenium WebDriver (Python)** script that:
1. Launches Chrome and opens the practice page.
2. Finds every interactive element (`input, select, textarea, button`) and prints, for each: **tag, type, id, name, visible label, placeholder, required flag**, and (for dropdowns) **options**.
3. Demonstrates the **four standard locator strategies** — `By.ID`, `By.NAME`, `By.CSS_SELECTOR`, `By.XPATH`.

### Key snippet
```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get(page_url())                      # opens web/railway-reservation.html

# discover every UI field on the page
fields = driver.find_elements(By.CSS_SELECTOR, "input, select, textarea, button")
for el in fields:
    print(el.tag_name, el.get_attribute("type"),
          el.get_attribute("id"), el.get_attribute("name"))

# the 4 ways to identify a single field
driver.find_element(By.ID, "username")
driver.find_element(By.NAME, "password")
driver.find_element(By.CSS_SELECTOR, "select#from_station")
driver.find_element(By.XPATH, "//button[@id='search_trains']")
```

## How to run
```bash
python -m pip install -r requirements.txt      # installs selenium (>=4.15)
python src/identify_ui_fields.py               # visible browser
python src/identify_ui_fields.py --headless    # no window
```
Selenium 4.6+ auto-manages ChromeDriver, so no driver download is needed.

## Expected output
The script identifies **24 UI fields**. A captured run is saved at
[`src/sample_output.txt`](../src/sample_output.txt). Excerpt:

```
Total interactive UI elements discovered: 24

[01] Username / User ID
     tag/type   : <input> / text
     id / name  : username  /  username
...
[04] From Station
     tag/type   : <select> / select-one
     options    : -- Select origin --, NDLS - New Delhi, MMCT - Mumbai Central, ...

LOCATOR STRATEGY DEMONSTRATION
By.ID           -> 'username'            found: <input>
By.NAME         -> 'password'            found: <input>
By.CSS_SELECTOR -> 'select#from_station' found: <select>
By.XPATH        -> button search_trains  found: <button>

RESULT: 24 UI fields successfully identified on the page.
```

## What the screenshot must show
- The **code** open in the editor **and/or** the **console output** listing the identified UI fields.
- Full screen with your **Taxila name + BITS ID** visible.

> 📸 Save as `screenshots/Q4_identify_ui_fields.png` → report row **"4. Screenshot"**.
