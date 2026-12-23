def factorial(a):
    result = 1

    for i in range(1, a + 1):
        result = result * i

    return result

def main():
    no = int(input("Enter number: "))
    ans = factorial(no)
    print("Factorial is:", ans)

if __name__ == "__main__":
    main()