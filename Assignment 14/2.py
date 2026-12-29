cube = lambda no : no**3

def main():
    no1 = int(input("Enter number:"))
    result = cube(no1) 
    print("cube is:",result)

if __name__=="__main__":
    main()