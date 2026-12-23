def even(a):
    for i in range(1, a + 1):
        if i % 2 == 0:
            print(i)

def main():
    no = int(input("Enter number: "))
    even(no)

if __name__ == "__main__":
    main()