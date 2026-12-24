def ChkGreater(No1,No2):
    if (No1<No2):
        return No2
    else:
        return No1


def main():
    print("greater number is: ")

    ans=ChkGreater(23,24)
    print(ans)

if __name__=="__main__":
    main()
    
