#5. Write a lambda function using reduce() which accepts a list of numbers and returns Maximum element

from functools import reduce

MaxNo = lambda A,B: A if A > B else B
        
def main():
    Data = [1,2,3,4,5,6]
    print("input Data: " , Data)

    RData = reduce(MaxNo, Data)
    print("Data after Reduce(Maximum element) :", RData)

if __name__ == "__main__":
    main()



# Output
#input Data:  [1, 2, 3, 4, 5, 6]
#Data after Reduce(Maximum element) : 6