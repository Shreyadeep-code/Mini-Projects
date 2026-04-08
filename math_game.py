import random
import time
MAX_OPERAND=10
MIN_OPERAND =1
OPERATORS =['+','*','-']
total_problems =10
def generate_Problem():
    left = random.randint(MIN_OPERAND,MAX_OPERAND)
    right= random.randint(MIN_OPERAND,MAX_OPERAND)
    operator=random.choice(OPERATORS)
    exper= str(left)+ operator+str(right)
    answer=eval(exper)
    return exper,answer


wrong =0
print("Hello User")
while True:
    choice =input("press enter to start-> (yes/no) ")
    print("----------------------------------------------------")
    if choice in ['yes','y']:
        while True:
            start_time=time.time()
            for i in range(total_problems):
                exper,answer=generate_Problem()
                guess=input("Problem #"+str(i+1)+') '+exper+'= ')
                while True:
                        if guess==str(answer):
                            break
                        wrong+=1

                        break
                
            end_time =time.time()
            print("------------------------------------------------------")
            print(f"You have solved {total_problems-wrong} problems correctly in {end_time-start_time}")
            break
    else:
        print("Thank you!")
        break