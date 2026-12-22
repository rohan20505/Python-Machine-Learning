def Factorial(A):
    fact = 1
    for i in range(A,1,-1):
        fact = fact*i
    
    return fact

def main():
    A = int(input("Enter number: "))
    c = Factorial(A)
    print(c)
if __name__=="__main__":
    main()

