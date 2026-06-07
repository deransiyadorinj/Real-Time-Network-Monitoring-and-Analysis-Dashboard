import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
import random
from datetime import datetime

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Real-Time Network Monitoring and Analysis Dashboard")
root.geometry("900x700")
root.configure(bg="#020617")  # ultra dark theme

# ---------------- GLOBAL STATE ----------------
state = {
    "total": 867,
    "tcp": 520,
    "udp": 300,
    "icmp": 47
}

# ---------------- STYLE (TREEVIEW) ----------------
style = ttk.Style()
style.theme_use("clam")

style.configure("Treeview",
                background="#0f172a",
                foreground="white",
                rowheight=25,
                fieldbackground="#0f172a",
                bordercolor="#f472b6",
                lightcolor="#f472b6",
                darkcolor="#f472b6")

style.configure("Treeview.Heading",
                font=("Arial", 11, "bold"),
                background="#111827",
                foreground="#f472b6")

# ---------------- TITLE ----------------
title = tk.Label(
    root,
    text="Real-Time Network Monitoring and Analysis Dashboard",
    font=("Arial", 20, "bold"),
    bg="#020617",
    fg="#f472b6"
)
title.pack(pady=15)

# ---------------- STATISTICS ----------------
def make_label(color):
    return tk.Label(root, font=("Arial", 12, "bold"),
                    bg="#020617", fg=color)

total_label = make_label("#f472b6")
tcp_label = make_label("#38bdf8")
udp_label = make_label("#f472b6")
icmp_label = make_label("#38bdf8")

total_label.pack(pady=2)
tcp_label.pack(pady=2)
udp_label.pack(pady=2)
icmp_label.pack(pady=2)

def update_labels():
    total_label.config(text=f"Total Packets: {state['total']}")
    tcp_label.config(text=f"TCP Packets: {state['tcp']}")
    udp_label.config(text=f"UDP Packets: {state['udp']}")
    icmp_label.config(text=f"ICMP Packets: {state['icmp']}")

update_labels()

# ---------------- TABLE ----------------
table = ttk.Treeview(root)
table["columns"] = ("Source", "Destination", "Protocol")
table["show"] = "headings"

table.heading("Source", text="Source IP")
table.heading("Destination", text="Destination IP")
table.heading("Protocol", text="Protocol")

table.column("Source", width=280, anchor="center")
table.column("Destination", width=280, anchor="center")
table.column("Protocol", width=150, anchor="center")

table.insert("", "end", values=("192.168.1.1", "8.8.8.8", "TCP"))
table.insert("", "end", values=("192.168.1.2", "1.1.1.1", "UDP"))
table.insert("", "end", values=("192.168.1.3", "8.8.4.4", "ICMP"))

table.pack(pady=15)

# ---------------- CHART FUNCTION ----------------
def show_chart():
    protocols = ["TCP", "UDP", "ICMP"]
    counts = [state["tcp"], state["udp"], state["icmp"]]

    plt.figure(figsize=(7, 5))
    colors = ["#38bdf8", "#f472b6", "#a78bfa"]

    plt.pie(counts, labels=protocols, autopct="%1.1f%%",
            startangle=90, colors=colors)

    plt.title("Network Protocol Distribution")
    plt.axis("equal")
    plt.show()

# ---------------- BUTTON STYLE ----------------
button_style = {
    "font": ("Arial", 11, "bold"),
    "bg": "#111827",
    "fg": "#f472b6",
    "activebackground": "#f472b6",
    "activeforeground": "#020617",
    "bd": 1,
    "highlightbackground": "#f472b6",
    "highlightthickness": 1,
    "padx": 10,
    "pady": 5
}

# ---------------- REFRESH FUNCTION ----------------
def refresh_dashboard():
    state["total"] = random.randint(800, 1200)
    state["tcp"] = random.randint(400, 700)
    state["udp"] = random.randint(100, 400)
    state["icmp"] = random.randint(20, 100)
    update_labels()

# ---------------- DATE & TIME ----------------
time_label = tk.Label(root, font=("Arial", 11),
                      bg="#020617", fg="#38bdf8")

time_label.pack(pady=5)

def update_time():
    now = datetime.now().strftime("%d-%m-%Y  %H:%M:%S")
    time_label.config(text=f"📅 {now}")
    root.after(1000, update_time)

update_time()

# ---------------- FOOTER ----------------
footer = tk.Label(
    root,
    text="Developed by Deransiya Dorin J,Cloud Architect",
    font=("Arial", 11, "bold"),
    bg="#020617",
    fg="#f472b6"
)
footer.pack(side="bottom", pady=10)

# ---------------- BUTTONS ----------------
chart_button = tk.Button(root, text="📊 Show Protocol Chart",
                         command=show_chart, **button_style)
chart_button.pack(pady=5)

refresh_button = tk.Button(root, text="🔄 Refresh Dashboard",
                           command=refresh_dashboard, **button_style)
refresh_button.pack(pady=5)

# ---------------- RUN APP ----------------
root.mainloop()