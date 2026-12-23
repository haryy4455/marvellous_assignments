def cube(a):
    result = 0
    result = a*a*a
    return result
def main():
    no = int(input("Enter the number:"))
    ans = cube(no)
    print("cube is:",ans)

if __name__ =="__main__":
    main()