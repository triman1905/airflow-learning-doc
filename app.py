import os
from flask import Flask, render_template, request
from flask_mail import Mail, Message
from dotenv import load_dotenv

load_dotenv()  # Load variables from .env

app = Flask(__name__)

# Email configuration using env variables
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')

mail = Mail(app)

@app.route('/')
def index():
    return render_template('email_form.html')

@app.route('/send_email', methods=['POST'])
def send_email():
    subject = request.form['subject']
    recipient = request.form['email']
    body = request.form['message']

    msg = Message(subject=subject,
                  sender=app.config['MAIL_USERNAME'],
                  recipients=[recipient],
                  body=body)

    mail.send(msg)
    return '✅ Email sent successfully!'

if __name__ == '__main__':
    app.run(debug=True)
