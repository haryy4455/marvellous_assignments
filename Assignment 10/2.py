def summation(a):
    result = 0

    for i in range(1, a + 1):
        result = result + i

    return result

def main():
    no = int(input("Enter number: "))
    ans = summation(no)
    print("Sum is:", ans)

if __name__ == "__main__":
    main()