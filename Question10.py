#10.Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers

from functools import reduce

CntEven= lambda A : len(list(filter(lambda x: x % 2 == 0, A)))
        
def main():

    Num = list(map(int, input("Enter numbers seperated by space: ").split()))

    Ans = CntEven(Num)

    print("Count of Even Numbers :", Ans)

if __name__ == "__main__":
    main()



# Output
#Enter numbers seperated by space: 1 2 3 4 5 6 7 8 9 10
#Count of Even Numbers : 5