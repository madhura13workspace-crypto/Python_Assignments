def Operations(No1,No2):
    Addition=No1+No2
    Subtraction=No1-No2 
    Multiplication=No1*No2
    Division=No1/No2
    return Addition, Subtraction, Multiplication, Division

def main():
    print("Enter first number:")
    Value1=int(input())
    print("Enter second number:")
    Value2=int(input())

    Add, Sub, Mul, Div=Operations(Value1,Value2)

    print("Addition is:",Add)
    print("Subtraction is:",Sub)
    print("Multiplication is:",Mul)
    print("Division is:",Div)

if __name__ == "__main__":
    main()