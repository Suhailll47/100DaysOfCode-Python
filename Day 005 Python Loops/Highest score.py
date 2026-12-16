student_scores = input("Input a list of student scores ").split()
total_score = 0
for n in range(0, len(student_scores)):
    student_scores[n] = int(student_scores[n])
print(student_scores)

#calculate the highest score from the input values
highest_score = 0
for i in student_scores:
    if highest_score <= i:
        highest_score = i
print(f"The highest score in the class is {highest_score}")