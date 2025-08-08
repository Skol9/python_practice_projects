import smtplib
from email.message import EmailMessage
import os
import random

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

Subject = "Test Email with Attachment"
Body = "This is a test email with an attachment."
sender_email = "Kolifrath.stephen@gmail.com"
app_passwword = 'tbbz qgls vsmh yzpg'  # Replace with your actual app password
recipient_email = input("Enter the recipient's email address: ")
attachment_path = 'C:\\Users\\Stephen Kolifrath\\Documents\\python_projects\\Email Automation\\Target file\\quiz_results.txt'

#call send_email function
send_email(sender_email, app_passwword, recipient_email, Subject, Body, attachment_path)

print("Email sent successfully to", recipient_email)