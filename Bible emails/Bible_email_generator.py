#Bible lines email generator
import os
import sys
import re
import smtplib
from email.message import EmailMessage
import time

print("*******************Program Start********************")

file_path = "C:\\Users\\Stephen Kolifrath\\Documents\\python_projects\\Bible emails\\Bible.txt"

def send_email(sender_email, app_passwword, recipient_email, subject, body):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg.set_content(body)
        

    #send the email
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender_email, app_passwword)
        smtp.send_message(msg)

def get_quotes(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()

    # Split the text into lines
    sentences = [s.strip() + '.' for s in text.split('.') if s.strip]
    return sentences

def prepare_email(sentence):
    # Email configuration
    sender_email = "Kolifrath.stephen@gmail.com"
    recipient_email = "Kylestanley21@gmail.com"
    subject = "YOU NEED JESUS KYLE!"
    body = sentence
    app_password = "tbbz qgls vsmh yzpg" 
    # Create the email message
    send_email(sender_email, app_password, recipient_email, subject, body)


sentences = get_quotes(file_path)



#test the function
for sentence in sentences[:100]:
    prepare_email(sentence)
    time.sleep(60)  # Sleep for 1 second between emails to avoid rate limiting
    



#quote1 = get_quotes(file_path)
#print(quote1)
