#2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers

CheckEven = lambda No: (No % 2 == 0)
    
def main():
    Data = [1,2,3,4,5,6]
    print("input Data: " , Data)

    FData = list(filter(CheckEven, Data))
    print("Data after filter(Even numbers) : ", FData)

if __name__ == "__main__":
    main()




# Output
#input Data:  [1, 2, 3, 4, 5, 6]
#Data after filter(Even numbers) :  [2, 4, 6]