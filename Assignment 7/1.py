def table(a):
    for i in range(1,11):
        result =  a * i
        print(result)     
    
def main():
    no = int(input("Enter no:-"))
    table(no)
    
if __name__ == "__main__":
    main()