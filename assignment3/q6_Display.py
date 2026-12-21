import sys

def main():
    print("Enter a number: ")
    No= input()

    print("Data type: ", type(No))
    print("memory address: ",id(No))
    print("Size of variable: ",sys.getsizeof(No))




if __name__ == "__main__":
    main()