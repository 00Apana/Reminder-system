import time
import winsound
from datetime import datetime
from plyer import notification

print("--- Watchman Started (12-Hour Format) ---")

while True:
    # Get today's date in YYYY-MM-DD format
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Get current time in 12-hour format with AM/PM (e.g., 03:45 PM)
    now = datetime.now().strftime("%I:%M %p")
    
    # Display the current system time and date being checked
    print(f"Checking... [System Time: {now}] [Date: {today}]", end="\r")
    
    # List to store updated reminder lines
    updated_lines = [] 
    # Flag to track if an alarm was triggered
    alert_fired = False

    try:
        # Read all reminders from storage file
        with open("storage.txt", "r") as file:
            lines = file.readlines()

       
        for line in lines:
            # Skip empty lines or lines with only whitespace
            if not line.strip():
                continue
            
            # Parse the line into task, alarm time (12-hour format), reminder date, and last alert date
            parts = line.strip().split(" | ")
            if len(parts) == 3:
                # Old format: task | alarm | last_date (treat as daily)
                task, alarm, reminder_date = parts[0], parts[1], "0000-00-00"
                last_alert = parts[2]
            else:
                # New format: task | alarm | reminder_date | last_alert
                task, alarm, reminder_date, last_alert = parts
            
            # Check if current time matches alarm time AND (reminder_date is today or daily) AND it hasn't fired today
            if now == alarm and (reminder_date == today or reminder_date == "0000-00-00") and last_alert != today:
                print(f"\n🔔 ALARM TRIGGERED: {task}!") 
                # Play a beep sound (1000 Hz, 500 ms duration)
                winsound.Beep(1000, 500)
                # Send desktop notification
                notification.notify(title="Daily Task", message=task)
                
                # Update the line with today's date as last alert
                if len(parts) == 3:
                    line = f"{task} | {alarm} | {reminder_date} | {today}\n"
                else:
                    line = f"{task} | {alarm} | {reminder_date} | {today}\n"
                alert_fired = True
            
            # Add the line to updated list (with newline if not present)
            updated_lines.append(line if "\n" in line else line + "\n")

        # If an alarm was triggered, save the updated lines back to storage file
        if alert_fired:
            with open("storage.txt", "w") as file:
                file.writelines(updated_lines)
                
    except FileNotFoundError:
        # Handle missing storage file gracefully
        print("\nError: storage.txt not found. Waiting...")
    except Exception as e:
        # Handle any other unexpected errors
        print(f"\nError occurred: {e}. Continuing...")

    # Wait 30 seconds before checking again for better accuracy
    time.sleep(30)
