import random
number =random.randint(1,100)
attempts = 0
max_attempts =5
print("Hello player!")
print("Welcome to the game")
print("🎲 Guess the number (1-100)")
while attempts< max_attempts :
    try:
        
        guess =int(input(f"Attempts{attempts+1} : Enter your guess : "))
        attempts+=1 
        if guess == number :
            print(f"🥳Congratulations you guessed the number {number}")
            
        elif guess > number :
            print("📈 Too High!")
            print("Retry")
            
        elif guess < number :
            print("📉 Too Low!")
            print("Retry")
        
    
    except ValueError:
         print("Enter a Valid number")
if attempts == max_attempts and guess!= number :
    print(f"😥 Out of attempts ! The number was {number}")    

