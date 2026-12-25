def DecimalToBinary(No):
    Binary = bin(No)
    return Binary

def main():
    Value = int(input("Enter number: "))

    ans = DecimalToBinary(Value)

    print("Binary equivalent:", ans)

if __name__ == "__main__":
    main()