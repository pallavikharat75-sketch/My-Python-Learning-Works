#3. Write a lambda function using filter() which accepts a list of numbers and returns a list of Odd numbers

CheckOdd = lambda No: (No % 2 != 0)
    
def main():
    Data = [1,2,3,4,5,6]
    print("input Data: " , Data)

    FData = list(filter(CheckOdd, Data))
    print("Data after filter(Odd numbers) : ", FData)

if __name__ == "__main__":
    main()




# Output    
#input Data:  [1, 2, 3, 4, 5, 6]
#Data after filter(Odd numbers) :  [1, 3, 5]