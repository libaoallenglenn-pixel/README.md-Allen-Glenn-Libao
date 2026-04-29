#!/usr/bin/env python3
"""
Unit tests for the Task Manager module.

Tests the functionality of the Task and TaskManager classes.
"""

import pytest
import os
import json
from task_manager import Task, TaskManager


class TestTask:
    """
    Test cases for the Task class.
    """
    
    def test_task_creation(self):
        """Test creating a new task."""
        task = Task(1, "Buy groceries")
        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.completed is False
    
    def test_task_to_dict(self):
        """Test converting task to dictionary."""
        task = Task(1, "Buy groceries")
        task_dict = task.to_dict()
        
        assert task_dict['id'] == 1
        assert task_dict['description'] == "Buy groceries"
        assert task_dict['completed'] is False
        assert 'created_at' in task_dict
    
    def test_task_from_dict(self):
        """Test creating task from dictionary."""
        data = {
            'id': 1,
            'description': 'Buy groceries',
            'completed': False,
            'created_at': '2026-04-29T10:00:00'
        }
        task = Task.from_dict(data)
        
        assert task.id == 1
        assert task.description == 'Buy groceries'
        assert task.completed is False


class TestTaskManager:
    """
    Test cases for the TaskManager class.
    """
    
    @pytest.fixture
    def manager(self):
        """Create a test TaskManager with temporary file."""
        test_file = 'test_tasks.json'
        manager = TaskManager(test_file)
        yield manager
        # Cleanup
        if os.path.exists(test_file):
            os.remove(test_file)
    
    def test_add_task(self, manager):
        """Test adding a task."""
        task = manager.add_task("Buy groceries")
        
        assert task['id'] == 1
        assert task['description'] == "Buy groceries"
        assert task['completed'] is False
    
    def test_add_multiple_tasks(self, manager):
        """Test adding multiple tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        tasks = manager.get_all_tasks()
        assert len(tasks) == 3
    
    def test_get_all_tasks(self, manager):
        """Test retrieving all tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        
        tasks = manager.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0]['description'] == "Task 1"
        assert tasks[1]['description'] == "Task 2"
    
    def test_get_task(self, manager):
        """Test retrieving a specific task."""
        manager.add_task("Buy groceries")
        task = manager.get_task(1)
        
        assert task is not None
        assert task['id'] == 1
        assert task['description'] == "Buy groceries"
    
    def test_get_nonexistent_task(self, manager):
        """Test retrieving a task that doesn't exist."""
        task = manager.get_task(999)
        assert task is None
    
    def test_task_exists(self, manager):
        """Test checking if a task exists."""
        manager.add_task("Task 1")
        
        assert manager.task_exists(1) is True
        assert manager.task_exists(999) is False
    
    def test_mark_complete(self, manager):
        """Test marking a task as complete."""
        manager.add_task("Buy groceries")
        result = manager.mark_complete(1)
        
        assert result is True
        task = manager.get_task(1)
        assert task['completed'] is True
    
    def test_mark_nonexistent_task_complete(self, manager):
        """Test marking a nonexistent task as complete."""
        result = manager.mark_complete(999)
        assert result is False
    
    def test_delete_task(self, manager):
        """Test deleting a task."""
        manager.add_task("Task to delete")
        result = manager.delete_task(1)
        
        assert result is True
        assert manager.get_task(1) is None
    
    def test_delete_nonexistent_task(self, manager):
        """Test deleting a nonexistent task."""
        result = manager.delete_task(999)
        assert result is False
    
    def test_persistence(self):
        """Test that tasks persist across manager instances."""
        test_file = 'test_persistence.json'
        
        # Create first manager and add task
        manager1 = TaskManager(test_file)
        manager1.add_task("Persistent task")
        
        # Create second manager and verify task exists
        manager2 = TaskManager(test_file)
        task = manager2.get_task(1)
        
        assert task is not None
        assert task['description'] == "Persistent task"
        
        # Cleanup
        if os.path.exists(test_file):
            os.remove(test_file)
    
    def test_clear_all_tasks(self, manager):
        """Test clearing all tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        
        manager.clear_all_tasks()
        tasks = manager.get_all_tasks()
        
        assert len(tasks) == 0
