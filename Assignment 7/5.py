def odd(a):
    for i in range(1, a + 1):
        if i % 2 == 1:
            print(i)

def main():
    no = int(input("Enter number: "))
    ans = odd(no)

if __name__ == "__main__":
    main()