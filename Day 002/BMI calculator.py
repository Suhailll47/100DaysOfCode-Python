# Don't change the code below

height = float(input("Enter your height in m: "))
weight = float(input("Enter your weight in kg: "))

bmi = weight / float(height ** 2)

# round it to 2 decimal places
bmi = round(bmi, 2)

#print the result to the window
print(bmi)