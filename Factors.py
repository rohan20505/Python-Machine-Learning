def Factors(A):
    for i in range(1,A+1):
        if A%i==0:
            print(i)

def main():
    A = int(input("Enter a number: "))
    Factors(A)

if __name__=="__main__":
    main()
