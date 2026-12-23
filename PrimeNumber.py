def PrimeNumber(A):
    if (A>1):
        for i in range(2,int(A**0.5)):
            if(A % i ==0):
                return("Not prime")
            else:    
                return("Prime Number")
        

def main():
    A = int(input("Enter a number: "))
    c = PrimeNumber(A)
    print(c)

if __name__=="__main__":
    main()

