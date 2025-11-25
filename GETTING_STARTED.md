# Getting Started Guide

## How to Run Your Task Manager

### Step 1: Open Terminal
Navigate to the project folder:
```bash
cd /home/claude/task-manager
```

### Step 2: Run the Program
```bash
python task_manager.py
```

### Step 3: Interact with the App
- Type numbers 1-5 to choose menu options
- Follow the prompts
- Press Enter when asked

## Experiments to Try

### Experiment 1: Add Some Tasks
1. Run the program
2. Choose option 2 (Add task)
3. Type: "Learn Python basics"
4. Add a few more tasks
5. Choose option 1 to see your list

### Experiment 2: Complete Tasks
1. View your tasks (option 1)
2. Choose option 3 (Complete)
3. Enter a task number
4. View tasks again to see the checkmark!

### Experiment 3: Break It (To Learn!)
Try these to see how the program handles problems:
- Try to complete task #99 (doesn't exist)
- Try typing "abc" when it asks for a number
- Try adding an empty task
- Notice how the program doesn't crash - it shows error messages!

## Understanding the Code

### Start Here:
1. Open `task_manager.py`
2. Find the `main()` function at the bottom
3. Read from line 1 of `main()` - this is where execution starts

### Follow the Flow:
```
main() 
  ↓
show_menu() (displays options)
  ↓
Get user input
  ↓
Call appropriate function (view_tasks, add_task, etc.)
  ↓
Loop back to show_menu()
```

### Key Sections to Study:

**Lines 8-9**: The `tasks` list where everything is stored
```python
tasks = []
```

**Lines 13-23**: The menu function - shows options
```python
def show_menu():
    # Notice how functions group related code
```

**Lines 26-47**: Loop through tasks
```python
for index, task in enumerate(tasks):
    # This is how we process each item
```

**Lines 92-116**: Error handling with try/except
```python
try:
    choice = int(input(...))
except ValueError:
    # Catches errors gracefully
```

## Modify the Code

### Easy Modifications:

**Change the emojis:**
Find line 18: `print("📝 TASK MANAGER")`
Change to: `print("🚀 MY AWESOME TASKS")`

**Add a feature:**
Try adding task priorities! Modify the task dictionary:
```python
new_task = {
    "text": task_text,
    "completed": False,
    "priority": "normal"  # Add this!
}
```

**Change colors (if your terminal supports it):**
Add at the top:
```python
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'

# Then use:
print(f"{GREEN}✅ Task added!{RESET}")
```

## Common Questions

**Q: Why does counting start at 0?**
A: In programming, lists are "zero-indexed." The first item is at position 0. We convert to human-friendly 1-based numbering when showing to users.

**Q: What are those triple quotes (""") ?**
A: Those are docstrings - special comments that explain what functions do. They're documentation!

**Q: Why use dictionaries for tasks instead of just strings?**
A: Dictionaries let us store multiple pieces of information about each task (text AND completion status). This makes the program more powerful.

**Q: What if I want to save tasks between runs?**
A: Great question! That requires file I/O (input/output). That's lesson #2! For now, tasks reset when the program ends.

## Next Steps

Once you're comfortable with this app:
1. Add new features (priorities, due dates, categories)
2. Learn about file saving (persistence)
3. Build a GUI version (graphical interface)
4. Create a web version with HTML/CSS/JavaScript

## Debugging Tips

**Program won't run?**
- Check for typos
- Make sure indentation is consistent (Python is picky!)
- Read the error message - it tells you the line number

**Unexpected behavior?**
- Add `print()` statements to see what's happening
- Check your if/elif/else logic
- Verify list indices (remember: 0-based!)

## Resources

- Python Documentation: https://docs.python.org/3/
- Need help? Read the error message carefully - it's usually very helpful!
- Experiment! You can't break anything permanently.

---

**Remember:** Every expert was once a beginner. The fact that you're reading this means you're already on your way! 🌟
