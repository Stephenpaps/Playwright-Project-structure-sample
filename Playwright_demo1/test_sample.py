import pytest
from playwright.sync_api import sync_playwright

def test_google_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # headless=False so you see the browser
        page = browser.new_page()
        page.goto("https://www.google.com")

        # Verify title
        title = page.title()
        assert "Google" in title

        browser.close()
