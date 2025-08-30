num = int(input("Enter a Number "))
t = num
numlen = 0
while t > 0:
    numlen = numlen + 1
    t = int(t / 10)
if numlen >= 4:
        numlen = int(numlen / 2)
        c = 0
        while num > 0:
            r = num % 10
            if c == numlen:
                mid1 = r
            elif c == (numlen - 1):
                mid2 = r
            num = int(num / 10)
            c = c + 1
        product = mid1 * mid2
        print("Product of Mid Digits ", product)
else:
    print("It Is Not a 4 or more than 4 digits Number")
