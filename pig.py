import random

def roll():
    max_val =6
    min_val=1
    rol = random.randint(min_val,max_val)
    return rol
print("Hello Guys!\nWelcome to the game-->")
players =input("enter the number of players (2-4) : ")
while True:
    if players.isdigit():
        players=int(players)
        if 2<=players<=4:
            print("Lets stat the game -->")
            break
        else:
            print("Please ,Play valid number of players,as per game instructions")
    else:
        print("Sorry!you have not entered a valid number!")
max_score=50
player_scores=[0 for _ in range(players)]
while max(player_scores)<max_score:
    for player_idx in range(players):
        print("Player`",player_idx+1," turn has started")
        print("Player",player_idx+1," has a total score of ",player_scores[player_idx])
        current_score=0
        while True:
            should_roll=input("do you want to roll(yes/no)")
            if should_roll.lower() not in ['yes','y']:
                break
           
           
            val=roll()
            if val==1:
                print("you rolled 1 ! Turn done")
                player_scores[player_idx]+=current_score
                current_score=0

                break
            else:
                current_score+=val
                print(f"You rolled {val}")
            print(f"Your Score is {current_score}")
       
       
        print(f"{player_idx+1} has total score is {player_scores[player_idx]}")
max_score=max(player_scores)
winning_idx=player_scores.index(max_score)
print(f"Player number {winning_idx+1} is the winner with a score {max_score} 🥳🥳🥳")

