Square = lambda No : No * No 

def main():
    Data = [2,3,4,5,6,7,8]
    Result = list(map(Square, Data))
    print("Square the number in List is :", Result)
    
if __name__ == "__main__":
    main()