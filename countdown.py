#!/usr/bin/env python3
"""
Countdown Timer Application
A GUI application to manage multiple countdown timers to specific dates.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from typing import Dict, Any


class AddCountdownDialog(tk.Toplevel):
    """Dialog window for adding a new countdown."""

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Add Countdown")
        self.result = None

        self.transient(parent)
        self.grab_set()

        self.geometry("300x250")
        self.resizable(False, False)

        self._create_widgets()
        self._center_window()

    def _center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - self.winfo_width()) // 2
        y = (self.winfo_screenheight() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")

    def _create_widgets(self):
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Name field
        ttk.Label(main_frame, text="Countdown Name:").pack(anchor=tk.W)
        self.name_entry = ttk.Entry(main_frame, width=30)
        self.name_entry.pack(fill=tk.X, pady=(0, 10))

        # Date fields
        ttk.Label(main_frame, text="Target Date (YYYY-MM-DD):").pack(anchor=tk.W)
        date_frame = ttk.Frame(main_frame)
        date_frame.pack(fill=tk.X, pady=(0, 10))

        self.year_entry = ttk.Entry(date_frame, width=6)
        self.year_entry.pack(side=tk.LEFT)
        self.year_entry.insert(0, str(datetime.now().year))

        ttk.Label(date_frame, text="-").pack(side=tk.LEFT, padx=2)

        self.month_entry = ttk.Entry(date_frame, width=4)
        self.month_entry.pack(side=tk.LEFT)
        self.month_entry.insert(0, f"{datetime.now().month:02d}")

        ttk.Label(date_frame, text="-").pack(side=tk.LEFT, padx=2)

        self.day_entry = ttk.Entry(date_frame, width=4)
        self.day_entry.pack(side=tk.LEFT)
        self.day_entry.insert(0, f"{datetime.now().day:02d}")

        # Time fields
        ttk.Label(main_frame, text="Target Time (HH:MM):").pack(anchor=tk.W)
        time_frame = ttk.Frame(main_frame)
        time_frame.pack(fill=tk.X, pady=(0, 15))

        self.hour_entry = ttk.Entry(time_frame, width=4)
        self.hour_entry.pack(side=tk.LEFT)
        self.hour_entry.insert(0, "00")

        ttk.Label(time_frame, text=":").pack(side=tk.LEFT, padx=2)

        self.minute_entry = ttk.Entry(time_frame, width=4)
        self.minute_entry.pack(side=tk.LEFT)
        self.minute_entry.insert(0, "00")

        # Buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X)

        ttk.Button(btn_frame, text="Cancel", command=self.destroy).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(btn_frame, text="Add", command=self._on_add).pack(side=tk.RIGHT)

        self.name_entry.focus_set()
        self.bind("<Return>", lambda e: self._on_add())
        self.bind("<Escape>", lambda e: self.destroy())

    def _on_add(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Please enter a countdown name.", parent=self)
            return

        try:
            year = int(self.year_entry.get())
            month = int(self.month_entry.get())
            day = int(self.day_entry.get())
            hour = int(self.hour_entry.get())
            minute = int(self.minute_entry.get())

            target = datetime(year, month, day, hour, minute, 0)
            self.result = (name, target)
            self.destroy()
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid date/time: {e}", parent=self)


class CountdownWidget(ttk.Frame):
    """Widget displaying a single countdown."""

    def __init__(self, parent, name: str, target: datetime, on_remove):
        super().__init__(parent, relief="solid", borderwidth=1)
        self.name = name
        self.target = target
        self.on_remove = on_remove
        self.completed = False

        self._create_widgets()

    def _create_widgets(self):
        inner_frame = ttk.Frame(self, padding="10")
        inner_frame.pack(fill=tk.BOTH, expand=True)

        # Header with name and remove button
        header_frame = ttk.Frame(inner_frame)
        header_frame.pack(fill=tk.X)

        self.name_label = ttk.Label(
            header_frame,
            text=self.name,
            font=("Helvetica", 14, "bold")
        )
        self.name_label.pack(side=tk.LEFT)

        remove_btn = ttk.Button(
            header_frame,
            text="X",
            width=3,
            command=self.on_remove
        )
        remove_btn.pack(side=tk.RIGHT)

        # Target date display
        target_str = self.target.strftime("%Y-%m-%d %H:%M")
        self.target_label = ttk.Label(
            inner_frame,
            text=f"Target: {target_str}",
            font=("Helvetica", 10)
        )
        self.target_label.pack(anchor=tk.W, pady=(5, 0))

        # Countdown display
        self.countdown_label = ttk.Label(
            inner_frame,
            text="Calculating...",
            font=("Helvetica", 18)
        )
        self.countdown_label.pack(anchor=tk.W, pady=(5, 0))

    def update_display(self):
        """Update the countdown display."""
        now = datetime.now()
        remaining = self.target - now

        if remaining.total_seconds() <= 0:
            self.countdown_label.config(text="Completed!", foreground="green")
            self.completed = True
            return

        total_seconds = int(remaining.total_seconds())
        days = total_seconds // 86400
        hours = (total_seconds % 86400) // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        time_str = f"{days} days, {hours:02d}:{minutes:02d}:{seconds:02d}"
        self.countdown_label.config(text=time_str, foreground="black")


class CountdownApp(tk.Tk):
    """Main countdown application window."""

    def __init__(self):
        super().__init__()

        self.title("Countdown Timer")
        self.geometry("400x500")
        self.minsize(350, 300)

        self.countdowns: Dict[int, CountdownWidget] = {}
        self.countdown_id = 0

        self._create_widgets()
        self._start_update_loop()

    def _create_widgets(self):
        # Header
        header_frame = ttk.Frame(self, padding="10")
        header_frame.pack(fill=tk.X)

        ttk.Label(
            header_frame,
            text="Countdown Timer",
            font=("Helvetica", 20, "bold")
        ).pack(side=tk.LEFT)

        ttk.Button(
            header_frame,
            text="+ Add Countdown",
            command=self._add_countdown
        ).pack(side=tk.RIGHT)

        # Separator
        ttk.Separator(self, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=10)

        # Scrollable countdown area
        container = ttk.Frame(self)
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        canvas = tk.Canvas(container, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=canvas.yview)

        self.countdown_frame = ttk.Frame(canvas)
        self.countdown_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.countdown_frame, anchor=tk.NW)
        canvas.configure(yscrollcommand=scrollbar.set)

        # Bind mousewheel scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.canvas = canvas

        # Empty state message
        self.empty_label = ttk.Label(
            self.countdown_frame,
            text="No countdowns yet.\nClick '+ Add Countdown' to create one.",
            font=("Helvetica", 12),
            justify=tk.CENTER
        )
        self.empty_label.pack(pady=50)

    def _add_countdown(self):
        """Open dialog to add a new countdown."""
        dialog = AddCountdownDialog(self)
        self.wait_window(dialog)

        if dialog.result:
            name, target = dialog.result
            self._create_countdown_widget(name, target)

    def _create_countdown_widget(self, name: str, target: datetime):
        """Create and display a new countdown widget."""
        # Hide empty message
        self.empty_label.pack_forget()

        countdown_id = self.countdown_id
        self.countdown_id += 1

        def remove_callback():
            self._remove_countdown(countdown_id)

        widget = CountdownWidget(self.countdown_frame, name, target, remove_callback)
        widget.pack(fill=tk.X, pady=(0, 10))

        self.countdowns[countdown_id] = widget
        widget.update_display()

    def _remove_countdown(self, countdown_id: int):
        """Remove a countdown by its ID."""
        if countdown_id in self.countdowns:
            widget = self.countdowns.pop(countdown_id)
            widget.destroy()

            # Show empty message if no countdowns left
            if not self.countdowns:
                self.empty_label.pack(pady=50)

    def _start_update_loop(self):
        """Start the update loop to refresh countdown displays."""
        self._update_all()

    def _update_all(self):
        """Update all countdown displays."""
        for widget in self.countdowns.values():
            if not widget.completed:
                widget.update_display()

        # Schedule next update in 1 second
        self.after(1000, self._update_all)


def main():
    app = CountdownApp()
    app.mainloop()


if __name__ == "__main__":
    main()
