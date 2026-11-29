

import ollama

from browser import start_browser, close_browser

from actions import (
    open_website,
    extract_heading,
    fill_textbox,
    click_button
)


# 1. Define the tools available to Qwen
tools = [
    {
        "type": "function",
        "function": {
            "name": "open_website",
            "description": "Open a website and return its page title.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string"}
                },
                "required": ["url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "extract_heading",
            "description": "Read the first heading from the current webpage.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "fill_textbox",
            "description": "Enter text into the Selenium demo form's text field.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string"}
                },
                "required": ["text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "click_button",
            "description": "Click the submit button on the current webpage.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


# 2. Connect AI with browser actions
def run_agent(user_instruction, page):

    messages = [
        {
            "role": "system",
            "content": (
                "You are a browser automation assistant. "
                "Use the available tools to complete the user's request. "
                "Perform actions in the correct order. "
                "Do not claim an action succeeded unless Python confirms it."
            )
        },
        {
            "role": "user",
            "content": user_instruction
        }
    ]

    # Ask Qwen to understand the instruction
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages,
        tools=tools
    )

    # 3. Check whether AI selected any tools
    tool_calls = response.message.tool_calls or []

    if not tool_calls:
        print("\nAI RESPONSE:")
        print(response.message.content)
        return

    messages.append(response.message)

    # 4. Execute the selected tools
    for tool_call in tool_calls:

        tool_name = tool_call.function.name
        arguments = tool_call.function.arguments

        print("\nAI selected tool:", tool_name)

        try:

            if tool_name == "open_website":
                result = open_website(page, arguments["url"])

            elif tool_name == "extract_heading":
                result = extract_heading(page)

            elif tool_name == "fill_textbox":
                fill_textbox(page, arguments["text"])
                result = "Text entered successfully."

            elif tool_name == "click_button":
                click_button(page)
                result = "Button clicked successfully."

            else:
                result = "Unknown tool requested."

        except Exception as error:
            result = f"Action failed: {error}"

        print("Tool result:", result)

        # Send the result back to Qwen
        messages.append({
            "role": "tool",
            "name": tool_name,
            "content": str(result)
        })

    # 5. Ask Qwen to explain the final result
    final_response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages
    )

    print("\nFINAL AI RESPONSE:")
    print(final_response.message.content)


# 6. Main program
if __name__ == "__main__":

    playwright, browser, page = start_browser()

    try:

        instruction = (
            "Open https://www.selenium.dev/selenium/web/web-form.html. "
            "Enter 'Hello from my AI agent' into the text field. "
            "Then click the submit button."
        )

        run_agent(instruction, page)

        page.wait_for_timeout(3000)

    except Exception as error:
        print("ERROR:", error)

    finally:
        close_browser(playwright, browser)
        print("\nBrowser closed!")
