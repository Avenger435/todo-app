# To-Do List Application -- first app
# new line added
This is a simple To-Do List application built with Flask. It allows users to create, read, update, and delete to-do items.

## Features

- Add new to-do items
- View existing to-do items
- Mark to-do items as complete
- Delete to-do items

## Project Structure

```
todo-app
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── models
│   │   ├── __init__.py
│   │   └── todo.py
│   ├── routes
│   │   ├── __init__.py
│   │   └── todo_routes.py
│   ├── templates
│   │   ├── base.html
│   │   ├── index.html
│   │   └── todo_list.html
│   └── static
│       ├── css
│       │   └── style.css
│       └── js
│           └── main.js
├── tests
│   ├── __init__.py
│   └── test_todo.py
├── requirements.txt
├── config.py
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd todo-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```
   python app/main.py
   ```

2. Open your web browser and go to `http://127.0.0.1:5000`.

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes. 

## License

This project is licensed under the MIT License.