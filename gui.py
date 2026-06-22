import tkinter as tk
from tkinter import scrolledtext
import threading
from datetime import datetime

from speech import listen, speak
from commands import execute_command


class VoiceAssistantGUI:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("AI Personal Voice Assistant")
        icon = tk.PhotoImage(file="assests/assistant_icon.png")
        self.root.iconphoto(True, icon)
        self.root.geometry("1000x900")
        self.root.configure(bg="#1E1E2F")
        self.root.resizable(False, False)

        self.running = False

        self.build_gui()

    # ------------------------------------------------

    def update_time(self):
        current_time = datetime.now().strftime("%d-%m-%Y   %I:%M:%S %p")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)

    # ------------------------------------------------

    def build_gui(self):

        header = tk.Frame(
            self.root,
            bg="#252542",
            height=80
        )
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="🤖 AI PERSONAL VOICE ASSISTANT",
            bg="#252542",
            fg="white",
            font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=20)

        # Status

        self.status = tk.Label(
            self.root,
            text="🟢 Ready",
            bg="#1E1E2F",
            fg="lightgreen",
            font=("Segoe UI", 15)
        )
        self.status.pack(pady=10)

        # Clock

        self.time_label = tk.Label(
            self.root,
            text="",
            bg="#1E1E2F",
            fg="white",
            font=("Segoe UI", 11, "bold")
        )
        self.time_label.pack()

        self.update_time()

        # You Said

        tk.Label(
            self.root,
            text="You Said",
            bg="#1E1E2F",
            fg="cyan",
            font=("Segoe UI", 15, "bold")
        ).pack()

        self.user_box = scrolledtext.ScrolledText(
            self.root,
            width=90,
            height=4,
            font=("Segoe UI", 11)
        )
        self.user_box.pack(pady=8)

        # Assistant

        tk.Label(
            self.root,
            text="Assistant Response",
            bg="#1E1E2F",
            fg="orange",
            font=("Segoe UI", 15, "bold")
        ).pack()

        self.assistant_box = scrolledtext.ScrolledText(
            self.root,
            width=90,
            height=5,
            font=("Segoe UI", 11)
        )
        self.assistant_box.pack(pady=8)

        # History

        tk.Label(
            self.root,
            text="Command History",
            bg="#1E1E2F",
            fg="yellow",
            font=("Segoe UI", 15, "bold")
        ).pack()

        self.history = tk.Listbox(
            self.root,
            width=100,
            height=8,
            font=("Segoe UI", 10)
        )
        self.history.pack(pady=10)

        # Buttons

        button_frame = tk.Frame(self.root, bg="#1E1E2F")
        button_frame.pack(pady=20)

        self.listen_btn = tk.Button(
            button_frame,
            text="🎤 Start Listening",
            width=18,
            font=("Segoe UI", 12, "bold"),
            bg="#28A745",
            fg="white",
            command=self.listen_clicked
        )
        self.listen_btn.grid(row=0, column=0, padx=10)

        self.stop_btn = tk.Button(
            button_frame,
            text="⏹ Stop",
            width=18,
            font=("Segoe UI", 12, "bold"),
            bg="#FFC107",
            command=self.stop_listening
        )
        self.stop_btn.grid(row=0, column=1, padx=10)

        self.clear_btn = tk.Button(
            button_frame,
            text="🗑 Clear History",
            width=18,
            font=("Segoe UI", 12, "bold"),
            bg="#007BFF",
            fg="white",
            command=self.clear_history
        )
        self.clear_btn.grid(row=0, column=2, padx=10)

        self.exit_btn = tk.Button(
            self.root,
            text="Exit",
            width=12,
            bg="red",
            fg="white",
            font=("Segoe UI", 12),
            command=self.root.destroy
        )
        self.exit_btn.pack(pady=10)

        footer = tk.Label(
            self.root,
            text="© 2026 SyntecxHub Internship Project",
            bg="#1E1E2F",
            fg="gray"
        )
        footer.pack(side="bottom", pady=10)

    # ------------------------------------------------

    def listen_clicked(self):

        if self.running:
            return

        self.running = True

        thread = threading.Thread(target=self.start_listening)

        thread.daemon = True

        thread.start()

    # ------------------------------------------------

    def stop_listening(self):

        self.running = False

        self.status.config(text="🔴 Stopped")

    # ------------------------------------------------

    def clear_history(self):

        self.history.delete(0, tk.END)

    # ------------------------------------------------

    def start_listening(self):

        self.status.config(text="🎤 Listening...")

        while self.running:

            command = listen()

            if command is None:
                continue

            self.user_box.delete("1.0", tk.END)
            self.user_box.insert(tk.END, command)

            self.history.insert(tk.END, command)
            self.history.yview(tk.END)

            self.status.config(text="⚙ Processing...")

            response = execute_command(command)

            if response == "EXIT":

                speak("Goodbye")

                self.running = False

                self.root.destroy()

                break

            self.assistant_box.delete("1.0", tk.END)
            self.assistant_box.insert(tk.END, response)

            self.status.config(text="🔊 Speaking...")

            speak(response)

            self.status.config(text="🎤 Listening...")

    # ------------------------------------------------

    def run(self):

        self.root.mainloop()