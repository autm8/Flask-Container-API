from app import db, func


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

