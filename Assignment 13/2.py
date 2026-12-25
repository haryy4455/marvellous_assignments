def AreaCircle(Radius):
    PI = 3.14
    Area = PI * Radius * Radius
    return Area

def main():
    Value = float(input("Enter radius: "))

    ans = AreaCircle(Value)

    print("Area of circle:", ans)

if __name__ == "__main__":
    main()