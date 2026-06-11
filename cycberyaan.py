print("=========welcome to cyberyaan=========")

name = input("enter your name :- ")
age = input("enter your age :- ")
college = input("enter your college name :- ")
degree = input("enter your degree name you have done :- ")
city = input("enter your city name :- ")

#age validation

if int(age) <= 18:
    print("you are eligible for cyberyaan")
else:
    print("you are not eligible for cyberyaan")

# college validation

if college == "DU college":
    print("you are eligible for cyberyaan")
else:
    print("you are not eligible for cyberyaan")

# degree validation

if degree == "BCA":
    print("you are eligible for cyberyaan")
else:
    print("you are not eligible for cyberyaan")

# city validation

if city == "delhi":
    print("you are eligible for cyberyaan")
else:
    print("you are not eligible for cyberyaan")


welcome_message = (f"welcome {name} to cyberyaan")
print(welcome_message) 

# choice validation

choice = input("do you want to join cyberyaan (yes/no) :- ")
if choice == "yes":
    print("you have successfully joined cyberyaan")
else:    print("you have not joined cyberyaan")

# option 

while True:
     print ("/n========== available department ==========")
     print ("1. internship ")
     print ("2. cyber security ")
     print ("3. receptionist ")
     print ("4. Exit ")

     choice = (input("enter your option :- "))
     if choice == "1" :
        internship = input("enter your best skill ")
        print("you have successfully joined internship department")
        print("you have to come to office at 9 am tomorrow")
        print("salary will be 5000 per month")

     elif choice == "2" :
        cyber_security = input("enter your experience in cyber security ")
        print("you have successfully joined cyber security department")
        print("you have to come to office at 9 am tomorrow")
        print("salary will be 70000 per month")

     elif choice == "3" :
        receptionist = input("enter your experience")
        print("you have successfully joined receptionist department")
        print("you have to come to office at 9 am tomorrow")
        print("salary will be 15000 per month")

     else :
        print("thank you and get out fast")
        break
print("thank you for joining cyberyaan")
