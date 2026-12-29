checkeven = lambda no : True if (no%2==0) else False

def main():
    no1 = int(input("Enter number:")) 
    print("number is even is:",checkeven(no1))

if __name__=="__main__":
    main()