def Palindrome(A):
    rev = 0
    while A>0:
        d = A % 10
        rev = rev * 10 + d
        A = A // 10
    return rev

def main():
    A = int(input("Enter a number: "))
    c = Palindrome(A)

    if (A==c):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__=="__main__":
    main()

    