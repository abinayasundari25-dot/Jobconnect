
from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/employer-register')
def employer_register():
    return render_template('employer_register.html')


@app.route('/candidate-register')
def candidate_register():
    return render_template('candidate_register.html')

@app.route('/candidate-dashboard')
def candidate_dashboard():
    return render_template('candidate_dashboard.html')

@app.route('/candidate-profile')
def candidate_profile():
    return render_template('candidate_profile.html')


@app.route('/resume-upload', methods=['GET', 'POST'])
def resume_upload():

    if request.method == 'POST':

        if 'resume' not in request.files:
            return render_template(
                'resume_upload.html',
                message='Please select a resume file.'
            )

        file = request.files['resume']

        if file.filename == '':
            return render_template(
                'resume_upload.html',
                message='No file selected.'
            )

        allowed_extensions = {'pdf', 'doc', 'docx'}

        filename = secure_filename(file.filename)

        extension = filename.rsplit('.', 1)[-1].lower()

        if extension not in allowed_extensions:
            return render_template(
                'resume_upload.html',
                message='Only PDF, DOC and DOCX files are allowed.'
            )

        upload_folder = os.path.join(
            app.root_path, 'static', 'uploads'
        )

        os.makedirs(upload_folder, exist_ok=True)

        file.save(os.path.join(upload_folder, filename))

        return render_template(
            'resume_upload.html',
            message='Resume uploaded successfully!'
        )

    return render_template('resume_upload.html')

@app.route('/employer-dashboard')
def employer_dashboard():
    return render_template('employer_dashboard.html')

@app.route('/create-job')
def create_job():
    return render_template('create_job.html')

@app.route('/manage-jobs')
def manage_jobs():
    return render_template('manage_jobs.html')

@app.route('/applicants')   
def applicants():
    return render_template('applicants.html') 

 



app.run(debug=True)
