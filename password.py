import random
chars = "1234567890abcdefghijklmnopqrstuvwxyz()!@#$%^&*"
password =""
length =int(input("Enter Password length : "))
for i in range(length):
    password += random.choice(chars)
print(password)