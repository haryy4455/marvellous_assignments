Even = lambda No : (No % 2 == 0) 

def main():
    Data = [2,3,4,5,6,7,8]
    Result = list(filter(Even, Data))
    print("Even number in List is :", Result)
    
if __name__ == "__main__":
    main()