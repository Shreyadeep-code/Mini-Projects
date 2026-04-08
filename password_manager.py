from cryptography.fernet import Fernet
import os
def generate_key():
    key =Fernet.generate_key()
    with open("key.key","wb") as key_file:
        key_file.write(key)

def load_key():
   if not os.path.exists("key.key"):
       print("key file not exists Generating new one")
       generate_key()
   return open("key.key","rb").read()
   
key=load_key()
fer=Fernet(key)
def view():
    try:
        with open("password.txt","r") as f:
            for line in f.readlines():
                data=line.rstrip()
                if not data :continue
                try:
                    user,passw=data.split('|',1)
                    print("User : ",user," | Password : ",fer.decrypt(passw.encode()).decode())
                except Exception as e:
                    print(f"Error decrypting_line : {line.strip()}, Error :{e}")
    except FileNotFoundError:
        print("file not fouund!")



def add():
    name=input("Input user name : ")
    pwd =input("Enter your password : ")
    with open("password.txt",'a')as f:
        f.write(name +"|"+fer.encrypt(pwd.encode()).decode()+"\n")
    print("password added sucessfully")
print("Hello user!")
while True:
    mode=input("Would you want to add password or view the existing password choose(add/view),or 'q for quit : ").lower()
    if mode =='q':
        break
    if mode in ['view','v']:
        view()
    if mode in ['add','a']:
        add()
