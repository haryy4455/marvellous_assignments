#function to accept two numbers and return their multiplication
def multi(no1,no2):
    result = 0
    result = no1*no2
    return result

def main():
    value1 = int(input("Enter first no:"))
    value2 = int(input("Enter second no:"))
    product = multi(value1,value2)
    print("The multiplication of two number is:",product)

if __name__ == "__main__":
    main()