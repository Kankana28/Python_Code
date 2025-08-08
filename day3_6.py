print("Wellcome to my son's Rollercoster!")
height= int(input("What is your height?"))
age=int(input("What is you age?"))
if height>120:
    print("You are eligible but there are some rules... ")
    if age<12:
        bill = 5
        print("your ticket price is $5")
    elif age>=12 and age<=18:
        bill = 7
        print("your ticket price is $7")
        
    else:
        print("your ticket price is $12")
        bill = 12
photography= input("do you want to captured picture of your's?")
if photography== "yes":
    print("You have to pay $3 more")
    total_price= bill+3
    print(f"final bill is ${total_price}")        
else:
    print("You are not eligible")

    
