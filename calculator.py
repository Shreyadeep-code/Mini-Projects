def Add(x,y):
    return x+y
def Substract(x,y):
    return x-y
def Multiply(x,y):
    return x*y
def Divide(x,y):
    if(y==0):
        print("Division by zero error")
        return
    return x/y
def Power(x,y):
    return x**y
def show_hist():
    with open('cal_hist','r')as f:
        for i in f.readlines():
                
            print(i)
            

def Factorial(x):
    fac =1
    i=1
    while i<=x :
        fac *=i
        i+=1 
    return fac
while True:
    print("====Welcome To My Calculator====")
    print("1.Addition '+'")
    print("2.Subtration '-'")
    print("3.Multiplication '*'")
    print("4.Division '/'")
    print("5.Power '^'")
    print("6.Factorial '!'")
    print("7.Show History 'h'")
    print("8.Exit 'x'")

    op =input("select an operation: ")
    if(op=='x'):
        print("Good bye!")
        break
    if(op=='h'):
        show_hist()
        continue
    x =float(input("Enter the first number: "))
    if op=='!' :
        result =Factorial(x)
        print("Result :",result)
        continue
    y =float(input("enter the second number: "))
    if(op == '+'):
        result = Add(x,y)
    elif(op=='-'):
        result= Substract(x,y)
    elif(op=='*'):
        result= Multiply(x,y)
    elif(op=='/'):
        result=  Divide(x,y)
    elif(op=='^'):
        result = Power(x,y)
    else:
        print("Invalid operation!")
    print("Result :",result)
    with open('cal_hist','a') as f:
        f.write(str(x)+' '+op+' '+str(y)+" = "+ str(result)+'\n')
    print("-------------------------------------------------------------------------------------------")
