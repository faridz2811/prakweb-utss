from functools import wraps
from flask import (Flask, render_template, request, redirect,
                   url_for, session, flash)
from config import Config
from models import db, Profile, Skill, Experience, Project, Education

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get('logged_in'):
            flash('Silakan login dulu.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper


@app.route('/')
def index():
    return render_template('public/index.html', 
                           profile=Profile.query.first(),
                           projects=Project.query.all())


@app.route('/explore')
def explore():
    return render_template('public/explore.html',
        profile=Profile.query.first(),
        skills=Skill.query.order_by(Skill.id).all(),
        experiences=Experience.query.order_by(Experience.id.desc()).all(),
        projects=Project.query.order_by(Project.id.desc()).all(),
        educations=Education.query.order_by(Education.id.desc()).all())


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u = request.form.get('username', '').strip()
        p = request.form.get('password', '')
        if u == app.config['ADMIN_USERNAME'] and p == app.config['ADMIN_PASSWORD']:
            session['logged_in'] = True
            flash('Welcome back!', 'success')
            return redirect(url_for('admin_welcome'))
        flash('Username atau password salah.', 'danger')
    return render_template('admin/login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('Logout berhasil.', 'info')
    return redirect(url_for('index'))


@app.route('/admin/welcome')
@login_required
def admin_welcome():
    profile = Profile.query.first()
    return render_template('admin/welcome.html', profile=profile)


@app.route('/admin/profile', methods=['GET', 'POST'])
@login_required
def admin_profile():
    profile = Profile.query.first()
    if not profile:
        profile = Profile(name='Faridz Hafis Azzamani')
        db.session.add(profile)
        db.session.commit()
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        if not name:
            flash('Nama wajib diisi.', 'danger')
            return redirect(url_for('admin_profile'))
        profile.name = name
        profile.title = request.form.get('title', '').strip()
        profile.bio = request.form.get('bio', '').strip()
        profile.email = request.form.get('email', '').strip()
        profile.phone = request.form.get('phone', '').strip()
        profile.location = request.form.get('location', '').strip()
        profile.photo_url = request.form.get('photo_url', '').strip()
        profile.github = request.form.get('github', '').strip()
        profile.linkedin = request.form.get('linkedin', '').strip()
        
        profile.years_experience = request.form.get('years_experience', 3, type=int)
        profile.clients_count = request.form.get('clients_count', 20, type=int)
        
        db.session.commit()
        flash('Profil berhasil diperbarui.', 'success')
        return redirect(url_for('admin_profile'))
    return render_template('admin/profile.html', profile=profile)


@app.route('/admin/skills')
@login_required
def admin_skills():
    return render_template('admin/skills.html', skills=Skill.query.order_by(Skill.id).all())

@app.route('/admin/skills/add', methods=['POST'])
@login_required
def admin_skills_add():
    name = request.form.get('name', '').strip()
    if not name:
        flash('Nama skill wajib diisi.', 'danger')
        return redirect(url_for('admin_skills'))
    level = request.form.get('level', 50, type=int)
    db.session.add(Skill(name=name, level=max(0, min(100, level))))
    db.session.commit()
    flash('Skill ditambahkan.', 'success')
    return redirect(url_for('admin_skills'))

@app.route('/admin/skills/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_skills_edit(id):
    skill = Skill.query.get_or_404(id)
    if request.method == 'POST':
        skill.name = request.form.get('name', '').strip()
        skill.level = max(0, min(100, request.form.get('level', 50, type=int)))
        db.session.commit()
        flash('Skill diperbarui.', 'success')
        return redirect(url_for('admin_skills'))
    return render_template('admin/skill_edit.html', skill=skill)

@app.route('/admin/skills/<int:id>/delete', methods=['POST'])
@login_required
def admin_skills_delete(id):
    db.session.delete(Skill.query.get_or_404(id))
    db.session.commit()
    flash('Skill dihapus.', 'info')
    return redirect(url_for('admin_skills'))


@app.route('/admin/experiences')
@login_required
def admin_experiences():
    return render_template('admin/experiences.html', experiences=Experience.query.order_by(Experience.id.desc()).all())

@app.route('/admin/experiences/add', methods=['POST'])
@login_required
def admin_experiences_add():
    db.session.add(Experience(
        company=request.form.get('company', '').strip(),
        position=request.form.get('position', '').strip(),
        start_date=request.form.get('start_date', '').strip(),
        end_date=request.form.get('end_date', '').strip(),
        description=request.form.get('description', '').strip()))
    db.session.commit()
    flash('Pengalaman ditambahkan.', 'success')
    return redirect(url_for('admin_experiences'))

@app.route('/admin/experiences/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_experiences_edit(id):
    exp = Experience.query.get_or_404(id)
    if request.method == 'POST':
        exp.company = request.form.get('company', '').strip()
        exp.position = request.form.get('position', '').strip()
        exp.start_date = request.form.get('start_date', '').strip()
        exp.end_date = request.form.get('end_date', '').strip()
        exp.description = request.form.get('description', '').strip()
        db.session.commit()
        flash('Pengalaman diperbarui.', 'success')
        return redirect(url_for('admin_experiences'))
    return render_template('admin/experience_edit.html', exp=exp)

@app.route('/admin/experiences/<int:id>/delete', methods=['POST'])
@login_required
def admin_experiences_delete(id):
    db.session.delete(Experience.query.get_or_404(id))
    db.session.commit()
    flash('Pengalaman dihapus.', 'info')
    return redirect(url_for('admin_experiences'))


@app.route('/admin/projects')
@login_required
def admin_projects():
    return render_template('admin/projects.html', projects=Project.query.order_by(Project.id.desc()).all())

@app.route('/admin/projects/add', methods=['POST'])
@login_required
def admin_projects_add():
    db.session.add(Project(
        title=request.form.get('title', '').strip(),
        description=request.form.get('description', '').strip(),
        tech_stack=request.form.get('tech_stack', '').strip(),
        url=request.form.get('url', '').strip(),
        image_url=request.form.get('image_url', '').strip()))
    db.session.commit()
    flash('Proyek ditambahkan.', 'success')
    return redirect(url_for('admin_projects'))

@app.route('/admin/projects/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_projects_edit(id):
    prj = Project.query.get_or_404(id)
    if request.method == 'POST':
        prj.title = request.form.get('title', '').strip()
        prj.description = request.form.get('description', '').strip()
        prj.tech_stack = request.form.get('tech_stack', '').strip()
        prj.url = request.form.get('url', '').strip()
        prj.image_url = request.form.get('image_url', '').strip()
        db.session.commit()
        flash('Proyek diperbarui.', 'success')
        return redirect(url_for('admin_projects'))
    return render_template('admin/project_edit.html', prj=prj)

@app.route('/admin/projects/<int:id>/delete', methods=['POST'])
@login_required
def admin_projects_delete(id):
    db.session.delete(Project.query.get_or_404(id))
    db.session.commit()
    flash('Proyek dihapus.', 'info')
    return redirect(url_for('admin_projects'))


@app.route('/admin/educations')
@login_required
def admin_educations():
    return render_template('admin/educations.html', educations=Education.query.order_by(Education.id.desc()).all())

@app.route('/admin/educations/add', methods=['POST'])
@login_required
def admin_educations_add():
    db.session.add(Education(
        school=request.form.get('school', '').strip(),
        degree=request.form.get('degree', '').strip(),
        year=request.form.get('year', '').strip(),
        description=request.form.get('description', '').strip()))
    db.session.commit()
    flash('Pendidikan ditambahkan.', 'success')
    return redirect(url_for('admin_educations'))

@app.route('/admin/educations/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_educations_edit(id):
    edu = Education.query.get_or_404(id)
    if request.method == 'POST':
        edu.school = request.form.get('school', '').strip()
        edu.degree = request.form.get('degree', '').strip()
        edu.year = request.form.get('year', '').strip()
        edu.description = request.form.get('description', '').strip()
        db.session.commit()
        flash('Pendidikan diperbarui.', 'success')
        return redirect(url_for('admin_educations'))
    return render_template('admin/education_edit.html', edu=edu)

@app.route('/admin/educations/<int:id>/delete', methods=['POST'])
@login_required
def admin_educations_delete(id):
    db.session.delete(Education.query.get_or_404(id))
    db.session.commit()
    flash('Pendidikan dihapus.', 'info')
    return redirect(url_for('admin_educations'))


def seed_if_empty():
    if Profile.query.first():
        return
    db.session.add(Profile(
        name="Faridz Hafis Azzamani",
        title="Full-Stack Web Developer",
        bio="Mahasiswa Informatika yang berfokus pada pengembangan web modern.",
        email="faridz@example.com",
        phone="+62 812-3456-7890",
        location="Indonesia",
        photo_url="/static/img/foto-saya.jpg",
        github="https://github.com/username",
        linkedin="https://linkedin.com/in/username",
        years_experience=3,
        clients_count=20
    ))
    db.session.add_all([
        Skill(name="Python", level=85),
        Skill(name="Flask", level=80),
        Skill(name="JavaScript", level=75),
        Skill(name="HTML/CSS", level=90),
    ])
    db.session.add(Experience(
        company="PT Contoh", position="Web Developer Intern",
        start_date="2024-06", end_date="2024-09",
        description="Membangun modul dashboard internal dengan Flask."))
    db.session.add(Project(
        title="Aplikasi Portofolio Dinamis",
        description="Website portofolio dengan dashboard admin CRUD.",
        tech_stack="Flask, SQLite, Bootstrap",
        url="https://github.com/username/portfolio",
        image_url="https://picsum.photos/600/400"))
    db.session.add(Education(
        school="Universitas Contoh", degree="S1 Informatika",
        year="2022 - Sekarang",
        description="Fokus pada pengembangan web dan basis data."))
    db.session.commit()


with app.app_context():
    db.create_all()
    seed_if_empty()

if __name__ == '__main__':
    app.run(debug=True)