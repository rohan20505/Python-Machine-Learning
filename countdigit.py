def countDigit(A):
    if A == 0:
        return 1
    c=0
    while A>0:
        A = A//10
        c= c+1
    return c

def main():
    A = int(input("Enter a number: "))
    c = countDigit(A)
    print(c)

if __name__=="__main__":
    main()