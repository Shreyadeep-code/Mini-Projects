name = input("Enter your name : ")
print(name," Welcome to the Adventure!")
print("Let's play")
answer=input("You are in dirt road you have two option move right or left \n")
if answer.lower() == 'left':
    answer =input("You come to a rive you can walk around it or swim across(swim/walk)\n")
    if answer.lower()=='swim':
        print("You swam across and were eaten by an alligator.You lose")
    elif answer.lower() == 'walk':
        print("you walked around ,ran out of water.you lost")
    else:
        print("Not a valid option.You lost")
elif answer.lower()=='right':
    answer=input("you come to a bridge you can go back or cross the bridge\n")
    if answer.lower()=='back':
        print("You moved back.You lost!")
    elif answer.lower()=='cross':
        ans= input("A strager is there, do you want to meet or ignore ? ")
        if ans.lower() =='meet':
            print("you met the stranger ,he gave you gold.\nYou won!")
        elif ans.lower() =='ignore':
            print("You can't got gold.You lost!")
        else:
            print("Invalid.You lost!")

    else:
        print("Invalid . You Lost!")
else :
    print("Invalid . You lost!")