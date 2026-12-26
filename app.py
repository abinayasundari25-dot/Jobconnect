
from flask import Flask, render_template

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






app.run(debug=True)
