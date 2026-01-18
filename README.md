# Countdown Timer

A simple Python GUI application to manage multiple countdown timers to specific dates.

## Features

- **Multiple Countdowns**: Run several countdowns simultaneously
- **Named Timers**: Give each countdown a custom label
- **Live Updates**: Displays days, hours, minutes, and seconds updating in real-time
- **Easy to Use**: Simple interface to add and remove countdowns

## Requirements

- Python 3.x
- tkinter (included in Python standard library)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/countdown.git
   cd countdown
   ```

2. No additional dependencies needed!

## Usage

Run the application:

```bash
python countdown.py
```

### Adding a Countdown

1. Click the **"+ Add Countdown"** button
2. Enter a name for your countdown (e.g., "Birthday", "Project Deadline")
3. Set the target date (year, month, day)
4. Set the target time (hour, minute)
5. Click **"Add"**

### Removing a Countdown

Click the **"X"** button on any countdown to remove it.

## Screenshot

```
+------------------------------------------+
|  Countdown Timer           [+ Add]       |
+------------------------------------------+
|                                          |
|  Birthday                           [X]  |
|  Target: 2026-06-15 00:00               |
|  148 days, 05:32:17                     |
|                                          |
|  Project Deadline                   [X]  |
|  Target: 2026-02-01 09:00               |
|  13 days, 14:32:17                      |
|                                          |
+------------------------------------------+
```

## License

MIT License - Feel free to use and modify as needed.
