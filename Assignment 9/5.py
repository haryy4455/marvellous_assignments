def check(a):
    if a%3 == 0 and a%5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("not divisible")
def main():
    no = int(input("Enter no:-"))
    ans = check(no)
      
if __name__ =="__main__":
    main()
