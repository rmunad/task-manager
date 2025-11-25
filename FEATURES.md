# Task Manager Features

## Feature 1: View All Tasks
**What it does**: Shows the user all their current tasks

**Details**:
- Display each task with a number
- Show if task is complete (✓) or incomplete ( )
- If no tasks exist, show friendly message

**Example Output**:
```
Your Tasks:
1. [ ] Buy groceries
2. [✓] Call mom
3. [ ] Finish homework
```

## Feature 2: Add New Task
**What it does**: Lets user create a new task

**Details**:
- Ask user to type task description
- Add task to the list as "incomplete"
- Confirm task was added

**Example Interaction**:
```
Enter new task: Walk the dog
✓ Task added successfully!
```

## Feature 3: Complete a Task
**What it does**: Mark a task as done

**Details**:
- Show numbered list of tasks
- Ask user which number to mark complete
- Update that task's status
- Confirm completion

**Example Interaction**:
```
Which task did you complete? 1
✓ Task 1 marked as complete!
```

## Feature 4: Delete a Task
**What it does**: Remove a task from the list

**Details**:
- Show numbered list of tasks
- Ask user which number to delete
- Remove from list
- Confirm deletion

## Feature 5: Exit Program
**What it does**: Cleanly exit the application

**Details**:
- Say goodbye to user
- Stop the program
