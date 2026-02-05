# Password Generator
# Internship Mini Project

import random

print("---- PASSWORD GENERATOR ----")

length = int(input("Enter password length: "))

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*()"

all_chars = letters + numbers + symbols

password = ""

for i in range(length):
    password = password + random.choice(all_chars)

print("Your generated password is:", password)
