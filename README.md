🔁 Python Input Validation Using while Loops

This Python program ensures that a user enters valid input for their name and age by repeatedly prompting them until correct values are provided.

It demonstrates how while loops can be used for basic data validation in interactive programs.

📄 File Structure
main.py
README.md

🚀 What This Program Does

Asks the user for their name

Re-prompts if the input is empty

Asks the user for their age

Re-prompts if the age is zero or negative

Displays a greeting once valid input is received

🛠️ How It Works

A while loop checks whether the name is empty ("")

Another while loop ensures age is greater than zero

The program only proceeds once valid data is entered

This pattern is widely used in:

User input validation

Forms and CLI tools

Data cleaning workflows

📄 Code Example
name = input("Enter Your name : ")
age = int(input("Enter your age : "))

while name == "":
    print("You did not enter your name")
    name = input("Enter Your name : ")

print(f"Hello {name}")

while age <= 0:
    print("Age can't be -ve ")
    age = int(input("Enter your age : "))

print(f"You are {age} years old")

▶️ How to Run

Make sure Python is installed

Open a terminal in the project folder

Run:

python main.py

📌 Example Output
Enter Your name :
You did not enter your name
Enter Your name : Mohit
Hello Mohit
Enter your age : -2
Age can't be -ve
Enter your age : 23
You are 23 years old

🎯 Learning Objectives

This project helps beginners understand:

while loops

Input validation

Handling invalid user input

Writing interactive console programs
