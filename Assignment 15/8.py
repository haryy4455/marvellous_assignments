ChkDivisible = lambda No : No % 3 == 0 and No % 5 == 0 

def main():
    Data = [2,3,5,8,10,9,15]
    
    Result = list(filter(ChkDivisible, Data))
    print("Result :", Result)
    
if __name__ == "__main__":
    main()