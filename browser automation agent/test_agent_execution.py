
from browser import start_browser, close_browser
from browser_inspector import inspect_page
from ai_brain import plan_task
from agent_executor import execute_plan

playwright, browser, page = start_browser()

try:
    print("STEP 1: Enter website URL")

    website_url = input(
        "\nEnter the website URL: "
    )

    print("\nSTEP 2: Opening website...")

    page.goto(
        website_url,
        wait_until="domcontentloaded",
        timeout=30000
    )

    print("Website opened:", page.title())

    print("\nSTEP 3: Inspecting website...")

    website_info = inspect_page(page)

    print("\nSTEP 4: Getting your instruction...")

    user_task = input(
        "\nWhat should the browser agent do? "
    )

    print("\nSTEP 5: Asking AI to create a plan...")

    plan = plan_task(website_info, user_task)

    print("\n========== AI ACTION PLAN ==========")
    print(plan)

    print("\nSTEP 6: Executing the plan...")

    execute_plan(page, website_info, plan)

    page.wait_for_timeout(3000)

finally:
    close_browser(playwright, browser)
    print("\nBrowser closed!")
