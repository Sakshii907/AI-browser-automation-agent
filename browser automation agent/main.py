
from browser import start_browser, close_browser

from actions import (
    open_website,
    fill_textbox,
    click_button,
    extract_result,
    take_screenshot
)

playwright, browser, page = start_browser()

try:
    print("STEP 1: Browser started!")

    print("STEP 2: Opening website...")

    open_website(
        page,
        "https://www.selenium.dev/selenium/web/web-form.html"
    )

    print("STEP 3: Entering text...")

    fill_textbox(
        page,
        "Hello! sakshi."
    )

    print("STEP 4: Clicking button...")

    click_button(page)

    page.wait_for_load_state("domcontentloaded")

    print("STEP 5: Extracting result...")

    extract_result(page)

    print("STEP 6: Taking screenshot...")

    take_screenshot(page)

    print("SUCCESS: Automation completed!")

except Exception as e:
    print("ERROR OCCURRED:", repr(e))

finally:
    try:
        page.wait_for_timeout(5000)
    except Exception:
        pass

    close_browser(playwright, browser)

    print("Browser closed!")
