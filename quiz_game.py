print("Welcome to my computer Quiz")
playing = input("Do you want to play 'Yes or No' : ")
if playing.lower() != 'yes':
    quit()
print("Okay Let's play")
score =0
answer = input("What does CPU stands for ? ")
if answer.lower() == 'central processing unit':
    print("Correct!")
    score+=1
else : print("Incorrect!")
answer = input("What does GPU stands for ? ")
if answer.lower() == 'graphics processing unit':
    print("Correct!")
    score+=1
else : print("Incorrect!")
answer = input("What does RAM stands for ? ")
if answer.lower() == 'random access memory':
    print("Correct!")
    score+=1
else : print("Incorrect!")
print(f"You got {score} questions correct")
print(f"You got {(score/3) *100}%")

