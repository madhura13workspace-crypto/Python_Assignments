def factorial(No):
    f=1
    for i in range(No,0,-1):
        f=f*i

    return f
        

def main():
    No = int(input("Enter a number: "))
    ans=factorial(No)
    print("Factorial is:",ans)

if __name__ == "__main__":
    main()
