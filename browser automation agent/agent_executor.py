
def execute_plan(page, website_info, plan):

    print("\n========== EXECUTING AI PLAN ==========")

    for action in plan.get("actions", []):

        action_type = action.get("type")
        target = action.get("target")
        value = action.get("value", "")

        # ACTION 1: FILL TEXTBOX
        if action_type == "fill":

            available_inputs = [
                "#" + field["id"]
                for field in website_info["inputs"]
                if field.get("id")
            ]

            if target not in available_inputs:
                print("Invalid textbox:", target)
                continue

            print("\nFilling textbox:", target)

            page.locator(target).fill(value)

            print("Text entered successfully:", value)

        # ACTION 2: CLICK BUTTON
        elif action_type == "click":

            available_buttons = [
                button["text"]
                for button in website_info["buttons"]
                if button.get("text")
            ]

            if target not in available_buttons:
                print("Invalid button:", target)
                continue

            confirmation = input(
                f"\nAI wants to click '{target}'. Confirm? (yes/no): "
            )

            if confirmation.lower() != "yes":
                print("Click cancelled by user.")
                continue

            print("\nClicking button:", target)

            page.get_by_role(
                "button",
                name=target,
                exact=True
            ).click()

            print("Button clicked successfully!")

        # ACTION 3: EXTRACT WEBSITE TEXT
        elif action_type == "extract_text":

            print("\nCollecting website information...")

            content = page.locator("body").inner_text()

            print("\n========== EXTRACTED INFORMATION ==========")
            print(content[:3000])

        else:
            print("Unsupported action:", action_type)

    print("\n========== EXECUTION FINISHED ==========")
