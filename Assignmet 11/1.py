def prime(a):
    for i in range(2,a):
        if a % i == 1:
            return True
        
def main():
    no = int(input("Enter a number:"))
    if prime(no):
        print("it is prime")
    else:
        print("not prime")

if __name__ == "__main__":
    main()    