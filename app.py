# import sqlite3
import os
from flask import Flask, request, g, render_template
import json
import logging
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import func

app = Flask(__name__)
app.logger.setLevel(logging.DEBUG)

DATABASE = 'app_data/database.db'
FirstRun = True

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, DATABASE)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# import model
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


@app.route("/", methods=["GET"])
def get_home():
        posts = data_history.query.order_by(data_history.id.desc()).all()
        return render_template('index.html', data = posts) 


@app.route("/report/<date>", methods=["GET"])
def get_date(date):
        posts = data_history.query.filter_by(created_at=date).first()
        return json.loads(posts.data)

@app.route('/containers', methods=['GET'])
@app.route('/containersapi', methods=['GET', 'POST'])
def containersapi():
    user_key = request.headers.get('api-key')
    user_name = request.headers.get('api-user')
    print('user_key: ', user_key)
    print("user_name ", user_name)
    systemKey = users_API.query.filter_by(user=user_name).all()
    try:
        if len(systemKey) == 0:
            return {"error": "Invalid API key or user"}
        if systemKey[0].keyAPI == user_key:
            row = data_history.query.order_by(data_history.id.desc()).first()
            return json.loads(row.data)
    except:
        return {"error": "Invalid API key or user"}

@app.route('/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        data = request.form['data']
        db.session.add(data_history(data=data))
        db.session.commit()
        # db.session.commit()
        return "Committed post"
    return "Requests must be POST"

class data_history(db.Model):
    __tablename__ = 'data_history'
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime(),
                           server_default=func.now())
    data = db.Column(db.Text, nullable=False)
    def __repr__(self):
        return f'<DATA {self.data}>'

class users_API(db.Model):
    __tablename__ = 'users_API'
    id = db.Column(db.Integer, primary_key=True)
    lastQuery = db.Column(db.DateTime())
    keyAPI = db.Column(db.Text, nullable=False)
    user = db.Column(db.Text)

