def Sum(No):
    sum=0
    for i in range(1, No+1):
        sum=sum+i
        i=i+1
    return sum

def main():
    No = int(input("Enter a number: "))
    ans=Sum(No)
    print("Sum is:",ans)

if __name__ == "__main__":
    main()
