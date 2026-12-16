import random

small_letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
           'm', 'n', 'o', 'p','q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

cap_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O',
               'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']

symbols = ['@', '#', '$', '%', '^', '&', '*', '(', ')', '+', '-', '!', '~']


print("Welcome to the Pypassword Generator")
nr_numbers = int(input("How many number do you want to include: "))
nr_capital_letters = int(input("How many capital letters do you want to include: "))
nr_small_letters = int(input("How many small letters do you want to include: "))
nr_symbols = int(input("How many symbols do you want to include: "))

password = []

for i in range(nr_small_letters):
    password += random.choice(small_letters)
for i in range(nr_capital_letters):
    password += random.choice(cap_letters)
for i in range(nr_numbers):
    password += random.choice(numbers)
for i in range(nr_symbols):
    password += random.choice(symbols)

# This is the original password
print(password)

#This is the shuffled password
random.shuffle(password)
password = "".join(password)

print(password)




