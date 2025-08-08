weight = 85
height = 1.85
bmi = weight / (height ** 2)
if bmi<18.5:
    print("you are underweight!")
elif bmi>=18.5 and bmi<=24.9:
    print("you are normal....")
else:
    print("you are overweight!") 