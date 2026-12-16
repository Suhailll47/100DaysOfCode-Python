numbers = list(range(2, 101, 2))
total_sum = 0
for i in numbers:
    total_sum += i

print(total_sum)


#another Methode

total2 = 0
for i in range(0, 101):
    if i % 2 == 0:
        total2 +=i
        print(i)