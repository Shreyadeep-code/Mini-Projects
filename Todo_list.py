todo_list =[]
def show_tasks():
    if not todo_list:
        print("No tasks yet.")
        
    else:
        for i ,task in enumerate(todo_list,1):
            print(f"{i}.{task}")

def Add_task(task):
   
    todo_list.append(task)  
    print("task added")       

def Delete_task(i):
    
    if(0<i<=len(todo_list)):
         removed = todo_list.pop(i-1)
         print(f"deleted :{removed}")
    else:
       print("Invalid option")
    

while True:
    print("====Select an option====")
    print("1.View Tasks")
    print("2.Add Task")
    print("3.Delete Task")
    print("4.Update Task")
    print("5.Exit")
    print("\n")
    choice =input("your choice : ")

    if choice =='1':
      show_tasks()
    elif choice == '2':
      task = input("enter the task to be added : ")
      Add_task(task)
    elif choice == '3':
      show_tasks()
      try:
         ind = int(input("enter the task number to delete : "))
         Delete_task(ind)
      except ValueError:
         print("Please esnter a valid number")
    elif choice == '4':
      print("Good bye!")
      break
    else:
       print("invalid option")
    print("---------------------------------------------------------------------------------------")