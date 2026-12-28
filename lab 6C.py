#question 1

total = 0
factorial = 1

for i in range(1, 8):
    factorial *= i
    total += i / factorial

print("Sum of first seven terms =", total)

#question 2

for num in range(900, 1001):
    if num % 2 == 0:
        continue          # even number prime nahi, skip karo

    for i in range(3, num, 2):
        if num % i == 0:
            break         # divisor mil gaya, prime nahi
    else:
        print(num, end=" ")
        
#question 3
        
for i in range(1, 6):
    for j in range(1, 11):
        print("{:02d} X {:02d} = {:02d}".format(i, j, i * j))
    print()