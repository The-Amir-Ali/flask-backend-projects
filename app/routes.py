from flask import render_template,request,redirect,url_for, Blueprint, send_from_directory, current_app, abort
from werkzeug.utils import secure_filename
from pathlib import Path
from uuid import uuid4
import os
import app.models as model
from app.extensions import db

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/uploads', methods=['GET', 'POST'])
def uploads():
    if request.method == 'GET':
        return render_template('upload.html', error=None)
    elif request.method == 'POST':
        file = request.files['file']
        if not file.filename:
            return render_template('upload.html', error='Please Upload a File')
        original_name = secure_filename(file.filename)
        extension = Path(original_name).suffix
        file_name = f'{uuid4()}{extension}'
        os.makedirs('uploads', exist_ok=True)
        file_path = os.path.join('uploads', file_name)
        file.save(file_path)

        new_file = model.file(file_name=file_name, file_path=file_path)
        db.session.add(new_file)
        db.session.commit()
        nf_id = new_file.id

        host_url = f'{request.host_url}/uploads/files/{nf_id}'
        return redirect(host_url)

@bp.route('/uploads/files/<int:id>')
def show_file(id):
    file_data = db.session.get(model.file, id)
    if file_data is None:
        abort(404)
    file_url = url_for('main.serve_file', id=id)
    return render_template(
        'file.html',
        file_url=file_url
    )

@bp.route('/uploads/file-content/<int:id>')
def serve_file(id):
    file_data = db.session.get(model.file, id)
    if file_data is None:
        abort(404)
    return send_from_directory(
        directory=current_app.config['UPLOAD_FOLDER'],
        path=file_data.file_name,
        as_attachment=False
    )