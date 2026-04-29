#!/usr/bin/env python3
"""
Task Manager CLI - Main Entry Point

This module serves as the entry point for the Task Manager application.
It handles the main command loop and user interaction.
"""

from task_manager import TaskManager


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\n" + "="*40)
    print("         TASK MANAGER")
    print("="*40)
    print("1. add     - Add a new task")
    print("2. list    - View all tasks")
    print("3. complete - Mark task complete")
    print("4. delete  - Delete a task")
    print("5. exit    - Quit application")
    print("="*40)


def get_task_id(manager, action):
    """
    Get a valid task ID from the user.
    
    Args:
        manager: TaskManager instance
        action: String describing the action (e.g., "complete", "delete")
    
    Returns:
        int: Valid task ID or None if cancelled
    """
    try:
        if len(manager.get_all_tasks()) == 0:
            print("No tasks available.")
            return None
        
        task_id = input(f"Enter task ID to {action}: ").strip()
        task_id = int(task_id)
        
        if not manager.task_exists(task_id):
            print(f"❌ Task ID {task_id} not found.")
            return None
        
        return task_id
    except ValueError:
        print("❌ Invalid input. Please enter a valid number.")
        return None


def main():
    """
    Main application loop.
    """
    manager = TaskManager()
    
    print("\n🎯 Welcome to Task Manager!")
    print("Type 'help' or see menu for available commands.")
    
    while True:
        display_menu()
        command = input("\nEnter command (or 'help'): ").strip().lower()
        
        if command in ['1', 'add']:
            description = input("Enter task description: ").strip()
            if description:
                task = manager.add_task(description)
                print(f"✅ Task added! (ID: {task['id']})")
            else:
                print("❌ Task description cannot be empty.")
        
        elif command in ['2', 'list']:
            tasks = manager.get_all_tasks()
            if tasks:
                print("\n📋 Your Tasks:")
                print("-" * 40)
                for task in tasks:
                    status = "✓ Complete" if task['completed'] else "⏳ Incomplete"
                    print(f"[{task['id']}] {task['description']} ({status})")
                print("-" * 40)
            else:
                print("\n📭 No tasks yet. Add one to get started!")
        
        elif command in ['3', 'complete']:
            task_id = get_task_id(manager, "complete")
            if task_id:
                manager.mark_complete(task_id)
                print(f"✅ Task {task_id} marked as complete!")
        
        elif command in ['4', 'delete']:
            task_id = get_task_id(manager, "delete")
            if task_id:
                manager.delete_task(task_id)
                print(f"✅ Task {task_id} deleted!")
        
        elif command in ['5', 'exit', 'quit']:
            print("\n👋 Thank you for using Task Manager. Goodbye!")
            break
        
        elif command == 'help':
            print("\n📖 Help:")
            print("  add     - Create a new task")
            print("  list    - View all tasks")
            print("  complete - Mark a task as complete")
            print("  delete  - Remove a task")
            print("  exit    - Close the application")
        
        else:
            print("❌ Unknown command. Type 'help' for available commands.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
