import os

def manage_reminders():
    file_path = "storage.txt"

    
    if not os.path.exists(file_path):
        print("No reminders found! Add some first using adder.py.")
        return

    
    with open(file_path, "r") as file:
        lines = file.readlines()

    if not lines:
        print("Your reminder list is currently empty.")
        return

   
    print("\n--- Current Reminders ---")
    for i, line in enumerate(lines):
        
        print(f"{i + 1}. {line.strip()}")
    print("--------------------------")

   
    try:
        choice = int(input("\nEnter the number to DELETE (or 0 to exit): "))
        
        if choice == 0:
            print("Exiting manager.")
            return
        
        if 1 <= choice <= len(lines):
            removed_task = lines.pop(choice - 1)
            
           
            with open(file_path, "w") as file:
                file.writelines(lines)
            
            print(f"Successfully deleted: {removed_task.strip()}")
        else:
            print("Invalid number. Please try again.")
            
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    manage_reminders()
