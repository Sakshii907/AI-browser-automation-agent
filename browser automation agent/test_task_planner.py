
from browser import start_browser, close_browser
from browser_inspector import inspect_page
from ai_brain import plan_task

playwright, browser, page = start_browser()

try:
    print("STEP 1: Opening website...")

    page.goto(
        "https://www.selenium.dev/selenium/web/web-form.html",
        wait_until="domcontentloaded"
    )

    print("STEP 2: Inspecting website...")

    website_info = inspect_page(page)

    print("STEP 3: Getting your instruction...")

    user_task = input(
        "\nWhat should the browser agent do? "
    )

    print("\nSTEP 4: Creating AI action plan...")

    plan = plan_task(website_info, user_task)

    print("\n========== AI ACTION PLAN ==========")

    print(plan)

finally:
    close_browser(playwright, browser)
