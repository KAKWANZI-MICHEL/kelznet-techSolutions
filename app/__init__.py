from flask import Flask, Response
from config import Config
from app.extensions import db, jwt, cors
from flask_migrate import Migrate
import json

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    
    
    # Load config (you can keep using Config class if needed)
    # app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kelznettech.db'
    # app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    # app.config['SECRET_KEY'] = 'supersecretkey'
    # app.config['JWT_SECRET_KEY'] = 'jwt-super-secret-key'

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, resources={
        r"/api/v1/*": {
            "origins": [
                "http://localhost:3000",
                "http://127.0.0.1:3000",
                "http://localhost:5173",
                "http://127.0.0.1:5173",
                # "https://kelznettechsolutions.com",
                # "http://kelznettechsolutions.com",
                # "http://198.251.84.200",
                # "https://kelznet-backend.vercel.app"
            ],
            "allow_headers": ["Content-Type", "Authorization", "X-Requested-With"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
        },
        r"/manual": {
            "origins": [
                "http://localhost:3000",
                "http://127.0.0.1:3000",
                "http://localhost:5173",
                "http://127.0.0.1:5173",
                # "https://kelznettechsolutions.com",
                # "http://kelznettechsolutions.com",
                # "http://198.251.84.200",
                # "https://kelznet-backend.vercel.app"
            ],
            "allow_headers": ["Content-Type", "Authorization"], 
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
        }
    })

    # Initialize Flask-Migrate
    migrate = Migrate(app, db)

    # Import all models here so Flask-Migrate detects them
    from app.model.user import User
    from app.model.auth import DashboardUser
    from app.model.service_request import ServiceRequest
    from app.model.contactMessage import ContactMessage
    from app.model.service import Service
    from app.model.admin_login import AdminLogin
    from app.model.booking import Booking
    from app.model.contact import ContactBanner
    from app.model.footer import Footer
    from app.model.homepage import Homepage
    from app.model.about import About
    # from app.model.review import Review  # if you have Review model

    # Import and register Blueprints
    from app.controllers.auth_controller import auth_bp
    from app.controllers.service_request_controller import service_request_bp
    from app.controllers.contactMessage_controller import contact_bp
    from app.controllers.service_controller import service_bp
    from app.controllers.about_controller import about_bp
    from app.controllers.booking_controller import booking_bp
    from app.controllers.footer_controller import footer_bp
    from app.controllers.contact_controller import contact_bp as contact_banner_bp
    from app.controllers.admin_login_controller import admin_bp
    from app.controllers.performance_controller import performance_bp
    from app.controllers.dashboard_controller import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(service_request_bp)
    app.register_blueprint(service_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(contact_banner_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(footer_bp)
    app.register_blueprint(booking_bp)
    app.register_blueprint(about_bp)
    app.register_blueprint(performance_bp)
    app.register_blueprint(dashboard_bp)

    # Simple route for testing
    @app.route('/manual', methods=["GET"])
    def manual_json():
        data = {"message": "Manual JSON"}
        return Response(json.dumps(data), content_type="application/json")

    return app


app = create_app()
