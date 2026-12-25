def Palindrome(num):
    if num == num[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")

a = input("Enter a number: ")
Palindrome(a)