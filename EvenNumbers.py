def EvenNumbers(A):
    for i in range(1,A+1):
        if (i % 2 == 0 ):
            return(i)

def main():
    
    A = int(input("Enter number: "))
    c = EvenNumbers(A)
    print(c)

if __name__=="__main__":
    main()

