string = input("Enter Your Word ")
car = input("Please Enter The Character ")
i = 0
count = 0
while (i < len(string)):
    if (string[i] == car):
        count = count + 1
    i = i + 1
print("The Total Number of Times", car, "Has Occurred =", count)