# To-Do List Manager

A Python command-line To-Do List application for managing tasks with priorities, descriptions, and status tracking.

## Overview

A simple yet functional task management system that lets you:
- Add new tasks with descriptions
- Set task priorities (High, Mid, Low)
- Track task completion status
- Display all tasks in a structured format
- Remove completed or unwanted tasks
- Persist data to CSV file

## Features

- ✅ **Add Tasks**: Create new tasks with names and descriptions
- 📊 **Priority Levels**: High, Medium, Low priorities
- ✅ Status Tracking: View tasks as Done/Undone
- 📋 **Task Display**: Clean table format showing all tasks
- 🗑️ **Remove Tasks**: Delete tasks from the list
- 💾 **Data Persistence**: Save tasks to CSV file
- 🎯 **User-Friendly Interface**: Interactive CLI menu system

## Requirements

- **Python**: Python 3.x (tested with 3.7+)
- **Libraries**: Standard library only (csv, os)
- **No external dependencies required**!

## Installation

1. Clone or download this repository:
   
   \`\`\`bash
   git clone https://github.com/kasrakr/To-Do-List.git
   cd To-Do-List
   # Or place To-Do-List.py in your project folder
   \`\`\`

2. Run the To-Do List application:
   
   \`\`\`bash
   python To-Do-List.py
   \`\`\`

## Usage

### Starting the Application

Run the script:
\`\`\`bash
python To-Do-List.py
\`\`\`

You'll see the main menu with options.

### Task Management Options

1. **Add Task**
   - Enter task name
   - Add task description
   - Set priority: 1=High, 2=Mid, 3=Low
   - Status automatically set to "Undone"

2. **Show Tasks**
   - Displays all tasks in table format
   - Shows: Index | Task Name | Description | Priority | Status
   - Each task indexed for easy reference

3. **Change Status**
   - Select a task by its index
   - Change status from "Undone" to "Done!"
   - Enter `99` to exit without changes

4. **Remove Task**
   - Select a task to delete by its index
   - Tasks are permanently removed
   - Enter `99` to cancel removal

5. **Exit**
   - Terminates the application

### Example Session

\`\`\`\`
Welcome To Kasra's ToDoList Management!
Please Choose What You Want: 

1.Add Task
2.Show Task
3.Remove Task
4.Change Status
5.Exit
Choice: 1
Please Enter your task name: Learn Python
Enter your task's descriptions: Complete the course and build projects
Please enter priority of your task :
1.High    2.Mid    3.Low
Choice: 1

task successfully saved!

Welcome To Kasra's ToDoList Management!
Please Choose What You Want: 

1.Add Task
2.Show Task
3.Remove Task
4.Change Status
5.Exit
Choice: 2
Your tasks: 
---------------------^--------------------
0. Learn Python | Complete the course and build projects | High | Undone
```

## Project Structure

\`\`\`
Python Projects/
├── To-Do-List.py        # Main application file (3.6KB)
├── ToDoList.csv        # Data storage file (auto-generated)
└── README.md           # This file
\`\`\`

## Code Overview

### Key Components

**task Class** (Lines 19-24)
\`\`\`python
class task():
    def __init__(self, name, descriptions, priority, status):
        self.name = name
        self.descriptions = descriptions
        self.priority = priority
        self.status = status
\`\`\`

**To_Do_List Class** (Lines 26-94)
- `addtask()` - Add new task with priority
- `showtask()` - Display all tasks
- `changestatus()` - Update task status
- `removetask()` - Remove tasks

### File Operations

**write_file()** - Append new task to CSV
**load_file()** - Read tasks from CSV
**save()** - Save all tasks to CSV

### Data Format

CSV structure:
\`\`\`
TaskName,Description,Priority,Status
Example Task,This is an example,High,Undone
\`\`\`

## Priority Levels

| Code | Priority | Usage |
|------|----------|-------|
| 1    | High     | Urgent, important tasks |
| 2    | Mid      | Regular priority tasks |
| 3    | Low      | Less important tasks |

## Status Tracking

- **Undone**: New or pending tasks
- **Done!**: Tasks marked as completed

## Customization

You can customize the application by:

1. **Changing priorities**: Modify the dictionary in `addtask()`
2. **Adding more fields**: Update CSV writer/reader functions
3. **Enhancing UI**: Add color coding or better formatting
4. **CSV Extensions**: Support for JSON, SQLite, or other formats

## Usage Notes

- Tasks are stored in ToDoList.csv file
- File is created/updated automatically
- Task indices are used for operations
- Exit code 99 cancels task operations

## Limitations

- CSV storage (not ideal for large datasets)
- No authentication or user management
- Single-file application
- Basic CLI interface (no GUI)

## Future Improvements

Potential enhancements:
- Add GUI using tkinter or PyQt
- Implement dark mode interface
- Add categories/tags
- Date tracking (creation date, due date)
- Search/filter tasks
- Undo/redo functionality
- Export to different formats
- Cloud synchronization

## License

MIT License - Feel free to use and modify.

## Contributing

Pull requests and issues are welcome!

## Author

kasrakr

## Version

1.0.0

## Changelog

- **v1.0.0** (2024): Initial release with core features
