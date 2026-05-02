import os
from flask import Flask
from .models import db, Course, Module, Standard, VersionLog, Comment

def create_app():
    # Use absolute paths for templates and static files
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(backend_dir)
    template_dir = os.path.join(root_dir, 'frontend', 'templates')
    static_dir = os.path.join(root_dir, 'frontend', 'static')

    app = Flask(__name__, 
                template_folder=template_dir, 
                static_folder=static_dir)
    
    # DATABASE CONFIGURATION
    # In Cloud Run, the filesystem is ephemeral. 
    # For production, you should use Google Cloud SQL.
    # For this MVP, we use SQLite in the root directory.
    db_path = os.environ.get('DATABASE_URL', 'sqlite:///' + os.path.join(root_dir, 'curriculum_v3.db'))
    app.config['SQLALCHEMY_DATABASE_URI'] = db_path
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-789')

    db.init_app(app)

    with app.app_context():
        from .routes import bp
        app.register_blueprint(bp)
        db.create_all()
        seed_database()

    return app

def seed_database():
    if Course.query.first():
        return

    c1 = Course(title="Software Engineering Principles", code="CS301", status="Approved", description="Core principles of software development.")
    c2 = Course(title="Data Structures & Algorithms", code="CS201", status="QA", description="Advanced data organization.")
    db.session.add_all([c1, c2])
    
    db.session.add(Standard(body="ABET", criteria="Criterion 3.1", description="Solve complex engineering problems."))
    db.session.add(Standard(body="AUN-QA", criteria="Standard 2.1", description="Learning outcomes are clearly formulated."))
    
    db.session.commit()
