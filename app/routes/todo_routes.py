"""
Todo Routes Module

This module defines the Flask Blueprint for todo-related API endpoints.
It provides CRUD (Create, Read, Update, Delete) operations for managing todos.
"""

from flask import Blueprint, request, jsonify
from models.todo import Todo

# Create a Blueprint for todo-related routes
todo_bp = Blueprint('todo', __name__)

@todo_bp.route('/todos', methods=['GET'])
def get_todos():
    """
    Retrieve all todos.
    
    Returns:
        JSON response containing a list of all todos with HTTP status 200
    """
    todos = Todo.get_all()
    return jsonify(todos), 200

@todo_bp.route('/todos', methods=['POST'])
def create_todo():
    """
    Create a new todo item.
    
    Expects JSON payload with 'title' field.
    
    Returns:
        JSON response containing the newly created todo with HTTP status 201
    """
    data = request.get_json()
    new_todo = Todo.create(data['title'])
    return jsonify(new_todo), 201

@todo_bp.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """
    Update an existing todo item.
    
    Args:
        todo_id (int): The ID of the todo to update
        
    Expects JSON payload with updated todo data.
    
    Returns:
        JSON response containing the updated todo with HTTP status 200
    """
    data = request.get_json()
    updated_todo = Todo.update(todo_id, data)
    return jsonify(updated_todo), 200

@todo_bp.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """
    Delete a todo item.
    
    Args:
        todo_id (int): The ID of the todo to delete
        
    Returns:
        Empty response with HTTP status 204 (No Content)
    """
    Todo.delete(todo_id)
    return '', 204