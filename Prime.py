lower = int(input("Enter The Lower Range "))
upper = int(input("Enter The Upper Range "))
print("The Prime Numbers Between", lower, "and" ,upper, "are")
for num in range(lower, upper + 1):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num)