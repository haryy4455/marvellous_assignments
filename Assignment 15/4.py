from functools import reduce 

Addition = lambda No1, No2  : (No1 + No2) 

def main():
    Data = [2,3,4,5,6,7,8]
    Result = reduce(Addition, Data)
    print("Addition of all elements in List is :", Result)
    
if __name__ == "__main__":
    main()