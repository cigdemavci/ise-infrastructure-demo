from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
SELECTORS=["btnSteady","btnPartition","btnTheme"]
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page()
    errors=[]
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((ROOT/"index.html").as_uri(),wait_until="domcontentloaded")
    assert page.title().strip(), "Missing title"
    assert SELECTORS, "No selected interactions"
    for name in SELECTORS:
        button=page.locator("#"+name)
        assert button.count()==1, name
        button.click(timeout=5000)
        page.wait_for_timeout(250)
    assert not errors, errors
    browser.close()
