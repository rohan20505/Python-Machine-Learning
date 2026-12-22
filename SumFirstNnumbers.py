def Sum(A):

    Sum = 0
    for i in range(1,A+1):
        Sum = Sum +i
    return Sum

def main():
    A = int(input("Enter number: "))
    c = Sum(A)
    print(c)

if __name__=="__main__":
    main()

    