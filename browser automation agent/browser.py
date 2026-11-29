

from playwright.sync_api import sync_playwright


def start_browser():

    playwright = sync_playwright().start()

    browser = playwright.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    return playwright, browser, page


def open_website(page, url):

    print("Opening website:", url)

    page.goto(url)

    print("Website opened successfully!")


def click_element(page, selector):

    print("Clicking:", selector)

    page.locator(selector).click()

    print("Click successful!")


def type_text(page, selector, text):

    print("Typing:", text)

    page.locator(selector).fill(text)

    print("Text entered successfully!")


def scroll_page(page, direction="down"):

    if direction == "down":

        page.mouse.wheel(0, 500)

    elif direction == "up":

        page.mouse.wheel(0, -500)

    print("Page scrolled:", direction)


def close_browser(playwright, browser):

    browser.close()

    playwright.stop()

    print("Browser closed!")

def inspect_page(page):

    print("\nInspecting webpage...")

    # Get all buttons
    buttons = page.locator("button").all()

    print("\n--- BUTTONS ---")

    for button in buttons:

        try:
            text = button.inner_text().strip()

            if text:
                print("Button:", text)

        except Exception:
            pass

    # Get all input fields
    inputs = page.locator("input").all()

    print("\n--- INPUT FIELDS ---")

    for field in inputs:

        try:
            placeholder = field.get_attribute("placeholder")
            name = field.get_attribute("name")
            field_id = field.get_attribute("id")

            print({
                "placeholder": placeholder,
                "name": name,
                "id": field_id
            })

        except Exception:
            pass

    # Get all links
    links = page.locator("a").all()

    print("\n--- LINKS ---")

    for link in links[:10]:

        try:
            text = link.inner_text().strip()

            if text:
                print("Link:", text)

        except Exception:
            pass

def automatic_search(page, query):

    print("\nFinding search box...")

    # Try to find a search box using its role
    search_box = page.get_by_role("combobox").first

    if search_box.count() == 0:
        search_box = page.locator("input[type='text']").first

    if search_box.count() == 0:
        print("Search box not found!")
        return

    print("Search box found!")

    # Enter the search query
    search_box.fill(query)

    print("Search text entered:", query)

    # Press Enter
    search_box.press("Enter")

    print("Search submitted!")

    page.wait_for_load_state("domcontentloaded")
