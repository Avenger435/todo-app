from flask import Flask

def create_app():
    app = Flask(__name__)
    
    with app.app_context():
        from .routes.todo_routes import todo_bp
        app.register_blueprint(todo_bp)

    return app