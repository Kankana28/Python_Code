print("Wellcome to the trip calculator!")
bill=float(input("what was the total bill? $"))
trip= int(input("How much trip would you like to give? 10,12,or,15?"))
split= int(input("How many people to split the bill?"))
Cal= (bill+trip)/split
final=(round(Cal,3))
print(f"Each person should pay: ${final}")