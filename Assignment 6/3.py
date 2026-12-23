def square(a):
    result = 0
    result = a*a
    return result
def main():
    no = int(input("Enter the number:"))
    ans = square(no)
    print("Square is:",ans)

if __name__ =="__main__":
    main()