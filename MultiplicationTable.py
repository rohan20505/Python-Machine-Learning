def Table(A):
    for j in range(1,11):
        print(A*j)

def main():

    A = int(input("Enter a number: "))
    Table(A)

if __name__=="__main__":
    main()
