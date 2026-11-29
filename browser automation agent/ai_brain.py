import ollama
import json
def choose_textbox(website_info, user_task):

    text_inputs = [
        field for field in website_info["inputs"]
        if field["type"] in ["text", "email", "search", "url", "tel"]
    ]

    if not text_inputs:
        return {
            "selector": "",
            "reason": "No suitable text input found."
        }

    prompt = f"""
    You are a browser automation assistant.

    Website information:
    {json.dumps(website_info)}

    Available editable text inputs:
    {json.dumps(text_inputs)}

    User task:
    {user_task}

    Select the best input from the available editable text inputs.

    Return JSON only:
    {{
        "selector": "#my-text-id",
        "reason": "This input is suitable for the task."
    }}

    Do not return an empty selector if an available text input exists.
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json"
    )

    decision = json.loads(response["message"]["content"])

    # Verify that AI selected an actual available input.
    valid_selectors = [
        f'#{field["id"]}'
        for field in text_inputs
        if field["id"]
    ]

    if decision.get("selector") not in valid_selectors:
        decision["selector"] = valid_selectors[0]

    return decision
 
def choose_button(website_info, user_task):

    available_buttons = website_info["buttons"]

    if not available_buttons:
        return {
            "button_text": "",
            "reason": "No buttons found."
        }

    prompt = f"""
    You are a browser automation assistant.

    Available buttons:
    {json.dumps(available_buttons)}

    User task:
    {user_task}

    Choose the correct button for this task.

    Return JSON only:
    {{
        "button_text": "Submit",
        "reason": "This button submits the form."
    }}
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json"
    )

    decision = json.loads(response["message"]["content"])

    valid_button_texts = [
        button["text"]
        for button in available_buttons
        if button["text"]
    ]

    if decision.get("button_text") not in valid_button_texts:
        decision["button_text"] = valid_button_texts[0]

    return decision

def understand_task(user_task):

    prompt = f"""
    You are an AI browser automation assistant.

    Understand the user's instruction.

    User instruction:
    {user_task}

    Extract these details:
    1. The text that should be entered into the textbox.
    2. Whether the user wants to submit the form.

    Return JSON only in this format:
    {{
        "text_to_enter": "Sakshi",
        "should_submit": true
    }}
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json"
    )

    return json.loads(response["message"]["content"])

def plan_task(website_info, user_task):

    prompt = f"""
You are the planning brain of a browser automation agent.

USER INSTRUCTION:
{user_task}

WEBSITE INFORMATION:
{json.dumps(website_info, indent=2)}

Create a simple action plan.

Allowed action types:
- fill: enter text into an input field
- click: click a button
- extract_text: collect visible website text
- navigate: open a website URL

Rules:
1. Use only elements that exist in the website information.
2. For fill, target the input field using its CSS selector.
3. For click, target the exact button text.
4. Do not invent selectors or buttons.
5. Return only valid JSON. No explanations or markdown.

Required JSON format:
{{
    "actions": [
        {{
            "type": "fill",
            "target": "#my-text-id",
            "value": "Sakshi"
        }},
        {{
            "type": "click",
            "target": "Submit"
        }}
    ]
}}
"""

    print("\nAI IS CREATING YOUR ACTION PLAN...")

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    result = response["message"]["content"].strip()

    # Remove markdown code fences if the AI adds them
    if result.startswith("```"):
        result = result.replace("```json", "").replace("```", "").strip()

    try:
        plan = json.loads(result)
        return plan

    except json.JSONDecodeError:
        print("AI returned invalid JSON:")
        print(result)
        return {"actions": []}
