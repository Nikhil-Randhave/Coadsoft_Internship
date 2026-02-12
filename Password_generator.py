import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()_+"

mix = letters + digits + symbols

size = int(input("How many characters password you want?: "))

created_pass = ""

count = 0
while count < size:
    created_pass = created_pass + random.choice(mix)
    count = count + 1

print("\nYour Secure Password:")
print(created_pass)
