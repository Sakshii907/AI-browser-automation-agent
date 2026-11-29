
from pathlib import Path

def open_website(page, url):
    page.goto(url, wait_until="domcontentloaded")
    print("Website opened successfully!")
    return page.title()


def extract_heading(page):
    heading_count = page.locator("h1").count()
    print("Number of h1 elements:", heading_count)

    if heading_count > 0:
        return page.locator("h1").first.inner_text()

    return "Heading not available"


def take_screenshot(page):
    project_folder = Path(__file__).resolve().parent
    screenshot_path = project_folder / "screenshot.png"
    page.screenshot(path=str(screenshot_path))
    print("Screenshot saved:", screenshot_path)


def fill_textbox(page, text):
    page.locator("#my-text-id").fill(text)
    print("Text entered successfully!")


def click_button(page):
    page.locator("button").click()
    print("Submit button clicked successfully!")

def extract_result(page):
    result = page.locator("body").inner_text()
    print("Website Result:", result)
    return result

def fill_dynamic_textbox(page, selector, text):

    page.locator(selector).fill(text)

    print("Text entered dynamically!")

