from flask import Flask, render_template
from models import db, User, Project, Task, Comment

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crm.db'
app.config['SECRET_KEY'] = 'super_secret_key'

db.init_app(app)

# 👇 ДОБАВЬ ЭТОТ РОУТ
@app.route('/')
def index():
    return render_template('index.html')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)