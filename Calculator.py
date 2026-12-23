def Calculator(a,b):
    print("Addition of a and b is:",a+b)
    print("Subtraction of a and b is:",a-b)
    print("Multiplication of a and b is:",a*b)
    print("Division of a and b is:",a/b)

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    Calculator(a,b)

if __name__=="__main__":
    main()