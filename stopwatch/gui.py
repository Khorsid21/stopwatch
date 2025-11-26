from __future__ import annotations
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv
from stopwatch.core import Stopwatch, format_hhmmss_ms

REFRESH_MS = 50  # UI refresh interval

class StopwatchGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Stopwatch")
        self.geometry("480x560")
        self.resizable(False, False)

# 🧩 ADD YOUR ICON HERE
        # If you have an icon.ico file (best for Windows)
        try:
            self.iconbitmap("icon.ico")
        except Exception:
            # For PNG or fallback cross-platform icons
            try:
                icon = tk.PhotoImage(file="icon.png")
                self.iconphoto(False, icon)
            except Exception:
                print("⚠️ No icon found or invalid format — skipping icon setup.")
                
        self.sw = Stopwatch()

        # Time display
        self.time_var = tk.StringVar(value="00:00:00.000")
        lbl = ttk.Label(self, textvariable=self.time_var, font=("Consolas", 36, "bold"))
        lbl.pack(pady=18)

        # Buttons
        btns = ttk.Frame(self)
        btns.pack(pady=10)
        self.start_btn = ttk.Button(btns, text="Start", command=self.on_start)
        self.stop_btn  = ttk.Button(btns, text="Stop",  command=self.on_stop)
        self.lap_btn   = ttk.Button(btns, text="Lap",   command=self.on_lap)
        self.reset_btn = ttk.Button(btns, text="Reset", command=self.on_reset)
        self.export_btn= ttk.Button(btns, text="Export CSV", command=self.on_export)

        self.start_btn.grid(row=0, column=0, padx=6)
        self.stop_btn.grid(row=0, column=1, padx=6)
        self.lap_btn.grid(row=0, column=2, padx=6)
        self.reset_btn.grid(row=0, column=3, padx=6)
        self.export_btn.grid(row=0, column=4, padx=6)

        # Laps table
        cols = ("#","Lap","Total")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=16)
        for c, w in zip(cols, (40, 120, 120)):
            self.tree.heading(c, text=c)
            self.tree.column(c, width=w, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=False, padx=16, pady=12)

        # Status
        self.status = tk.StringVar(value="Ready")
        stbar = ttk.Label(self, textvariable=self.status, relief=tk.SUNKEN, anchor="w")
        stbar.pack(fill=tk.X, side=tk.BOTTOM)

        # Keyboard shortcuts
        self.bind("<space>", lambda e: self.toggle_start_stop())
        self.bind("<Return>", lambda e: self.on_lap())
        self.bind("<Escape>", lambda e: self.on_reset())

        self.after(REFRESH_MS, self.update_loop)

    def update_loop(self):
        self.time_var.set(self.sw.elapsed_str())
        self.after(REFRESH_MS, self.update_loop)

    def toggle_start_stop(self):
        if self.sw.running:
            self.on_stop()
        else:
            self.on_start()

    def on_start(self):
        self.sw.start()
        self.status.set("Running…")

    def on_stop(self):
        self.sw.stop()
        self.status.set("Paused")

    def on_lap(self):
        lap = self.sw.lap()
        rows = self.sw.lap_table()
        n, lap_str, tot_str = rows[-1]
        self.tree.insert("", "end", values=(n, lap_str, tot_str))
        self.status.set(f"Lap {n}: {format_hhmmss_ms(lap)}")

    def on_reset(self):
        if messagebox.askyesno("Reset", "Clear time and laps?"):
            self.sw.reset()
            for i in self.tree.get_children():
                self.tree.delete(i)
            self.status.set("Reset")

    def on_export(self):
        if not self.tree.get_children():
            messagebox.showinfo("Export", "No laps to export.")
            return
        f = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV","*.csv")], initialfile="laps.csv")
        if not f: return
        with open(f, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["Lap #","Lap Time","Total Time"])
            for item in self.tree.get_children():
                w.writerow(self.tree.item(item)["values"])
        messagebox.showinfo("Export", f"Saved {f}")

def main():
    app = StopwatchGUI()
    app.mainloop()

if __name__ == "__main__":
    main()
