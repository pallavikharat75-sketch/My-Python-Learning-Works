#1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number

CheckSquare = lambda No: No * No
    
def main():
    Data = [1,2,3,4,5,6]
    print("input Data: " , Data)

    MData = list(map (CheckSquare, Data))
    print("Data after Map(Square of entered data) : ", MData)

if __name__ == "__main__":
    main()





# Output
#input Data:  [1, 2, 3, 4, 5, 6]
#Data after Map(Square of entered data) :  [1, 4, 9, 16, 25, 36]