def ChkGreater(a,b):
    if (a > b):
        return a
    else:
        return b

def main():
    no1 = input("Enter first number:")
    no2 = input("Enter second number:")
    ans=ChkGreater(no1,no2)
    print("greater no is:-",ans)

if __name__ == "__main__":
    main()     