#4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements

from functools import reduce

Addition = lambda A,B: A + B
        
def main():
    Data = [1,2,3,4,5,6]
    print("input Data: " , Data)

    RData = reduce(Addition, Data)
    print("Data after Reduce(Addition of all elements) :", RData)

if __name__ == "__main__":
    main()




# Output
#input Data:  [1, 2, 3, 4, 5, 6]
#Data after Reduce(Addition of all elements) : 21