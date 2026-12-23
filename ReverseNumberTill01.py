def ReverseOrder(A):
    for i in range(A,0,-1):
        print(i)


def main():
    A = int(input("Enter a number: "))
    ReverseOrder(A)

if __name__=="__main__":
    main()

