def CountDigit(No):
    count = 0

    while No > 0 :
        count = count + 1
        No = No // 10
    print("Count of Digit is : ",count)
    return count 

def main():
    value = int(input("Enter Number : "))

    return CountDigit(value)

if __name__ == "__main__":
    main()