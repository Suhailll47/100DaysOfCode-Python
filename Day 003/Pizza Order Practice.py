print("Welcome to Python pizza Deliveries")
size = input("What size pizza do you want? S, M, or L ")
add_pepperoni = input("Add pepperoni? Y or N ")
extra_cheese =  input("Add extra cheese? Y or N ")


bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
else:
    bill += 25

if add_pepperoni == "Y":
    if size == "S":
        bill += 3
    else:
        bill +=2

if extra_cheese == "Y":
    if size == "S":
        bill += 1

print(f"You total bill is ${bill}")