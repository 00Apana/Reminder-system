import datetime


task = input("What is the task? ")


user_time = input("What time? (e.g., 06:40 PM or 18:40): ")

user_date = input("What date? (e.g., 2026-03-06 or leave blank for today): ").strip()

try:
    
    if any(meridiem in user_time.upper() for meridiem in ["AM", "PM"]):
      
        reminder_time = datetime.datetime.strptime(user_time, "%I:%M %p").strftime("%I:%M %p")
    else:
       
        reminder_time = datetime.datetime.strptime(user_time, "%H:%M").strftime("%I:%M %p")
    
    if user_date:
        reminder_date = datetime.datetime.strptime(user_date, "%Y-%m-%d").strftime("%Y-%m-%d")
    else:
        reminder_date = datetime.datetime.now().strftime("%Y-%m-%d")
    
   
    with open("storage.txt", "a") as file:
        file.write(f"{task} | {reminder_time} | {reminder_date} | 0000-00-00\n")
    
    print(f"✅ Confirmed! I will remind you at {reminder_time} on {reminder_date} for '{task}'.")    

except ValueError:
    print("❌ Error: Please use correct formats - time: 12-hour (06:40 PM) or 24-hour (18:40), date: YYYY-MM-DD or blank.")
