divisible = lambda no : True if (no%5==0) else False

def main():
    no1 = int(input("Enter number:")) 
    print("divisible by 5:",divisible(no1))
    
if __name__=="__main__":
    main()