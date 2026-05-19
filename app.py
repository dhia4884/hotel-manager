from flask import Flask
from config import Config
from models import db
from routes.dashboard import dashboard_bp
from routes.rooms import rooms_bp
from routes.reservations import reservations_bp
from routes.guests import guests_bp
from routes.billing import billing_bp
from routes.reports import reports_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(rooms_bp)
    app.register_blueprint(reservations_bp)
    app.register_blueprint(guests_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(reports_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
