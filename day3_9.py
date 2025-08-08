print("Welcome to Treasure island!")
direction= input("Where are you want to go? Right or Left: ")
if direction == "Left":
    print("now you are in a lake....")
    play = input("what you want swim or wait?")
    if play == "wait":
        print("you reached in a palace.....")
        Door = input("Which color you want? Red or Blue or Yellow")
        if Door == "Yellow":
            print("You Win!")
        else:
            print("Game over")    
    else:
        print("Game over")
       
else:
    print("your game is over!")


    
    