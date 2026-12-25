def Count(num):
    count = 0

    while num > 0:
        num = num // 10
        count += 1

    print("Number of digits:", count)

a=int(input("Enter a number: "))
Count(a)

