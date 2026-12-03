from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Profile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(150))
    bio = db.Column(db.Text)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(30))
    location = db.Column(db.String(120))
    photo_url = db.Column(db.String(300))
    github = db.Column(db.String(200))
    linkedin = db.Column(db.String(200))
    years_experience = db.Column(db.Integer, default=3)
    clients_count = db.Column(db.Integer, default=20)

class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    level = db.Column(db.Integer, default=50)

class Experience(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(150), nullable=False)
    position = db.Column(db.String(150), nullable=False)
    start_date = db.Column(db.String(30))
    end_date = db.Column(db.String(30))
    description = db.Column(db.Text)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    tech_stack = db.Column(db.String(200))
    url = db.Column(db.String(300))
    image_url = db.Column(db.String(300))

class Education(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    school = db.Column(db.String(150), nullable=False)
    degree = db.Column(db.String(150))
    year = db.Column(db.String(30))
    description = db.Column(db.Text)