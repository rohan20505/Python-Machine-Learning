def binaryEqui(A):
    binary = ""
    if A == 0:
        binary = 0
    else:
        while A>0:
            r = A%2
            binary = str(r) + binary
            A = A//2
    return(binary)

def main():
    A = int(input("Enter a number: "))
    c = binaryEqui(A)
    print(c)

if __name__=="__main__":
    main()

    