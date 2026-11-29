
from browser import start_browser, close_browser
from browser_inspector import inspect_page

playwright, browser, page = start_browser()

try:
    page.goto(
        "https://www.selenium.dev/selenium/web/web-form.html"
    )

    website_info = inspect_page(page)

    print("\n========== FULL WEBSITE DETAILS ==========")

    print("\nINPUTS:", website_info["inputs"])
    print("\nTEXTAREAS:", website_info["textareas"])
    print("\nDROPDOWNS:", website_info["dropdowns"])
    print("\nLINKS:", website_info["links"])
    print("\nPAGE CONTENT:", website_info["page_content"])

    print("\nTITLE:", website_info["title"])
    print("HEADINGS:", website_info["headings"])
    print("BUTTONS:", website_info["buttons"])

finally:
    close_browser(playwright, browser)

