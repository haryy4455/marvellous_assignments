#function with paremeter and without paremeters
def addition(value1,value2):
    result =  value1+value2
    return result

def display():
    print("without argument")

def main():
    no1 = 10
    no2 = 15
    sum = addition(no1,no2)
    print("addition is:",sum)
    display()

if __name__ == "__main__":
    main()