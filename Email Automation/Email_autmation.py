import smtplib
from email.message import EmailMessage
import os

print("*******************Program Start********************")

def send_email(sender_email, app_passwword, recipient_email, subject, body, attachment_path):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg.set_content(body)

    #attach the file
    with open(attachment_path, 'rb') as f:
        file_data = f.read()
        file_name = os.path.basename(attachment_path)
        
    msg.add_attachment(file_data, maintype='application', subtype='octet-stream', filename=file_name)

    #send the email
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender_email, app_passwword)
        smtp.send_message(msg)

print("Function defined")

#set parameters for email function
sender_email = 'kolifrath.stephen@gmail.com'
app_passwword = 'tbbz qgls vsmh yzpg'  # Use an app password if using Gmail
recipient_email = 'kolifrath.stephen@gmail.com'
subject = 'Test File delivery'
body = 'This is a test email with an attachment.'
attachment_path = r'C:\Users\Stephen Kolifrath\Documents\python_projects\Email Automation\Target file\bray2016.pdf' # Path to the file you want to attach


#Call and run the function
send_email(sender_email, app_passwword, recipient_email, subject, body, attachment_path)
print("Email sent successfully")
print("*******************Program End********************")