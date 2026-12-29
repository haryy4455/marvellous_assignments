CountEven = lambda No : No % 2 == 0
    
def main():
    Data = [2,3,4,5,6]
    
    Result = list(filter(CountEven, Data))
    print("Even numbers is :", Result)
    
if __name__ == "__main__":
    main()