"""
identify_ui_fields.py
=====================
BITS — Software Testing Methodology · Worksheet-3 (Testiny)
Question 4: "Identifying the UI Fields" of the Indian Railway reservation application.

What this script does
----------------------
1. Launches a browser with Selenium WebDriver (Chrome by default).
2. Opens the offline practice page  web/railway-reservation.html
   (an IRCTC-style "Indian Railway" online reservation form).
3. Scans the DOM and IDENTIFIES every interactive UI field
   (text boxes, dropdowns, radio buttons, checkboxes, date pickers, buttons).
4. For each field it reports the information a tester needs to automate it:
   the HTML tag, the field type, its id / name, the visible label, the
   placeholder, and (for dropdowns) the available options.
5. Finally it demonstrates the FOUR standard locator strategies
   (By.ID, By.NAME, By.CSS_SELECTOR, By.XPATH) on a few key fields — this is
   the core skill the lab is assessing.

How to run
----------
    python -m pip install -r ../requirements.txt
    python identify_ui_fields.py                 # visible browser
    python identify_ui_fields.py --headless      # no window (good for CI / screenshots of console)

Selenium 4.6+ ships "Selenium Manager", which downloads the matching
ChromeDriver automatically — no manual driver setup is required.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.by import By


# ----------------------------------------------------------------------------- #
#  Helpers
# ----------------------------------------------------------------------------- #
def page_url() -> str:
    """Absolute file:// URL of the local practice page (../web/railway-reservation.html)."""
    html = (Path(__file__).resolve().parent.parent / "web" / "railway-reservation.html")
    if not html.exists():
        sys.exit(f"ERROR: practice page not found at {html}")
    return html.as_uri()


def build_driver(headless: bool) -> webdriver.Chrome:
    opts = ChromeOptions()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1280,1600")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-gpu")
    return webdriver.Chrome(options=opts)


def label_for(driver, element) -> str:
    """Return the visible <label> text associated with a field, or ''."""
    el_id = element.get_attribute("id")
    if el_id:
        labels = driver.find_elements(By.CSS_SELECTOR, f"label[for='{el_id}']")
        if labels:
            return labels[0].text.strip().replace("*", "").strip()
    return ""


def describe(driver, element) -> dict:
    tag = element.tag_name
    field_type = element.get_attribute("type") or ("select" if tag == "select" else tag)
    info = {
        "tag": tag,
        "type": field_type,
        "id": element.get_attribute("id") or "-",
        "name": element.get_attribute("name") or "-",
        "label": label_for(driver, element) or element.text.strip() or "-",
        "placeholder": element.get_attribute("placeholder") or "-",
        "required": "yes" if element.get_attribute("required") is not None else "no",
    }
    if tag == "select":
        from selenium.webdriver.support.ui import Select
        opts = [o.text.strip() for o in Select(element).options if o.text.strip()]
        info["options"] = ", ".join(opts)
    return info


# ----------------------------------------------------------------------------- #
#  Main
# ----------------------------------------------------------------------------- #
def main() -> None:
    parser = argparse.ArgumentParser(description="Identify the UI fields of the Indian Railway reservation page.")
    parser.add_argument("--headless", action="store_true", help="run Chrome without a visible window")
    args = parser.parse_args()

    url = page_url()
    driver = build_driver(args.headless)
    identified = 0
    try:
        driver.get(url)
        print("=" * 78)
        print("  INDIAN RAILWAY — RESERVATION UI FIELD IDENTIFICATION REPORT")
        print("  Tool : Selenium WebDriver  |  Page :", os.path.basename(url))
        print("=" * 78)

        # --- 1. Discover every interactive field on the page ---------------- #
        fields = driver.find_elements(By.CSS_SELECTOR, "input, select, textarea, button")
        print(f"\nTotal interactive UI elements discovered: {len(fields)}\n")

        for el in fields:
            d = describe(driver, el)
            identified += 1
            print(f"[{identified:02d}] {d['label']}")
            print(f"     tag/type   : <{d['tag']}> / {d['type']}")
            print(f"     id / name  : {d['id']}  /  {d['name']}")
            print(f"     required   : {d['required']}   placeholder: {d['placeholder']}")
            if "options" in d:
                print(f"     options    : {d['options']}")
            print()

        # --- 2. Demonstrate the four locator strategies --------------------- #
        print("-" * 78)
        print("  LOCATOR STRATEGY DEMONSTRATION (the 4 ways to identify a field)")
        print("-" * 78)

        by_id = driver.find_element(By.ID, "username")
        print(f"By.ID           -> 'username'           found: <{by_id.tag_name}>")

        by_name = driver.find_element(By.NAME, "password")
        print(f"By.NAME         -> 'password'           found: <{by_name.tag_name}>")

        by_css = driver.find_element(By.CSS_SELECTOR, "select#from_station")
        print(f"By.CSS_SELECTOR -> 'select#from_station' found: <{by_css.tag_name}>")

        by_xpath = driver.find_element(By.XPATH, "//button[@id='search_trains']")
        print(f"By.XPATH        -> button search_trains   found: <{by_xpath.tag_name}> text='{by_xpath.text}'")

        by_link = driver.find_elements(By.XPATH, "//input[@name='payment_mode']")
        print(f"By.XPATH (group)-> payment_mode radios    found: {len(by_link)} options")

        print("\n" + "=" * 78)
        print(f"  RESULT: {identified} UI fields successfully identified on the page.")
        print("=" * 78)
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
