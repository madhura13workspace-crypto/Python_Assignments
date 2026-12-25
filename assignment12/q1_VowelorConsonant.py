def Check(no):
    if no in ('a','e','i','o','u','A','E','I','O','U'):
        print(no,"is a vowel")  
    else:
        print(no,"is a consonant")

no=input("Enter a character: ")
if len(no)>1:
    print("Please enter a single character.")
else:
    Check(no)
