#!/usr/bin/env python3
"""
Task Manager Module

This module contains the core task management functionality.
It handles task creation, retrieval, updating, and persistence.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class Task:
    """
    Represents a single task.
    
    Attributes:
        id (int): Unique task identifier
        description (str): Task description
        completed (bool): Task completion status
        created_at (str): Timestamp when task was created
    """
    
    def __init__(self, task_id: int, description: str, completed: bool = False, 
                 created_at: Optional[str] = None):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of what the task is
            completed (bool): Whether the task is completed (default: False)
            created_at (str): ISO format timestamp (default: current time)
        """
        self.id = task_id
        self.description = description
        self.completed = completed
        self.created_at = created_at or datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """
        Convert task to dictionary for JSON serialization.
        
        Returns:
            dict: Task data as dictionary
        """
        return {
            'id': self.id,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """
        Create a Task instance from a dictionary.
        
        Args:
            data (dict): Dictionary containing task data
        
        Returns:
            Task: New Task instance
        """
        return cls(
            task_id=data['id'],
            description=data['description'],
            completed=data.get('completed', False),
            created_at=data.get('created_at')
        )


class TaskManager:
    """
    Manages a collection of tasks with persistent storage.
    
    Handles task CRUD operations and saves/loads tasks from a JSON file.
    """
    
    def __init__(self, filename: str = 'tasks.json'):
        """
        Initialize the TaskManager.
        
        Args:
            filename (str): JSON file to store tasks (default: 'tasks.json')
        """
        self.filename = filename
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1
        self.load_tasks()
    
    def load_tasks(self) -> None:
        """
        Load tasks from the JSON file.
        
        If file doesn't exist, starts with empty task list.
        """
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    for task_data in data:
                        task = Task.from_dict(task_data)
                        self.tasks[task.id] = task
                        self.next_id = max(self.next_id, task.id + 1)
            except (json.JSONDecodeError, IOError) as e:
                print(f"⚠️  Warning: Could not load tasks from file: {e}")
                self.tasks = {}
    
    def save_tasks(self) -> None:
        """
        Save all tasks to the JSON file.
        
        Raises:
            IOError: If file cannot be written
        """
        try:
            with open(self.filename, 'w') as f:
                data = [task.to_dict() for task in self.tasks.values()]
                json.dump(data, f, indent=2)
        except IOError as e:
            print(f"❌ Error saving tasks: {e}")
    
    def add_task(self, description: str) -> Dict:
        """
        Add a new task.
        
        Args:
            description (str): Task description
        
        Returns:
            dict: The newly created task as a dictionary
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")
        
        task = Task(task_id=self.next_id, description=description.strip())
        self.tasks[self.next_id] = task
        self.next_id += 1
        self.save_tasks()
        return task.to_dict()
    
    def get_all_tasks(self) -> List[Dict]:
        """
        Get all tasks sorted by ID.
        
        Returns:
            list: All tasks as dictionaries
        """
        return [task.to_dict() for task in sorted(self.tasks.values(), key=lambda t: t.id)]
    
    def get_task(self, task_id: int) -> Optional[Dict]:
        """
        Get a specific task by ID.
        
        Args:
            task_id (int): The task ID to retrieve
        
        Returns:
            dict: Task data or None if not found
        """
        if task_id in self.tasks:
            return self.tasks[task_id].to_dict()
        return None
    
    def task_exists(self, task_id: int) -> bool:
        """
        Check if a task exists.
        
        Args:
            task_id (int): The task ID to check
        
        Returns:
            bool: True if task exists, False otherwise
        """
        return task_id in self.tasks
    
    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The task ID to mark complete
        
        Returns:
            bool: True if successful, False if task not found
        """
        if task_id in self.tasks:
            self.tasks[task_id].completed = True
            self.save_tasks()
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.
        
        Args:
            task_id (int): The task ID to delete
        
        Returns:
            bool: True if successful, False if task not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            self.save_tasks()
            return True
        return False
    
    def clear_all_tasks(self) -> None:
        """
        Delete all tasks (useful for testing).
        """
        self.tasks = {}
        self.save_tasks()
