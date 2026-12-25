def Grade(n):
    if (n>=75):
        print("distinction")
    elif(n>=60):
        print("first class")
    elif(n>=50):
        print("second class")
    else:
        print("fail")

a=int(input("enter num: "))
Grade(a)