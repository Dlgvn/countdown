# Countdown Timer

A minimalistic Python GUI application to manage multiple countdown timers, inspired by macOS Clock app design.

## Features

- **Multiple Countdowns**: Run several countdowns simultaneously
- **Named Timers**: Give each countdown a custom label
- **Live Updates**: Displays days, hours, minutes, and seconds updating in real-time
- **Data Persistence**: Countdowns are automatically saved and restored when you reopen the app
- **Dark/Light Mode**: Automatically detects macOS appearance and updates theme in real-time
- **Minimalistic Design**: Clean, macOS-inspired UI with large readable countdown numbers
- **Easy to Use**: Simple interface with round add button and subtle delete controls

## Requirements

- Python 3.x
- macOS (for automatic dark/light mode detection)
- tkinter (included in Python standard library)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Dlgvn/countdown.git
   cd countdown
   ```

2. No additional dependencies needed!

## Usage

Run the application:

```bash
python countdown.py
```

### Adding a Countdown

1. Click the round **"+"** button in the top right
2. Enter a name for your countdown (e.g., "Birthday", "Project Deadline")
3. Set the target date (year/month/day)
4. Set the target time (hour:minute)
5. Click **"Add"**

### Removing a Countdown

Hover over any countdown and click the **"×"** button to remove it.

### Theme

The app automatically matches your macOS appearance setting:
- **Light Mode**: Clean white cards on light gray background
- **Dark Mode**: Dark gray cards on dark background

Change your system appearance in **System Settings > Appearance** and the app updates automatically.

## Screenshot

```
+------------------------------------------+
|  Countdown                          (+)  |
+------------------------------------------+
|                                          |
|  ┌────────────────────────────────────┐  |
|  │  Birthday                       ×  │  |
|  │  Jun 15, 2026 at 00:00             │  |
|  │                                    │  |
|  │  148      05       32       17     │  |
|  │  days     hrs      min      sec    │  |
|  └────────────────────────────────────┘  |
|                                          |
|  ┌────────────────────────────────────┐  |
|  │  Project Deadline               ×  │  |
|  │  Feb 01, 2026 at 09:00             │  |
|  │                                    │  |
|  │  13       14       32       17     │  |
|  │  days     hrs      min      sec    │  |
|  └────────────────────────────────────┘  |
|                                          |
+------------------------------------------+
```

## Data Storage

Countdowns are saved to `countdowns.json` in the app directory. This file is automatically created when you add your first countdown.

## License

MIT License - Feel free to use and modify as needed.
