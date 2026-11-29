
from browser import start_browser, close_browser
from browser_inspector import inspect_page
from ai_brain import choose_textbox , choose_button
from actions import fill_dynamic_textbox

playwright, browser, page = start_browser()

try:
    page.goto(
        "https://www.selenium.dev/selenium/web/web-form.html"
    )

    # Step 1: Inspect website
    website_info = inspect_page(page)
    print("\nALL INPUT FIELDS:")
    for field in website_info["inputs"]:
      print(field)
    # Step 2: Give task to AI
    user_task = "Enter Hello Sakshi in the text field"

    # Step 3: AI selects textbox
    decision = choose_textbox(website_info, user_task)

    print("\nAI DECISION:")
    print(decision)

    # Step 4: Python uses AI's selector
    selector = decision["selector"]

    if selector:
        fill_dynamic_textbox(
            page,
            selector,
            "Hello Sakshi"
        )

        print("AI successfully entered the text!")

    else:
        print("No suitable textbox found!")

    page.wait_for_timeout(5000)
      # Step 5: Ask AI to choose the button
    button_decision = choose_button(
        website_info,
        "Click the Submit button to submit the form"
    )

    print("\nAI BUTTON DECISION:")
    print(button_decision)

    # Step 6: Validate and click the button
    button_text = button_decision["button_text"]

    if button_text:
        page.get_by_role(
            "button",
            name=button_text
        ).click()

        print("AI successfully clicked the button!")

    page.wait_for_timeout(5000)
finally:
    close_browser(playwright, browser)
