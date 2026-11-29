
from ai_brain import understand_task

# Get instruction from the user
user_task = input("\nWhat should the browser agent do? ")

# Ask Qwen to understand the instruction
task_details = understand_task(user_task)

print("\nAI UNDERSTOOD YOUR TASK:")
print(task_details)

print("\nTEXT TO ENTER:", task_details["text_to_enter"])
print("SHOULD SUBMIT:", task_details["should_submit"])
