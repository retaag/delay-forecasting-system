from flask import Flask
from config import Config
from db import mysql

app = Flask(__name__)

# Database config
app.config["MYSQL_HOST"] = Config.MYSQL_HOST
app.config["MYSQL_USER"] = Config.MYSQL_USER
app.config["MYSQL_PASSWORD"] = Config.MYSQL_PASSWORD
app.config["MYSQL_DB"] = Config.MYSQL_DB

# Secret key
app.secret_key = "super_secret_key_123"

# Initialize MySQL
mysql.init_app(app)

# Import routes
from routes.auth import auth_bp
from routes.user import user_bp
from routes.admin import admin_bp
from routes.prediction import prediction_bp

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(prediction_bp)

if __name__ == "__main__":
    app.run(debug=True)