#8.Write a lambda function using filter() which accepts a list of numbers and returns list of numbers


from functools import reduce

Lstnos = lambda A :list(filter(lambda B: B > 0, A))
        
def main():

    Num = list(map(int, input("Enter numbers seperated by space: ").split()))

    Ans = Lstnos(Num)

    print("List of Numbers :", Ans)

if __name__ == "__main__":
    main()



#Output
#Enter numbers seperated by space: 4 3 -1 3 9 30 40 100 -40 -20
#List of Numbers : [4, 3, 3, 9, 30, 40, 100]
