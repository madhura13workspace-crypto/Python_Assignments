def Cube(No):
    return No * No * No

def main():

    No=int(input("Enter number: "))
    print("Cube of number is: ")

    ans=Cube(No)
    print(ans)

if __name__=="__main__":
    main()