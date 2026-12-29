maximum = lambda a,b : a if a>b else b

def main():
    no1 = int(input("Enter first number:"))
    no2 = int(input("Enter second number:"))
    result = maximum(no1,no2) 
    print("maximum is:",result)
    
if __name__=="__main__":
    main()