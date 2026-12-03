from sqlalchemy.orm import Session
from sqlalchemy import select
from flask import Blueprint, render_template, request, flash, redirect, url_for, session , jsonify
import re
from app.extensions import my_db
from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    user_id = session.get('id')
    username = session.get('username', '')
    if user_id is None:
        return render_template('index.html', uninp_value=username)
    user = my_db.session.get(User, user_id)
    if user is None:
        session.clear()
        return redirect(url_for('main.index'))
    if user.username == 'AmirAli' and check_password_hash(
        user.password, 'RVdeadass26@'
    ):
        return redirect(url_for('main.render_text'))
    return redirect(url_for('main.home'))

@bp.route('/get-form-data', methods=['GET', 'POST'])
def get_form_data():
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    session['username'] = username

    if len(username) < 1:
        flash('Username Should be Atleast 1 Character', 'usernameerror')
        return redirect(url_for('main.index', uninp_value=session['username']))

    elif not re.fullmatch(r'^[a-zA-Z]*$' ,username[0]):
        flash('Username Should Start with an English Letter', 'usernameerror')
        return redirect(url_for('main.index', uninp_value=session['username']))
    
    elif not re.fullmatch(r'^[a-zA-Z][a-zA-Z0-9_]*$', username):
        flash('Username can Only Contains Eng Letters, Numbers and _ .', 'usernameerror')
        return redirect(url_for('main.index', uninp_value=session['username']))
    
    elif len(password) < 6:
        flash('Password Should be Atleast 6 Character', 'passerror')
        return redirect(url_for('main.index', uninp_value=session['username']))
    
    else:
        new_user = User(username=username, password=generate_password_hash(password))
        my_db.session.add(new_user)
        my_db.session.commit()
        session.clear()
        session['id'] = new_user.id
        if username == 'AmirAli' and password == 'RVdeadass26@':
            return redirect(url_for('main.render_text'))
        else:
            return redirect(url_for('main.home'))

@bp.route('/check-username', methods=['POST', 'GET'])
def check_username():
    if request.method == 'POST':
        username = request.get_json().get('username')
        db_username = my_db.session.execute(select(User).filter_by(username=username)).scalar_one_or_none()
        return jsonify({
            'isAvailable': db_username is None
        })

@bp.route('/home')
def home():
    user_id = session.get('id')
    if user_id is None:
        return redirect(url_for('main.index'))
    user = my_db.session.get(User, user_id)
    if user is None:
        session.clear()
        return redirect(url_for('main.index'))
    return render_template('home.html', username=user.username)

@bp.route('/a-message-to-my-future-self')
def render_text():
    return '''
    <title>A Message to My Future Self...</title>
    <style>
        @import url(https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap)
    </style>
    <h2 style='word-spacing: 0.4rem; line-height: 1.7; font-family: "Manrope"'>HEY! PLS COME BACK AFTER KHARAZMI... JUST TELL ME ONE THING BRO.. BRO...DID YOU SUCEED? </br> 
    UH WHAT A DUMB QUESTION, OFC YOU DID! BUST PLS WRITE HERE: _____________ </br>
    LOL BRO I KNOW YOU SUCEED IT...WAIT...WAS THAT EASY? ONOTHER DUMB Q LOL : ____________</h2>'''