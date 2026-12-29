from functools import reduce 

Minimum = lambda No1, No2  : No1 if No1 < No2 else No2

def main():
    Data = [2,3,4,5,6,7,8]
    Result = reduce(Minimum, Data)
    print("Minimum elements in List is :", Result)
    
if __name__ == "__main__":
    main()