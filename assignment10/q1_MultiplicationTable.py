def print_multiplication_table(No):
    for i in range(1, 11):
        print(No*i)
        i=i+1

def main():
    No = int(input("Enter a number: "))
    print_multiplication_table(No)

if __name__ == "__main__":
    main()
