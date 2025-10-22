class Todo:
    # Class variable to store all todos and track the next ID
    todos = []
    next_id = 1
    
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def mark_incomplete(self):
        self.completed = False

    def update_title(self, new_title):
        self.title = new_title

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'completed': self.completed
        }
    
    @classmethod
    def get_all(cls):
        """Get all todos as a list of dictionaries."""
        return [todo.to_dict() for todo in cls.todos]
    
    @classmethod
    def create(cls, title):
        """Create a new todo with the given title."""
        new_todo = cls(cls.next_id, title)
        cls.todos.append(new_todo)
        cls.next_id += 1
        return new_todo.to_dict()
    
    @classmethod
    def get_by_id(cls, todo_id):
        """Get a todo by its ID."""
        for todo in cls.todos:
            if todo.id == todo_id:
                return todo
        return None
    
    @classmethod
    def update(cls, todo_id, data):
        """Update a todo with the given data."""
        todo = cls.get_by_id(todo_id)
        if todo:
            if 'title' in data:
                todo.update_title(data['title'])
            if 'completed' in data:
                if data['completed']:
                    todo.mark_completed()
                else:
                    todo.mark_incomplete()
            return todo.to_dict()
        return None
    
    @classmethod
    def delete(cls, todo_id):
        """Delete a todo by its ID."""
        todo = cls.get_by_id(todo_id)
        if todo:
            cls.todos.remove(todo)
            return True
        return False