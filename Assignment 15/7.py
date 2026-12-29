StringSize = lambda Name : len(Name) > 5

def main():
    Data = ["Marvellous", "Pune","aditya" ,"Data", "python"]
    
    Result = list(filter(StringSize, Data))
    print("Result :", Result)
    
if __name__ == "__main__":
    main()