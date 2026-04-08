import random
print("Welcome to the game")
user_wins =0
computer_wins =0
options = ["rock","paper","scissor"]
while True :
    user_input = input("Type Rock/Paper/scissor or Q for quit : ")
    if user_input.lower()=='q':
        break
    random_num = random.randint(0,2)
    computer_pick = options[random_num]
    if user_input.lower()== 'rock' and computer_pick == 'scissor':
        print("Great")
        user_wins+=1
        continue
    elif user_input.lower()== 'scissor' and computer_pick =='paper':
        user_wins+=1
        print("nice")
        continue
    elif user_input.lower()=='paper' and computer_pick =='rock':
        user_wins+=1
        print("excellent")
        continue
    else :
        print("OOPS! loss")
        print(f"computer picked{computer_pick}")
        computer_wins+=1
        continue
print(f"Your score {user_wins}")
print(f"Computer score {computer_wins}")
print("Thank you!")

