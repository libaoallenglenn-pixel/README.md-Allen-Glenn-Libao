# Task Manager CLI

A simple command-line task management application built with Python. This project demonstrates core software engineering principles including object-oriented programming, file I/O, and user interface design.

## Features

✅ **Create Tasks** - Add new tasks with descriptions  
✅ **View Tasks** - Display all tasks with their status  
✅ **Mark Complete** - Update task status to completed  
✅ **Delete Tasks** - Remove tasks from your list  
✅ **Persistent Storage** - Tasks are saved to a JSON file  
✅ **Error Handling** - Graceful error messages and validation  

## Project Structure

```
task-manager/
├── main.py              # Entry point of the application
├── task_manager.py      # Core task management logic
├── tasks.json           # Data storage (auto-generated)
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
└── tests/
    └── test_tasks.py   # Unit tests
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/libaoallenglenn-pixel/README.md-Allen-Glenn-Libao.git
cd README.md-Allen-Glenn-Libao
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python main.py
```

### Commands

- **add** - Create a new task
  ```
  > add
  Enter task description: Buy groceries
  ```

- **list** - View all tasks
  ```
  > list
  [1] Buy groceries (Incomplete)
  [2] Complete project (Complete)
  ```

- **complete** - Mark a task as complete
  ```
  > complete
  Enter task ID: 1
  ✓ Task marked as complete!
  ```

- **delete** - Remove a task
  ```
  > delete
  Enter task ID: 1
  ✓ Task deleted!
  ```

- **exit** - Quit the application
  ```
  > exit
  ```

## Code Highlights

### Object-Oriented Design
The project uses a `Task` class to encapsulate task data and behavior, following OOP principles.

### File I/O
Tasks are persisted using JSON format, demonstrating file handling and data serialization.

### Error Handling
User inputs are validated with appropriate error messages for invalid operations.

### Testing
Includes unit tests to verify core functionality works correctly.

## What You'll Learn

This project covers essential software engineering concepts:
- **OOP Principles**: Classes, attributes, methods
- **File Operations**: Reading/writing persistent data
- **Data Formats**: JSON serialization and deserialization
- **Error Handling**: Try-except blocks, input validation
- **Testing**: Writing and running unit tests
- **CLI Design**: Creating user-friendly command-line interfaces

## Future Enhancements

Potential features to expand this project:
- Add due dates to tasks
- Implement task categories/tags
- Add priority levels (High, Medium, Low)
- Export tasks to CSV format
- Search and filter functionality
- GUI implementation with tkinter

## Testing

Run the test suite:
```bash
python -m pytest tests/
```

## License

This project is open source and available under the MIT License.

## Author

Allen Glenn Libao  
GitHub: [@libaoallenglenn-pixel](https://github.com/libaoallenglenn-pixel)

## Contact

Feel free to reach out with questions or suggestions!
