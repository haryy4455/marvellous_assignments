checkodd = lambda no : True if (no%2==1) else False

def main():
    no1 = int(input("Enter number:")) 
    print("number is odd is:",checkodd(no1))
    
if __name__=="__main__":
    main()