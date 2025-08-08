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

    #END GEN EMAIL FUNCTION
    

def generate_problems(n=10): # Function to generate a quiz of 10 random multiplication problems   
    problems = []
    for i in range(n):
        a = random.randint(1, 12)
        b = random.randint(1, 12)
        problems.append((a, b))
    return problems

def run_quiz(problems): # Function to display quiz and record answers
    user_answers = []

    for i, (a, b) in enumerate(problems):
        print(f"Problem {i+1}: {a} x {b} = ?")  #Dislay the problem
        user_answer = input("Your answer: ") # Get user input
        user_answers.append(user_answer) #append the answer to the list
    return user_answers

def display_results(player_name, recipient_email, problems, user_answers): # Function to display the results of the quiz
    print("Quiz Results:")
    print(f"Player Name: {player_name}")
    print(f"Recipient Email: {recipient_email}")
    for i, (a, b) in enumerate(problems):
        print(f"Problem {i+1}: {a} x {b} = {user_answers[i]}")  # Display the problem and user answer

def check_answers(problems, user_answers): # Function to check the answers and return the score
    score = 0
    for i, (a, b) in enumerate(problems):
        if int(user_answers[i]) == a * b:
            score += 1
    return score


#call functions to run the quiz and record answers
#Start quiz game
player_name = input("Enter your name: ")
recipient_email = input("Enter your email address: ")

problems = generate_problems(n=10) # Generate problems
user_answers = run_quiz(problems) # Run quiz and get answers
#display results
display_results(player_name, recipient_email, problems, user_answers)
#check answers and get score
score = check_answers(problems, user_answers) # Check answers and get score
print(f"Your score: {score}/{len(problems)}") # Display score
#save results to a file
file_path = 'C:\\Users\\Stephen Kolifrath\\Documents\\python_projects\\Email Automation\\Target file\\quiz_results.txt' #Set file path to save results

with open(file_path, 'w') as f:
    f.write(f"Player Name: {player_name}\n")
    f.write(f"Recipient Email: {recipient_email}\n")
    f.write("Quiz Results:\n")
    for i, (a, b) in enumerate(problems):
        f.write(f"Problem {i+1}: {a} x {b} = {user_answers[i]} : ")
        if int(user_answers[i]) == a * b:
            f.write("CORRECT\n")
        else:
            f.write("INCORRECT\n")
    f.write(f"Your score: {score}/{len(problems)}\n")
    print(f"Results saved to {file_path}")  # Print file path


#set parameters for email function
sender_email = 'kolifrath.stephen@gmail.com'
app_passwword = 'tbbz qgls vsmh yzpg'  # Use an app password if using Gmail
#recipient_email = 'kolifrath.stephen@gmail.com'
subject = 'Quiz Results for ' + player_name
body = player_name + ", completed quiz no. 1 with a score of " + str(score) + " out of " + str(len(problems)) + ".\n\n" + \
    "Please find the attached file for the detailed results."
attachment_path = r'C:\Users\Stephen Kolifrath\Documents\python_projects\Email Automation\Target file\quiz_results.txt' # Path to the file you want to attach


#Call and run the function
send_email(sender_email, app_passwword, recipient_email, subject, body, attachment_path)
print("Email sent successfully!")





































print("*******************Program End********************")