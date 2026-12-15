print("Welcome to BMI calculator ")

height = float(input("Enter your height in centimeters: "))
weight = float(input("Enter your weight in kilograms: "))

bmi = round(weight / (height ** 2))
if bmi < 18.5:
    print("You are underweight")
elif bmi < 25:
    print("You are normal")
elif bmi < 30:
    print("you are overweight")
elif bmi < 35:
    print("You are obese")
else:
    print("you are clinically obese")
