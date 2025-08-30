import tkinter as tk
from tkinter import ttk
import random
import time
import threading
from PIL import Image, ImageTk

# --- Simulation Config ---
DEVICE_TYPES = ["PC", "Laptop", "Phone", "Printer", "SmartTV"]
DEVICE_EMOJIS = {
    "PC": "🖥️",
    "Laptop": "💻",
    "Phone": "📱",
    "Printer": "🖨️",
    "SmartTV": "📺"
}
TOTAL_DEVICES = 100
TRUST_THRESHOLD = 50
VIOLATION_INTERVAL = 10  # seconds
VIOLATION_COUNT = 30

TERMINATION_REASONS = [
    "Outdated OS",
    "Disabled Antivirus",
    "Unusual Port Activity",
    "Unauthorized App Installed",
    "High CPU Usage",
    "Connection to Malicious IP"
]

class Device:
    def __init__(self, id, device_type):
        self.id = id
        self.type = device_type
        self.name = f"{device_type}-{id}"
        self.trust_score = 100
        self.status = "Connected"
        self.icon = DEVICE_EMOJIS[device_type]
        self.reason = ""

    def evaluate_trust(self):
        self.trust_score = max(0, self.trust_score - random.randint(5, 20))
        if self.trust_score < TRUST_THRESHOLD:
            self.status = "Terminated"
            self.reason = random.choice(TERMINATION_REASONS)

class ZTNASimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("FortiSphere ZTNA Simulation")
        self.devices = [Device(i+1, random.choice(DEVICE_TYPES)) for i in range(TOTAL_DEVICES)]

        self.root.configure(bg="#1e1e2f")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook.Tab", background="#4b4b64", foreground="white", font=("Arial", 12))
        style.configure("TFrame", background="#2e2e40")

        self.tab_control = ttk.Notebook(self.root)
        self.sim_tab = ttk.Frame(self.tab_control)
        self.admin_tab = ttk.Frame(self.tab_control)

        self.tab_control.add(self.sim_tab, text='🌐 Network Simulation')
        self.tab_control.add(self.admin_tab, text='🛡️ Admin Panel')
        self.tab_control.pack(expand=1, fill="both")

        self.sim_canvas = tk.Canvas(self.sim_tab, bg="#ffffff")
        self.sim_canvas.pack(fill="both", expand=True)

        self.admin_text = tk.Text(self.admin_tab, height=30, bg="#1e1e2f", fg="#00ff99", font=("Courier", 10))
        self.admin_text.pack(fill="both", expand=True)

        self.draw_devices()
        self.start_violation_simulation()

    def draw_devices(self):
        self.sim_canvas.delete("all")
        cols = 10
        spacing_x, spacing_y = 100, 100
        start_x, start_y = 50, 50

        for i, device in enumerate(self.devices):
            row, col = divmod(i, cols)
            x = start_x + col * spacing_x
            y = start_y + row * spacing_y
            color = "#ff4c4c" if device.status == "Terminated" else "#33cc33"
            box = self.sim_canvas.create_rectangle(x-30, y-30, x+30, y+30, fill=color, outline="black")
            self.sim_canvas.create_text(x, y-10, text=f"{device.icon}", font=("Arial", 16))
            self.sim_canvas.create_text(x, y+10, text=f"{device.name}", font=("Arial", 8))
            self.sim_canvas.create_text(x, y+25, text=f"TS: {device.trust_score}", font=("Arial", 8))

    def start_violation_simulation(self):
        def simulate():
            while True:
                violators = random.sample(self.devices, VIOLATION_COUNT)
                for dev in violators:
                    dev.evaluate_trust()
                self.update_admin_panel()
                self.draw_devices()
                time.sleep(VIOLATION_INTERVAL)
        threading.Thread(target=simulate, daemon=True).start()

    def update_admin_panel(self):
        self.admin_text.delete(1.0, tk.END)
        self.admin_text.insert(tk.END, "========= Terminated Devices Log =========\n\n")
        for dev in self.devices:
            if dev.status == "Terminated":
                log_line = (f"Device: {dev.name}\n"
                            f"Trust Score: {dev.trust_score}\n"
                            f"Reason: {dev.reason}\n"
                            f"----------------------------------\n")
                self.admin_text.insert(tk.END, log_line)

if __name__ == "__main__":
    root = tk.Tk()
    app = ZTNASimulator(root)
    root.geometry("1100x700")
    root.mainloop()
