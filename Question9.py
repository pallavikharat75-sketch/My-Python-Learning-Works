#9.Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements

from functools import reduce

Lstproduct= lambda A : reduce(lambda x, y: x * y, A)
        
def main():

    Num = list(map(int, input("Enter numbers seperated by space: ").split()))

    Ans = Lstproduct(Num)

    print("Product of all elements :", Ans)

if __name__ == "__main__":
    main()




# Output 
#Enter numbers seperated by space: 2 4 6 8
#Product of all elements : 384   