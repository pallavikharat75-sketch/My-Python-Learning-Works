#6.Write a lambda function using reduce() which accepts a list of numbers and returns Minimum element

from functools import reduce

MinNo = lambda A,B: A if A < B else B
        
def main():
    Data = [1,2,3,4,5,6]
    print("input Data: " , Data)

    RData = reduce(MinNo, Data)
    print("Data after Reduce(Minimum element) :", RData)

if __name__ == "__main__":
    main()




#Output
#input Data:  [1, 2, 3, 4, 5, 6]
#Data after Reduce(Minimum element) : 1