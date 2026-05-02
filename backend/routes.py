from flask import Blueprint, render_template, request, redirect, url_for
from .models import db, Course, Module, Standard, VersionLog, Comment

bp = Blueprint('main', __name__)

@bp.route('/')
def dashboard():
    courses = Course.query.all()
    stats = {
        'active': len(courses),
        'approved': Course.query.filter_by(status='Approved').count(),
        'qa': Course.query.filter_by(status='QA').count(),
        'draft': Course.query.filter_by(status='Draft').count()
    }
    return render_template('dashboard.html', courses=courses, stats=stats, active_page='dashboard')

@bp.route('/courses/<int:id>/design')
def design(id):
    course = Course.query.get_or_404(id)
    return render_template('design.html', course=course, active_page='design')

@bp.route('/courses/<int:id>/modules/add', methods=['POST'])
def add_module(id):
    title = request.form.get('title')
    content = request.form.get('content')
    new_mod = Module(course_id=id, title=title, syllabus_content=content)
    db.session.add(new_mod)
    db.session.add(VersionLog(course_id=id, change_type="Minor", author="Dr. Jane Smith", description=f"Added module: {title}"))
    db.session.commit()
    return redirect(url_for('main.design', id=id))

@bp.route('/courses/<int:id>/tracking')
def tracking(id):
    course = Course.query.get_or_404(id)
    logs = VersionLog.query.filter_by(course_id=id).order_by(VersionLog.timestamp.desc()).all()
    return render_template('tracking.html', course=course, logs=logs, active_page='tracking')

@bp.route('/courses/<int:id>/standards')
def standards(id):
    course = Course.query.get_or_404(id)
    stds = Standard.query.all()
    return render_template('standards.html', course=course, standards=stds, active_page='standards')

@bp.route('/courses/<int:id>/collaborate')
def collaborate(id):
    course = Course.query.get_or_404(id)
    comments = Comment.query.filter_by(course_id=id).order_by(Comment.timestamp.desc()).all()
    return render_template('collaborate.html', course=course, comments=comments, active_page='collaborate')

@bp.route('/courses/<int:id>/comment/add', methods=['POST'])
def add_comment(id):
    text = request.form.get('text')
    if text:
        new_comment = Comment(course_id=id, author="Dr. Jane Smith", text=text)
        db.session.add(new_comment)
        db.session.commit()
    return redirect(url_for('main.collaborate', id=id))
