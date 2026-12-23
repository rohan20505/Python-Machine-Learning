def SumDigit(A):
    c=0
    while A>0:
        c = c +(A % 10)
        A = A //10
    return c

def main():
    A = int(input("Enter a number: "))
    c = SumDigit(A)
    print(c)

if __name__=="__main__":
    main()