import tkinter as tk
from tkinter import messagebox
import threading
import pyautogui
import random
import time
import sys

class MouseMoverApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stay Active")
        self.root.geometry("300x150")
        
        self.is_running = False
        self.thread = None
        
        # Status Label
        self.status_label = tk.Label(root, text="Status: Stopped", fg="red", font=("Arial", 14))
        self.status_label.pack(pady=20)
        
        # Buttons Frame
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        
        # Run Button
        self.run_btn = tk.Button(btn_frame, text="Start", bg="green", fg="white", width=10, command=self.start_script)
        self.run_btn.pack(side=tk.LEFT, padx=10)
        
        # Stop Button
        self.stop_btn = tk.Button(btn_frame, text="Stop", bg="red", fg="white", width=10, command=self.stop_script, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=10)

        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def start_script(self):
        if not self.is_running:
            self.is_running = True
            self.status_label.config(text="Status: Active", fg="green")
            self.run_btn.config(state=tk.DISABLED)
            self.stop_btn.config(state=tk.NORMAL)
            
            # Start the background thread
            self.thread = threading.Thread(target=self.mouse_loop)
            self.thread.daemon = True # Ensures thread dies if main app dies unexpectedly
            self.thread.start()

    def stop_script(self):
        if self.is_running:
            self.is_running = False
            self.status_label.config(text="Status: Stopped", fg="red")
            self.run_btn.config(state=tk.NORMAL)
            self.stop_btn.config(state=tk.DISABLED)

    def mouse_loop(self):
        # Configuration matches the original script
        pyautogui.PAUSE = 0
        
        print("--- System Maintenance Active ---")
        
        while self.is_running:
            try:
                # Move mouse a tiny, random amount (1 to 4 pixels)
                x_move = random.randint(1, 4)
                y_move = random.randint(1, 4)
                
                # Randomly choose direction
                direction = random.choice([-1, 1])
                
                # Perform the move
                # Using moveRel to move relative to current position
                pyautogui.moveRel(x_move * direction, y_move * direction, duration=0.1)
                
                # Wait for loop
                # We do this in small chunks to allow faster stopping
                sleep_time = random.randint(45, 160)
                
                # Check is_running every second while waiting
                for _ in range(sleep_time):
                    if not self.is_running:
                        break
                    time.sleep(1)
                    
            except Exception as e:
                print(f"Error in background task: {e}")
                # Ensure we don't crash the loop strictly, but sleeping is good
                time.sleep(5)

    def on_close(self):
        self.stop_script()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = MouseMoverApp(root)
    root.mainloop()
