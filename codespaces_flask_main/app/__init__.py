from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from werkzeug.security import generate_password_hash
import os

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    # Get absolute paths for templates and static folders
    app_dir = os.path.dirname(os.path.abspath(__file__))
    template_dir = os.path.join(app_dir, 'templates')
    static_dir = os.path.join(app_dir, 'static')
    
    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
    app.config['SECRET_KEY'] = 'your_secret_key_here'
    
    # Set database path to instance directory
    basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    instance_dir = os.path.join(basedir, '..', 'instance')
    if not os.path.exists(instance_dir):
        os.makedirs(instance_dir)
    db_path = os.path.join(instance_dir, 'app.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    @app.route('/')
    def index():
        return render_template('index.html', title="Ola EV Sentiment App")

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from .routes.auth import auth_bp
    from .routes.user import user_bp
    from .routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        db.create_all()
        # Preload admin credentials if not present
        admin_username = "admin"
        admin_email = "admin@example.com"
        admin_password = "admin123"
        admin = User.query.filter_by(username=admin_username, role="admin").first()
        if not admin:
            admin = User(
                username=admin_username,
                email=admin_email,
                password=generate_password_hash(admin_password),
                role="admin"
            )
            db.session.add(admin)
            db.session.commit()

    return app
