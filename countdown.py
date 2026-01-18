#!/usr/bin/env python3
"""
Countdown Timer Application
A GUI application to manage multiple countdown timers to specific dates.
Designed with a minimalistic macOS-inspired aesthetic.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from typing import Dict, List, Optional
import json
import os
import subprocess

# Data file path (same directory as script)
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "countdowns.json")


def is_dark_mode() -> bool:
    """Detect if macOS is in dark mode."""
    try:
        result = subprocess.run(
            ["defaults", "read", "-g", "AppleInterfaceStyle"],
            capture_output=True, text=True
        )
        return result.stdout.strip().lower() == "dark"
    except Exception:
        return False


class Theme:
    """Color theme based on system appearance."""

    def __init__(self, dark: bool = False):
        self.is_dark = dark
        if dark:
            self.bg = "#1e1e1e"
            self.bg_secondary = "#2d2d2d"
            self.bg_hover = "#3d3d3d"
            self.text = "#ffffff"
            self.text_secondary = "#8e8e93"
            self.accent = "#0a84ff"
            self.success = "#30d158"
            self.border = "#3d3d3d"
        else:
            self.bg = "#f5f5f7"
            self.bg_secondary = "#ffffff"
            self.bg_hover = "#e5e5e5"
            self.text = "#1d1d1f"
            self.text_secondary = "#86868b"
            self.accent = "#007aff"
            self.success = "#34c759"
            self.border = "#d2d2d7"


class RoundButton(tk.Canvas):
    """A round button using Canvas."""

    def __init__(self, parent, text, command, theme, size=36):
        super().__init__(parent, width=size, height=size,
                         bg=theme.bg, highlightthickness=0)
        self.command = command
        self.theme = theme
        self.size = size

        # Draw circle
        self.oval = self.create_oval(
            2, 2, size-2, size-2,
            fill=theme.accent, outline=""
        )

        # Draw text
        self.text_id = self.create_text(
            size//2, size//2,
            text=text,
            font=("SF Pro Text", 18, "bold"),
            fill="#ffffff"
        )

        self.bind("<Button-1>", lambda e: self.command())
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.config(cursor="hand2")

    def _on_enter(self, event):
        # Slightly lighter on hover
        self.itemconfig(self.oval, fill="#3395ff")

    def _on_leave(self, event):
        self.itemconfig(self.oval, fill=self.theme.accent)

    def update_theme(self, theme):
        self.theme = theme
        self.configure(bg=theme.bg)
        self.itemconfig(self.oval, fill=theme.accent)


class AddCountdownDialog(tk.Toplevel):
    """Dialog window for adding a new countdown."""

    def __init__(self, parent, theme: Theme):
        super().__init__(parent)
        self.title("New Countdown")
        self.result = None
        self.theme = theme

        self.transient(parent)
        self.grab_set()

        self.configure(bg=theme.bg)
        self.geometry("320x280")
        self.resizable(False, False)

        self._create_widgets()
        self._center_window()

    def _center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - self.winfo_width()) // 2
        y = (self.winfo_screenheight() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")

    def _create_widgets(self):
        theme = self.theme

        main_frame = tk.Frame(self, bg=theme.bg, padx=24, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        tk.Label(
            main_frame, text="New Countdown",
            font=("SF Pro Display", 18, "bold"),
            bg=theme.bg, fg=theme.text
        ).pack(anchor=tk.W, pady=(0, 16))

        # Name field
        tk.Label(
            main_frame, text="Name",
            font=("SF Pro Text", 12),
            bg=theme.bg, fg=theme.text_secondary
        ).pack(anchor=tk.W)

        self.name_entry = tk.Entry(
            main_frame, font=("SF Pro Text", 14),
            bg=theme.bg_secondary, fg=theme.text,
            insertbackground=theme.text,
            relief=tk.FLAT, highlightthickness=1,
            highlightbackground=theme.border,
            highlightcolor=theme.accent
        )
        self.name_entry.pack(fill=tk.X, pady=(4, 16), ipady=8)

        # Date field
        tk.Label(
            main_frame, text="Date",
            font=("SF Pro Text", 12),
            bg=theme.bg, fg=theme.text_secondary
        ).pack(anchor=tk.W)

        date_frame = tk.Frame(main_frame, bg=theme.bg)
        date_frame.pack(fill=tk.X, pady=(4, 16))

        entry_style = {
            "font": ("SF Pro Text", 14),
            "bg": theme.bg_secondary,
            "fg": theme.text,
            "insertbackground": theme.text,
            "relief": tk.FLAT,
            "highlightthickness": 1,
            "highlightbackground": theme.border,
            "highlightcolor": theme.accent,
            "width": 6
        }

        self.year_entry = tk.Entry(date_frame, **entry_style)
        self.year_entry.pack(side=tk.LEFT, ipady=8)
        self.year_entry.insert(0, str(datetime.now().year))

        tk.Label(date_frame, text="/", font=("SF Pro Text", 14),
                 bg=theme.bg, fg=theme.text_secondary).pack(side=tk.LEFT, padx=6)

        self.month_entry = tk.Entry(date_frame, **{**entry_style, "width": 4})
        self.month_entry.pack(side=tk.LEFT, ipady=8)
        self.month_entry.insert(0, f"{datetime.now().month:02d}")

        tk.Label(date_frame, text="/", font=("SF Pro Text", 14),
                 bg=theme.bg, fg=theme.text_secondary).pack(side=tk.LEFT, padx=6)

        self.day_entry = tk.Entry(date_frame, **{**entry_style, "width": 4})
        self.day_entry.pack(side=tk.LEFT, ipady=8)
        self.day_entry.insert(0, f"{datetime.now().day:02d}")

        tk.Label(date_frame, text="at", font=("SF Pro Text", 14),
                 bg=theme.bg, fg=theme.text_secondary).pack(side=tk.LEFT, padx=12)

        self.hour_entry = tk.Entry(date_frame, **{**entry_style, "width": 4})
        self.hour_entry.pack(side=tk.LEFT, ipady=8)
        self.hour_entry.insert(0, "00")

        tk.Label(date_frame, text=":", font=("SF Pro Text", 14),
                 bg=theme.bg, fg=theme.text_secondary).pack(side=tk.LEFT, padx=4)

        self.minute_entry = tk.Entry(date_frame, **{**entry_style, "width": 4})
        self.minute_entry.pack(side=tk.LEFT, ipady=8)
        self.minute_entry.insert(0, "00")

        # Buttons
        btn_frame = tk.Frame(main_frame, bg=theme.bg)
        btn_frame.pack(fill=tk.X, pady=(8, 0))

        cancel_btn = tk.Label(
            btn_frame, text="Cancel",
            font=("SF Pro Text", 14),
            bg=theme.bg, fg=theme.accent,
            cursor="hand2"
        )
        cancel_btn.pack(side=tk.LEFT)
        cancel_btn.bind("<Button-1>", lambda e: self.destroy())

        add_btn = tk.Frame(btn_frame, bg=theme.accent, padx=20, pady=8)
        add_btn.pack(side=tk.RIGHT)
        add_label = tk.Label(
            add_btn, text="Add",
            font=("SF Pro Text", 14, "bold"),
            bg=theme.accent, fg="#ffffff",
            cursor="hand2"
        )
        add_label.pack()
        add_btn.bind("<Button-1>", lambda e: self._on_add())
        add_label.bind("<Button-1>", lambda e: self._on_add())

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


class CountdownWidget(tk.Frame):
    """Widget displaying a single countdown with minimalistic design."""

    def __init__(self, parent, name: str, target: datetime, on_remove, theme: Theme):
        super().__init__(parent, bg=theme.bg_secondary)
        self.name = name
        self.target = target
        self.on_remove = on_remove
        self.completed = False
        self.theme = theme
        self.labels: List[tk.Label] = []
        self.frames: List[tk.Frame] = []

        self._create_widgets()

    def _create_widgets(self):
        theme = self.theme

        # Card padding
        self.inner = tk.Frame(self, bg=theme.bg_secondary, padx=20, pady=16)
        self.inner.pack(fill=tk.BOTH, expand=True)
        self.frames.append(self.inner)

        # Top row: name and delete button
        top_frame = tk.Frame(self.inner, bg=theme.bg_secondary)
        top_frame.pack(fill=tk.X)
        self.frames.append(top_frame)

        self.name_label = tk.Label(
            top_frame, text=self.name,
            font=("SF Pro Display", 16, "bold"),
            bg=theme.bg_secondary, fg=theme.text
        )
        self.name_label.pack(side=tk.LEFT)
        self.labels.append(self.name_label)

        # Subtle delete button
        self.delete_btn = tk.Label(
            top_frame, text="×",
            font=("SF Pro Text", 20),
            bg=theme.bg_secondary, fg=theme.text_secondary,
            cursor="hand2"
        )
        self.delete_btn.pack(side=tk.RIGHT)
        self.delete_btn.bind("<Button-1>", lambda e: self.on_remove())
        self.delete_btn.bind("<Enter>", lambda e: self.delete_btn.config(fg=self.theme.text))
        self.delete_btn.bind("<Leave>", lambda e: self.delete_btn.config(fg=self.theme.text_secondary))

        # Target date (subtle)
        target_str = self.target.strftime("%b %d, %Y at %H:%M")
        self.target_label = tk.Label(
            self.inner, text=target_str,
            font=("SF Pro Text", 12),
            bg=theme.bg_secondary, fg=theme.text_secondary
        )
        self.target_label.pack(anchor=tk.W, pady=(2, 12))
        self.labels.append(self.target_label)

        # Countdown display - large and prominent
        self.time_frame = tk.Frame(self.inner, bg=theme.bg_secondary)
        self.time_frame.pack(anchor=tk.W)
        self.frames.append(self.time_frame)

        self.countdown_parts = {}
        self.unit_labels = {}
        units = [("days", "days"), ("hours", "hrs"), ("minutes", "min"), ("seconds", "sec")]

        for i, (key, label) in enumerate(units):
            unit_frame = tk.Frame(self.time_frame, bg=theme.bg_secondary)
            unit_frame.pack(side=tk.LEFT, padx=(0, 16) if i < 3 else 0)
            self.frames.append(unit_frame)

            value_label = tk.Label(
                unit_frame, text="00",
                font=("SF Pro Display", 32, "bold"),
                bg=theme.bg_secondary, fg=theme.text
            )
            value_label.pack()

            unit_label = tk.Label(
                unit_frame, text=label,
                font=("SF Pro Text", 11),
                bg=theme.bg_secondary, fg=theme.text_secondary
            )
            unit_label.pack()

            self.countdown_parts[key] = value_label
            self.unit_labels[key] = unit_label
            self.labels.append(value_label)
            self.labels.append(unit_label)

    def update_theme(self, theme: Theme):
        """Update widget colors for new theme."""
        self.theme = theme
        self.configure(bg=theme.bg_secondary)

        for frame in self.frames:
            frame.configure(bg=theme.bg_secondary)

        self.name_label.configure(bg=theme.bg_secondary, fg=theme.text if not self.completed else theme.success)
        self.target_label.configure(bg=theme.bg_secondary, fg=theme.text_secondary)
        self.delete_btn.configure(bg=theme.bg_secondary, fg=theme.text_secondary)

        for key, label in self.countdown_parts.items():
            label.configure(bg=theme.bg_secondary, fg=theme.text if not self.completed else theme.success)

        for key, label in self.unit_labels.items():
            label.configure(bg=theme.bg_secondary, fg=theme.text_secondary)

    def update_display(self):
        """Update the countdown display."""
        theme = self.theme
        now = datetime.now()
        remaining = self.target - now

        if remaining.total_seconds() <= 0:
            for key, label in self.countdown_parts.items():
                label.config(text="00", fg=theme.success)
            self.name_label.config(fg=theme.success)
            self.completed = True
            return

        total_seconds = int(remaining.total_seconds())
        days = total_seconds // 86400
        hours = (total_seconds % 86400) // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        self.countdown_parts["days"].config(text=f"{days:02d}")
        self.countdown_parts["hours"].config(text=f"{hours:02d}")
        self.countdown_parts["minutes"].config(text=f"{minutes:02d}")
        self.countdown_parts["seconds"].config(text=f"{seconds:02d}")


class CountdownApp(tk.Tk):
    """Main countdown application window."""

    def __init__(self):
        super().__init__()

        self.current_dark_mode = is_dark_mode()
        self.theme = Theme(dark=self.current_dark_mode)

        self.title("Countdown")
        self.geometry("420x520")
        self.minsize(380, 400)
        self.configure(bg=self.theme.bg)

        self.countdowns: Dict[int, CountdownWidget] = {}
        self.countdown_id = 0

        # Store references for theme updates
        self.theme_widgets: List[tk.Widget] = []

        self._create_widgets()
        self._load_data()
        self._start_update_loop()
        self._start_theme_monitor()

    def _create_widgets(self):
        theme = self.theme

        # Header
        self.header_frame = tk.Frame(self, bg=theme.bg, padx=20, pady=16)
        self.header_frame.pack(fill=tk.X)

        self.title_label = tk.Label(
            self.header_frame, text="Countdown",
            font=("SF Pro Display", 28, "bold"),
            bg=theme.bg, fg=theme.text
        )
        self.title_label.pack(side=tk.LEFT)

        # Round add button
        self.add_btn = RoundButton(
            self.header_frame, "+", self._add_countdown, theme, size=36
        )
        self.add_btn.pack(side=tk.RIGHT)

        # Scrollable countdown area
        self.container = tk.Frame(self, bg=theme.bg)
        self.container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        # Create canvas with scrollbar
        self.canvas = tk.Canvas(self.container, bg=theme.bg, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.container, orient=tk.VERTICAL, command=self.canvas.yview)

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.countdown_frame = tk.Frame(self.canvas, bg=theme.bg)

        # Create window in canvas
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.countdown_frame, anchor=tk.NW
        )

        # Pack scrollbar and canvas
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Configure scroll region when frame changes
        self.countdown_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Bind mousewheel scrolling
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Empty state message
        self.empty_label = tk.Label(
            self.countdown_frame,
            text="No countdowns yet\nTap + to create one",
            font=("SF Pro Text", 16),
            bg=theme.bg, fg=theme.text_secondary,
            justify=tk.CENTER
        )
        self.empty_label.pack(pady=80)

    def _on_frame_configure(self, event):
        """Update scroll region when frame size changes."""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        """Update frame width when canvas size changes."""
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling."""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _start_theme_monitor(self):
        """Monitor for system theme changes."""
        self._check_theme()

    def _check_theme(self):
        """Check if system theme has changed and update if needed."""
        new_dark_mode = is_dark_mode()
        if new_dark_mode != self.current_dark_mode:
            self.current_dark_mode = new_dark_mode
            self.theme = Theme(dark=new_dark_mode)
            self._apply_theme()

        # Check again in 2 seconds
        self.after(2000, self._check_theme)

    def _apply_theme(self):
        """Apply current theme to all widgets."""
        theme = self.theme

        # Update main window
        self.configure(bg=theme.bg)

        # Update header
        self.header_frame.configure(bg=theme.bg)
        self.title_label.configure(bg=theme.bg, fg=theme.text)
        self.add_btn.update_theme(theme)

        # Update container and canvas
        self.container.configure(bg=theme.bg)
        self.canvas.configure(bg=theme.bg)
        self.countdown_frame.configure(bg=theme.bg)

        # Update empty label
        self.empty_label.configure(bg=theme.bg, fg=theme.text_secondary)

        # Update all countdown widgets
        for widget in self.countdowns.values():
            widget.update_theme(theme)

    def _add_countdown(self):
        """Open dialog to add a new countdown."""
        dialog = AddCountdownDialog(self, self.theme)
        self.wait_window(dialog)

        if dialog.result:
            name, target = dialog.result
            self._create_countdown_widget(name, target)

    def _create_countdown_widget(self, name: str, target: datetime, save: bool = True):
        """Create and display a new countdown widget."""
        # Hide empty message
        self.empty_label.pack_forget()

        countdown_id = self.countdown_id
        self.countdown_id += 1

        def remove_callback():
            self._remove_countdown(countdown_id)

        widget = CountdownWidget(
            self.countdown_frame, name, target, remove_callback, self.theme
        )
        widget.pack(fill=tk.X, pady=(0, 12))

        self.countdowns[countdown_id] = widget
        widget.update_display()

        # Update scroll region after adding widget
        self.countdown_frame.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

        if save:
            self._save_data()

    def _remove_countdown(self, countdown_id: int):
        """Remove a countdown by its ID."""
        if countdown_id in self.countdowns:
            widget = self.countdowns.pop(countdown_id)
            widget.destroy()

            # Show empty message if no countdowns left
            if not self.countdowns:
                self.empty_label.pack(pady=80)

            # Update scroll region
            self.countdown_frame.update_idletasks()
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))

            self._save_data()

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

    def _save_data(self):
        """Save countdowns to JSON file."""
        data = []
        for widget in self.countdowns.values():
            data.append({
                "name": widget.name,
                "target": widget.target.isoformat()
            })
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=2)

    def _load_data(self):
        """Load countdowns from JSON file."""
        if not os.path.exists(DATA_FILE):
            return
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
            for item in data:
                name = item["name"]
                target = datetime.fromisoformat(item["target"])
                self._create_countdown_widget(name, target, save=False)
        except (json.JSONDecodeError, KeyError, ValueError):
            pass  # Ignore corrupted data


def main():
    app = CountdownApp()
    app.mainloop()


if __name__ == "__main__":
    main()
