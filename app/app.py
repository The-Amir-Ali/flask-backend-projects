import os
from flask import Flask
from app.extensions import my_db
from app.routes import bp

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, 'template'),
    static_folder=os.path.join(BASE_DIR, 'static')
)
app.config['SECRET_KEY'] = 'MYVERYSECTERKEYTHATNOONECANEVERFIND'
app.register_blueprint(bp)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
my_db.init_app(app)

from app.models import User
with app.app_context():
    my_db.create_all()