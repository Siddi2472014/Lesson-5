#Accept age form the user to see if they are eligible for driving
age=int(input("Please enter your age:"))
if age<18:
    print("You are too young to drive.")
else:
    print("You are eligible to get a driving liscense.")