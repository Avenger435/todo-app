import unittest
from app.models.todo import Todo
from app import create_app

class TestTodoModel(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.todo = Todo(title="Test Todo", completed=False)

    def tearDown(self):
        self.app_context.pop()

    def test_todo_creation(self):
        self.assertEqual(self.todo.title, "Test Todo")
        self.assertFalse(self.todo.completed)

    def test_todo_completion(self):
        self.todo.completed = True
        self.assertTrue(self.todo.completed)

class TestTodoRoutes(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_get_todos(self):
        response = self.client.get('/todos')
        self.assertEqual(response.status_code, 200)

    def test_create_todo(self):
        response = self.client.post('/todos', data={'title': 'New Todo'})
        self.assertEqual(response.status_code, 201)

    def test_delete_todo(self):
        response = self.client.delete('/todos/1')
        self.assertEqual(response.status_code, 204)

if __name__ == '__main__':
    unittest.main()