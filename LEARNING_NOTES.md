# Learning Notes: Key Programming Concepts

## 1. Variables
**What they are**: Named containers that store information

**In our app**: 
- `tasks` - stores our list of tasks
- `choice` - stores user's menu selection

**Think of it like**: A labeled box where you put things you want to remember

```python
name = "Rana"  # Variable holding text
age = 25       # Variable holding a number
```

## 2. Data Types
**What they are**: Different kinds of information computers can work with

**Common types**:
- **String**: Text (words, sentences) - `"Hello"`
- **Integer**: Whole numbers - `42`
- **Boolean**: True or False - `True`
- **List**: Collection of items - `["apple", "banana", "cherry"]`

## 3. Lists (Arrays)
**What they are**: Ordered collections of items

**In our app**: We store all tasks in a list

```python
tasks = ["Buy milk", "Call John", "Study Python"]
tasks[0]  # Gets first item: "Buy milk"
tasks.append("New task")  # Adds to end
```

**Key points**:
- Lists use square brackets `[]`
- Items are numbered starting from 0 (zero-based indexing)
- Can add, remove, and change items

## 4. Dictionaries
**What they are**: Collections that store pairs of information (key: value)

**In our app**: Each task is a dictionary with 'text' and 'completed' info

```python
task = {
    "text": "Buy groceries",
    "completed": False
}
```

**Think of it like**: A real dictionary where you look up a word (key) to find its meaning (value)

## 5. Functions
**What they are**: Reusable blocks of code that do specific jobs

**In our app**: We have functions for each feature

```python
def greet_user():
    print("Hello!")
    
greet_user()  # This "calls" the function
```

**Benefits**:
- Organize code into logical pieces
- Avoid repeating the same code
- Make code easier to read and maintain

## 6. Loops
**What they are**: Code that repeats multiple times

**Types we use**:
- **While loop**: Repeats while a condition is true
- **For loop**: Repeats for each item in a collection

```python
# While loop - keep going until user quits
while not done:
    show_menu()

# For loop - do something with each task
for task in tasks:
    print(task)
```

## 7. Conditionals (If/Else)
**What they are**: Code that runs only when conditions are met

```python
if age >= 18:
    print("You can vote")
else:
    print("Too young to vote")
```

**In our app**: Check which menu option user chose

## 8. User Input/Output
**Input**: Getting information from the user
```python
name = input("What's your name? ")
```

**Output**: Showing information to the user
```python
print("Hello, " + name)
```

## 9. Program Flow
**What it is**: The order code runs from top to bottom

**In our app**:
1. Start program
2. Show menu
3. Get user choice
4. Do the action
5. Repeat until user exits

## Remember!
- Code runs line by line, top to bottom
- Indentation (spaces) matters in Python - it shows what code belongs together
- Error messages are your friends - they tell you what went wrong
- It's okay to experiment and break things - that's how you learn!
