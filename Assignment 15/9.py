from functools import reduce
ProMul = lambda No1, No2  : No1 * No2 

def main():
    Data = [2,3,4,5,6]
    
    Result = reduce(ProMul, Data)
    print("Product of number is  :", Result)
    
if __name__ == "__main__":
    main()