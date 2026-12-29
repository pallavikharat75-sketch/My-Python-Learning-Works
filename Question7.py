#7.Write a lambda function using filter() which accepts a list of strings and returns list of string

from functools import reduce

Lststrng = lambda A :list(filter(lambda B: B.isalpha(), A))
        
def main():

    Sent = input("Enter words seperated by space: ").split()

    Ans = Lststrng(Sent)

    print("List of StringS :", Ans)

if __name__ == "__main__":
    main()



#Output
#Enter words seperated by space: India country 123 abscgd7 458
#List of StringS : ['India', 'country']