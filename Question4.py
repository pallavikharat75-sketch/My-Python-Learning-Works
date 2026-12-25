#4. Write a program which accepts one number and prints binary equivalent

def Binarycheck(No):  
    Binry = ""

    for i in range (No):
        Binry = str(No % 2) + Binry
        No = No // 2
        if No == 0:
            break
      
    print("Binary Equivalent is: ", Binry)   

                     
def main():
    Num= int(input("Enter a Number: "))
  
    Binarycheck(Num)
    
if __name__ == "__main__":
    main()



#Output
#Enter a Number: 10
#Binary Equivalent is:  1010
