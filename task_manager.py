"""
Task Manager - A Beginner's First Python Application
======================================================
This program helps you manage your daily tasks.
See PROJECT.md and FEATURES.md for more information.
"""

# This is a list that holds all our tasks
# Each task is a dictionary with 'text' and 'completed' keys
tasks = []


def show_menu():
    """
    Display the main menu to the user.
    Functions that don't return anything just perform actions.
    """
    print("\n" + "="*40)
    print("📝 TASK MANAGER")
    print("="*40)
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Mark task as complete")
    print("4. Delete a task")
    print("5. Exit")
    print("="*40)


def view_tasks():
    """
    Show all tasks to the user.
    If there are no tasks, show a friendly message.
    """
    print("\n📋 Your Tasks:")
    print("-" * 40)
    
    # Check if the list is empty
    if len(tasks) == 0:
        print("No tasks yet! Add one to get started.")
        return
    
    # Loop through each task using enumerate to get both index and task
    # enumerate gives us: (0, first_task), (1, second_task), etc.
    for index, task in enumerate(tasks):
        # index starts at 0, but we show users numbers starting at 1
        task_number = index + 1
        
        # Check if task is completed to show different symbol
        if task["completed"]:
            status = "✓"  # Checkmark for completed
        else:
            status = " "  # Empty for incomplete
        
        # Print the task in a nice format
        print(f"{task_number}. [{status}] {task['text']}")
    
    print("-" * 40)


def add_task():
    """
    Add a new task to the list.
    Gets input from user and creates a task dictionary.
    """
    print("\n➕ Add New Task")
    print("-" * 40)
    
    # Get task description from user
    task_text = input("What do you need to do? ")
    
    # Make sure they actually typed something
    if task_text.strip() == "":
        print("❌ Task cannot be empty!")
        return
    
    # Create a new task dictionary
    new_task = {
        "text": task_text,
        "completed": False  # New tasks start as incomplete
    }
    
    # Add the task to our list
    tasks.append(new_task)
    
    print(f"✅ Task added: '{task_text}'")


def complete_task():
    """
    Mark a task as completed.
    Shows tasks, gets user choice, updates the task.
    """
    print("\n✓ Complete a Task")
    print("-" * 40)
    
    # First, show all tasks so user can see the numbers
    if len(tasks) == 0:
        print("No tasks to complete!")
        return
    
    view_tasks()
    
    # Get user's choice
    try:
        # input() always gives us text, so we convert to integer
        choice = int(input("\nWhich task number did you complete? "))
        
        # Convert from user's numbering (1, 2, 3...) to list index (0, 1, 2...)
        index = choice - 1
        
        # Check if the number is valid
        if index < 0 or index >= len(tasks):
            print("❌ Invalid task number!")
            return
        
        # Mark the task as completed
        tasks[index]["completed"] = True
        print(f"✅ Task {choice} marked as complete!")
        
    except ValueError:
        # This happens if user types something that's not a number
        print("❌ Please enter a valid number!")


def delete_task():
    """
    Remove a task from the list.
    Shows tasks, gets user choice, deletes the task.
    """
    print("\n🗑️  Delete a Task")
    print("-" * 40)
    
    if len(tasks) == 0:
        print("No tasks to delete!")
        return
    
    view_tasks()
    
    try:
        choice = int(input("\nWhich task number do you want to delete? "))
        index = choice - 1
        
        if index < 0 or index >= len(tasks):
            print("❌ Invalid task number!")
            return
        
        # Get the task text before deleting so we can show confirmation
        deleted_task = tasks[index]["text"]
        
        # Remove the task from the list
        tasks.pop(index)
        
        print(f"✅ Deleted: '{deleted_task}'")
        
    except ValueError:
        print("❌ Please enter a valid number!")


def main():
    """
    The main function - this is where our program starts.
    It runs a loop that keeps showing the menu until user wants to exit.
    """
    print("Welcome to Task Manager!")
    print("Let's get organized! 🎯")
    
    # This loop keeps the program running
    # We'll set this to False when user wants to exit
    running = True
    
    while running:
        show_menu()
        
        # Get user's menu choice
        choice = input("\nChoose an option (1-5): ")
        
        # Execute the appropriate function based on user's choice
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("\n👋 Thanks for using Task Manager!")
            print("Stay productive! ✨")
            running = False  # This stops the loop
        else:
            print("❌ Invalid option! Please choose 1-5.")
        
        # Pause so user can read the output before menu shows again
        if running:
            input("\nPress Enter to continue...")


# This special check ensures main() only runs when we run this file directly
# (Not when it's imported by another program)
if __name__ == "__main__":
    main()
