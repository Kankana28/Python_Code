print("Wellcome to my son's Rollercoster!")
height= int(input("What is your height?"))
age=int(input("What is you age?"))
if height>120:
    #print("You are eligible but there are some rules... ")
    if age<12:
        print("your ticket price is $5")
    elif age>=12 and age<=18:
        print("your ticket price is $7")
    elif 45<= age <=55:
        print("you are eligible for free riding!")
        
    else:
        print("your ticket price is $12")
else:
    print("You are not eligible")

    