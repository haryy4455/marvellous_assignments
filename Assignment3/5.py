def multi():
    value1 = int(input("Enter first no:"))
    value2 = int(input("Enter second no:"))
    product = value1*value2
    print("Multiplication is:",product)

def display():
    print("inside display")

if __name__ == "__main__":
    display()
    multi()