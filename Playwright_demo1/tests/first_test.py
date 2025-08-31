from playwright.sync_api import sync_playwright


def run(playwright):
    browser = playwright.chromium.launch(
        headless=False
    )  # headless=False so you can see the browser
    page = browser.new_page()
    page.goto("https://www.google.com")
    print("Page title:", page.title())
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
