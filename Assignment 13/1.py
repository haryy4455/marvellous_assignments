def AreaRectangle(Length, Width):
    Area = Length * Width
    return Area

def main():
    Value1 = float(input("Enter length: "))
    Value2 = float(input("Enter width: "))

    ans = AreaRectangle(Value1, Value2)

    print("Area of rectangle:", ans)

if __name__ == "__main__":
    main()