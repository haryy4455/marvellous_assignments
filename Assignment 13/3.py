def ChkPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No and No > 0:
        return True
    else:
        return False

def main():
    Value = int(input("Enter number: "))

    ans = ChkPerfect(Value)

    if ans == True:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()