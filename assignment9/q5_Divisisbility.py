def Divisibility(No):
    if ((No%3==0) and (No%5==0)):
        return "Divisible by both 3 and 5"
    elif (No%3==0):
        return "Divisible by 3 but no by 5"
    elif(N0%5==0):
        return "Divisible by 5 but no by 4"

def main():
    ans=Divisibility(15)
    print(ans)

if __name__=="__main__":
    main()