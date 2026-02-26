"""
Linear Calibration Tool — GUI for linear least-squares curve fitting (y = m*x + b).

Audit trail:
  Version: 1.0.0
  Date:    26 February 2026
  Author:  Radityo Fajar — IoT Squad
"""

import tkinter as tk
from tkinter import messagebox
import numpy as np
from scipy.optimize import curve_fit
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

def linear_model(x, m, b):
    return m * x + b

class CalibrationApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Linear Calibration Tool")
        self.resizable(True, True)
        self.minsize(820, 520)

        self.data_points: list[tuple[float, float]] = []

        self._build_ui()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------

    def _build_ui(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        left = tk.Frame(self, padx=12, pady=12)
        left.grid(row=0, column=0, sticky="ns")

        right = tk.Frame(self, padx=4, pady=4)
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(0, weight=1)
        right.columnconfigure(0, weight=1)

        self._build_left(left)
        self._build_right(right)

    def _build_left(self, parent):
        # ── Title ──────────────────────────────────────────────────────
        tk.Label(
            parent, text="Linear Calibration Tool",
            font=("Helvetica", 13, "bold")
        ).pack(anchor="w", pady=(0, 10))

        # ── Input row ─────────────────────────────────────────────────
        input_frame = tk.Frame(parent)
        input_frame.pack(anchor="w")

        tk.Label(input_frame, text="x:").grid(row=0, column=0, padx=(0, 2))
        self.entry_x = tk.Entry(input_frame, width=10)
        self.entry_x.grid(row=0, column=1, padx=(0, 10))
        self.entry_x.bind("<Return>", lambda e: self.entry_y.focus_set())

        tk.Label(input_frame, text="y:").grid(row=0, column=2, padx=(0, 2))
        self.entry_y = tk.Entry(input_frame, width=10)
        self.entry_y.grid(row=0, column=3, padx=(0, 10))
        self.entry_y.bind("<Return>", lambda e: self._add_point())

        tk.Button(
            input_frame, text="Add Point", width=10,
            command=self._add_point
        ).grid(row=0, column=4)

        # ── Data list ─────────────────────────────────────────────────
        tk.Label(parent, text="Data Points:", font=("Helvetica", 10, "bold")).pack(
            anchor="w", pady=(12, 2)
        )

        list_frame = tk.Frame(parent)
        list_frame.pack(fill="both", expand=False)

        scrollbar = tk.Scrollbar(list_frame, orient="vertical")
        self.listbox = tk.Listbox(
            list_frame,
            height=12,
            width=28,
            selectmode="single",
            yscrollcommand=scrollbar.set,
            font=("Courier", 10),
        )
        scrollbar.config(command=self.listbox.yview)
        self.listbox.pack(side="left", fill="both")
        scrollbar.pack(side="right", fill="y")

        # ── List action buttons ───────────────────────────────────────
        btn_frame = tk.Frame(parent)
        btn_frame.pack(anchor="w", pady=(4, 0))

        tk.Button(
            btn_frame, text="Remove Selected", width=14,
            command=self._remove_selected
        ).grid(row=0, column=0, padx=(0, 6))

        tk.Button(
            btn_frame, text="Clear All", width=10,
            command=self._clear_all
        ).grid(row=0, column=1)

        # ── Fit button ────────────────────────────────────────────────
        tk.Button(
            parent, text="Fit Curve", width=24,
            font=("Helvetica", 11, "bold"),
            bg="#2563EB", fg="white", activebackground="#1D4ED8",
            relief="flat", pady=6,
            command=self._fit_curve,
        ).pack(fill="x", pady=(14, 6))

        # ── Result display ────────────────────────────────────────────
        result_frame = tk.LabelFrame(parent, text="Result", padx=8, pady=8)
        result_frame.pack(fill="x", pady=(0, 4))

        self.result_var = tk.StringVar(value="—")
        tk.Label(
            result_frame, textvariable=self.result_var,
            font=("Courier", 12, "bold"), fg="#1D4ED8",
            wraplength=240, justify="left",
        ).pack(anchor="w")

        self.gradient_var = tk.StringVar(value="")
        self.offset_var = tk.StringVar(value="")

        detail_frame = tk.Frame(result_frame)
        detail_frame.pack(anchor="w", pady=(4, 0))

        tk.Label(detail_frame, text="Gradient (m):", width=14, anchor="w").grid(row=0, column=0)
        tk.Label(detail_frame, textvariable=self.gradient_var, font=("Courier", 10), fg="#374151").grid(row=0, column=1, sticky="w")

        tk.Label(detail_frame, text="Offset (b):", width=14, anchor="w").grid(row=1, column=0)
        tk.Label(detail_frame, textvariable=self.offset_var, font=("Courier", 10), fg="#374151").grid(row=1, column=1, sticky="w")

    def _build_right(self, parent):
        self.figure = Figure(figsize=(6, 4.5), dpi=96)
        self.ax = self.figure.add_subplot(111)
        self._reset_axes()

        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.draw()
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky="nsew")

        toolbar_frame = tk.Frame(parent)
        toolbar_frame.grid(row=1, column=0, sticky="ew")
        NavigationToolbar2Tk(self.canvas, toolbar_frame)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _reset_axes(self):
        self.ax.cla()
        self.ax.set_title("Scatter Plot & Fitted Line", fontsize=11)
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.grid(True, linestyle="--", alpha=0.6)
        self.ax.text(
            0.5, 0.5, "No data yet",
            transform=self.ax.transAxes,
            ha="center", va="center",
            fontsize=12, color="#9CA3AF",
        )
        self.figure.tight_layout()

    def _refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for x, y in self.data_points:
            self.listbox.insert(tk.END, f"  ({x:g}, {y:g})")

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------

    def _add_point(self):
        raw_x = self.entry_x.get().strip()
        raw_y = self.entry_y.get().strip()
        try:
            x = float(raw_x)
        except ValueError:
            messagebox.showwarning("Invalid Input", f"x value '{raw_x}' is not a valid number.")
            self.entry_x.focus_set()
            return
        try:
            y = float(raw_y)
        except ValueError:
            messagebox.showwarning("Invalid Input", f"y value '{raw_y}' is not a valid number.")
            self.entry_y.focus_set()
            return

        self.data_points.append((x, y))
        self._refresh_listbox()
        self.entry_x.delete(0, tk.END)
        self.entry_y.delete(0, tk.END)
        self.entry_x.focus_set()

    def _remove_selected(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showinfo("No Selection", "Please select a data point to remove.")
            return
        idx = selection[0]
        self.data_points.pop(idx)
        self._refresh_listbox()
        self.result_var.set("—")
        self.gradient_var.set("")
        self.offset_var.set("")
        self._reset_axes()
        self.canvas.draw()

    def _clear_all(self):
        if not self.data_points:
            return
        if messagebox.askyesno("Clear All", "Remove all data points?"):
            self.data_points.clear()
            self._refresh_listbox()
            self.result_var.set("—")
            self.gradient_var.set("")
            self.offset_var.set("")
            self._reset_axes()
            self.canvas.draw()

    def _fit_curve(self):
        if len(self.data_points) < 2:
            messagebox.showwarning(
                "Not Enough Data",
                "Please add at least 2 data points before fitting.",
            )
            return

        x_data = np.array([p[0] for p in self.data_points], dtype=float)
        y_data = np.array([p[1] for p in self.data_points], dtype=float)

        try:
            popt, _ = curve_fit(linear_model, x_data, y_data)
        except Exception as exc:
            messagebox.showerror("Fitting Error", f"curve_fit failed:\n{exc}")
            return

        m, b = popt

        # Format result equation
        sign = "+" if b >= 0 else "-"
        eq = f"y = {m:.6f} * x {sign} {abs(b):.6f}"
        self.result_var.set(eq)
        self.gradient_var.set(f"{m:.6f}")
        self.offset_var.set(f"{b:.6f}")

        # ── Update graph ──────────────────────────────────────────────
        self.ax.cla()
        self.ax.set_title("Scatter Plot & Fitted Line", fontsize=11)
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.grid(True, linestyle="--", alpha=0.6)

        # Extend x range by 10 % on each side for the fitted line
        x_min, x_max = x_data.min(), x_data.max()
        margin = (x_max - x_min) * 0.10 if x_max != x_min else 1.0
        x_line = np.linspace(x_min - margin, x_max + margin, 300)
        y_line = linear_model(x_line, m, b)

        self.ax.scatter(x_data, y_data, color="#2563EB", zorder=5, label="Data points")
        self.ax.plot(x_line, y_line, color="#DC2626", linewidth=1.8, label=f"Fit: {eq}")
        self.ax.legend(fontsize=9)

        self.figure.tight_layout()
        self.canvas.draw()


if __name__ == "__main__":
    app = CalibrationApp()
    app.mainloop()
