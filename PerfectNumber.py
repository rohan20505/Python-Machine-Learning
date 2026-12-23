def perfectno(A):
    if A<0 or A!= int(A):
        return "Not Perfect Number"

    Sum = 0
    for i in range(1,int(A)):
        if A%i == 0:
            Sum = Sum + i

    if Sum == A:
        return "Perfect Number."
    else:
        return "Not Perfect Number"


def main():
    A = float(input("Enter a number: "))
    c = perfectno(A)
    print(c)

if __name__=="__main__":
    main()

    