
import tkinter as tk
from tkinter import ttk
import threading
import queue
import io
from contextlib import redirect_stdout

from voice_browser_agent import run_browser_agent
from voice_input import listen_to_user


# ==========================================
# STEP 1: CREATE MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("AI Browser Assistant")

root.geometry("750x600")

root.minsize(600, 450)

root.configure(bg="#f4f6f9")


# Queue for communication between threads and UI
message_queue = queue.Queue()

is_busy = False


# ==========================================
# STEP 2: APPLICATION TITLE
# ==========================================

title_label = tk.Label(
    root,
    text="AI Browser Assistant",
    font=("Arial", 24, "bold"),
    bg="#f4f6f9",
    fg="#202b46"
)

title_label.pack(pady=(20, 5))


subtitle_label = tk.Label(
    root,
    text="Type a command or use your microphone",
    font=("Arial", 11),
    bg="#f4f6f9",
    fg="#657080"
)

subtitle_label.pack(pady=(0, 15))


# ==========================================
# STEP 3: RESPONSE AREA
# ==========================================

output_box = tk.Text(
    root,
    height=20,
    width=80,
    font=("Consolas", 10),
    bg="white",
    fg="#202b46",
    wrap="word",
    relief="flat",
    padx=12,
    pady=12
)

output_box.pack(
    padx=25,
    pady=10,
    fill="both",
    expand=True
)

output_box.insert(
    "end",
    "Welcome! Your AI Browser Assistant is ready.\n\n"
    "Try commands like:\n"
    "• Open Google\n"
    "• Search latest AI news\n"
    "• Search Python tutorials\n\n"
)

output_box.config(state="disabled")


def show_message(message):

    output_box.config(state="normal")

    output_box.insert("end", message + "\n")

    output_box.see("end")

    output_box.config(state="disabled")


# ==========================================
# STEP 4: STATUS LABEL
# ==========================================

status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 10),
    bg="#f4f6f9",
    fg="green"
)

status_label.pack(pady=5)


# ==========================================
# STEP 5: PROCESS COMMAND IN BACKGROUND
# ==========================================

def process_command(command=None, use_voice=False):

    global is_busy

    if is_busy:
        return

    is_busy = True

    send_button.config(state="disabled")
    voice_button.config(state="disabled")

    status_label.config(
        text="Listening..." if use_voice else "Processing command...",
        fg="#2563eb"
    )

    def worker():

        captured_output = io.StringIO()

        try:

            with redirect_stdout(captured_output):

                if use_voice:

                    recognized_command = listen_to_user()

                    if recognized_command:

                        recognized_command = recognized_command.strip()

                        message_queue.put(
                            ("recognized", recognized_command)
                        )

                        command_to_run = recognized_command

                    else:

                        print("\nNo voice command detected.")

                        command_to_run = ""

                else:

                    command_to_run = command

                if command_to_run:

                    print("\nYour command:", command_to_run)

                    run_browser_agent(command_to_run)

        except Exception as error:

            print("\nERROR:", error)

        finally:

            message_queue.put(
                ("finished", captured_output.getvalue())
            )

    threading.Thread(
        target=worker,
        daemon=True
    ).start()


# ==========================================
# STEP 6: SEND TYPED COMMAND
# ==========================================

def send_command():

    command = command_entry.get().strip()

    if not command:
        return

    command_entry.delete(0, "end")

    show_message("\nYou: " + command)

    process_command(command=command)


# ==========================================
# STEP 7: VOICE COMMAND
# ==========================================

def start_voice_command():

    show_message("\nListening for your voice command...")

    process_command(use_voice=True)


# ==========================================
# STEP 8: INPUT AREA
# ==========================================

input_frame = tk.Frame(
    root,
    bg="#f4f6f9"
)

input_frame.pack(
    fill="x",
    padx=25,
    pady=15
)


command_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    relief="solid",
    bd=1
)

command_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=10,
    padx=(0, 10)
)

command_entry.bind(
    "<Return>",
    lambda event: send_command()
)


# ==========================================
# STEP 9: SEND BUTTON
# ==========================================

send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    relief="flat",
    padx=20,
    pady=8,
    command=send_command
)

send_button.pack(side="left", padx=5)


# ==========================================
# STEP 10: VOICE BUTTON
# ==========================================

voice_button = tk.Button(
    input_frame,
    text="🎤 Speak",
    font=("Arial", 11, "bold"),
    bg="#16a34a",
    fg="white",
    activebackground="#15803d",
    activeforeground="white",
    relief="flat",
    padx=15,
    pady=8,
    command=start_voice_command
)

voice_button.pack(side="left", padx=5)


# ==========================================
# STEP 11: EXIT BUTTON
# ==========================================

def exit_application():

    root.destroy()


exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 10),
    bg="#dc2626",
    fg="white",
    relief="flat",
    padx=20,
    pady=6,
    command=exit_application
)

exit_button.pack(pady=(0, 15))


# ==========================================
# STEP 12: UPDATE UI FROM BACKGROUND THREAD
# ==========================================

def check_queue():

    global is_busy

    try:

        while True:

            message_type, message = message_queue.get_nowait()

            if message_type == "recognized":

                show_message("\nYou said: " + message)

            elif message_type == "finished":

                if message.strip():

                    show_message(message.strip())

                is_busy = False

                send_button.config(state="normal")
                voice_button.config(state="normal")

                status_label.config(
                    text="Ready",
                    fg="green"
                )

    except queue.Empty:
        pass

    root.after(100, check_queue)


# ==========================================
# STEP 13: START APPLICATION
# ==========================================

root.after(100, check_queue)

root.mainloop()
