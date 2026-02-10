name = input("Enter Your name : ")
age = int(input("Enter your age : "))

while name =="":
    print("You did not enter your name")
    name = input("Enter Your name : ")

print(f"Hello {name}")

while age <= 0:
    print("Age can't be -ve ")
    age = int(input("Enter your age : "))

print(f"You are {age} years old")
