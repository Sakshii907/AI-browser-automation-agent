
import ollama
from voice_input import listen_to_user

def process_voice_command():

    # Step 1: Listen to your voice
    user_command = listen_to_user()

    if not user_command:
        return

    # Step 2: Send your command to Qwen
    print("\nSending your command to Qwen...")

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a browser automation assistant.
                Understand the user's command.
                Explain briefly what the browser should do.
                Do not execute anything.
                """
            },
            {
                "role": "user",
                "content": user_command
            }
        ]
    )

    # Step 3: Display Qwen's understanding
    ai_response = response.message.content

    print("\n========== QWEN AI RESPONSE ==========")
    print(ai_response)


if __name__ == "__main__":
    process_voice_command()
