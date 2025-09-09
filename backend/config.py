from datetime import timedelta
import os

class Config:
    # cPanel MySQL Database Configuration  
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'localhost'
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'kelznett_kelznet_user'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or '#ImRQ2Evn4ah{U2$'
    MYSQL_DB = os.environ.get('MYSQL_DB') or 'kelznett_kelznet_tech_db'
    
    # MySQL Database URI for cPanel/phpMyAdmin
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'kelznet-tech-super-secret'
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-super-secret-key'
    JWT_EXPIRATION_DELTA = timedelta(minutes=60)  # Increased for production