import random
game =int(input("what you want to choose? 0,1,2 :")) 
if game == 0:
    print("rock")
elif game == 1:
    print("paper")
elif game == 2:
    print("scissors")
computer = (0,1,2)
random_select = random.choice(computer)
if random_select == 0:
    print("rock")
elif random_select == 1:
    print("paper")
elif random_select == 2:
    print("scissors")
if game == 0 and random_select == 1:
    print("computer win!")
elif  game == 1 and random_select == 0:
    print("game win!")
elif  game == 1 and random_select == 1:
    print("draw!")
elif game == 1 and random_select == 2:
    print("computer win!")
elif game == 2 and random_select == 1:
    print("game win!")
elif game == 1 and random_select == 1:
    print("draw!")
elif game == 2 and random_select == 2:
    print("draw!")
elif game == 0 and random_select == 2:
    print("game win!")
elif game == 2 and random_select == 0:
        print("computer win!")
else:
    print("invalid input!")
 
 
  
 
 
 
 
 