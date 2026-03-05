# Reminder System

A simple command-line reminder application built with Python that notifies you of tasks at specified times and dates.

## Features

- Set reminders with tasks, times (12-hour or 24-hour format), and optional dates
- Desktop notifications with beep sounds
- Daily recurring reminders (leave date blank)
- One-time dated reminders
- Command-line interface for adding, viewing, and deleting reminders
- Background monitoring that checks every 30 seconds

## Installation

1. Clone or download the project files
2. Set up a Python virtual environment (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```
3. Install dependencies:
   ```bash
   pip install plyer
   ```

## Usage

### Adding Reminders
Run the reminder adder:
```bash
python remind.py
```
Follow the prompts to enter:
- Task description
- Time (e.g., "06:40 PM" or "18:40")
- Date (e.g., "2026-03-06" or leave blank for today)

### Starting the Monitor
Run the background monitoring script (keep it running):
```bash
python brain.py
```
This will continuously check for reminders and trigger notifications.

### Managing Reminders
View and delete reminders:
```bash
python manager.py
```
Select the number of the reminder to delete, or 0 to exit.

## File Structure

- `remind.py` - Add new reminders
- `brain.py` - Background monitor that triggers notifications
- `manager.py` - View and delete existing reminders
- `storage.txt` - Text file storing reminder data
- `README.md` - This file

## Dependencies

- `plyer` - For desktop notifications
- `datetime` - Built-in Python module for time handling
- `winsound` - Built-in Windows module for beep sounds

## How It Works

1. Reminders are stored in `storage.txt` as pipe-separated values: `task | time | date | last_alert_date`
2. `brain.py` runs in a loop, checking current time/date every 30 seconds
3. When a reminder matches the current time and date (and hasn't triggered today), it:
   - Prints an alert to console
   - Plays a beep sound
   - Shows a desktop notification
   - Updates the last alert date to prevent duplicates

## Notes

- Time format is standardized to 12-hour (e.g., "11:21 PM")
- Daily reminders use date "0000-00-00"
- The monitor must be running for notifications to work
- Tested on Windows (uses `winsound` for beeps)

## License

This project is open-source. Feel free to modify and distribute.