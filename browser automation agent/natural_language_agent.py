
from browser import start_browser, close_browser
from browser_inspector import inspect_page
from actions import fill_dynamic_textbox
from ai_brain import (
    understand_task,
    choose_textbox,
    choose_button
)

playwright, browser, page = start_browser()

try:
    print("STEP 1: Getting your instruction...")

    user_task = input("\nWhat should the browser agent do? ")

    print("\nSTEP 2: Asking Qwen to understand...")
    task_details = understand_task(user_task)
    print("AI UNDERSTOOD:", task_details)

    print("\nSTEP 3: Opening website...")
    page.goto(
        "https://www.selenium.dev/selenium/web/web-form.html",
        wait_until="domcontentloaded",
        timeout=20000
    )
    print("Website opened successfully!")

    print("\nSTEP 4: Inspecting website...")
    website_info = inspect_page(page)
    print("Inspection completed!")

    print("\nSTEP 5: Selecting textbox...")
    text_to_enter = task_details["text_to_enter"]

    if text_to_enter:
        decision = choose_textbox(website_info, user_task)
        print("AI TEXTBOX DECISION:", decision)

        selector = decision["selector"]

        if selector:
            fill_dynamic_textbox(page, selector, text_to_enter)
        else:
            print("No suitable textbox found!")

    print("\nSTEP 6: Checking whether to submit...")

    if task_details["should_submit"]:
        button_decision = choose_button(website_info, user_task)
        print("AI BUTTON DECISION:", button_decision)

        button_text = button_decision["button_text"]

        if button_text:
            page.get_by_role(
                "button",
                name=button_text
            ).click()
            print("Button clicked successfully!")

    print("\nTASK COMPLETED!")
    page.wait_for_timeout(5000)

finally:
    close_browser(playwright, browser)
    print("Browser closed!")
