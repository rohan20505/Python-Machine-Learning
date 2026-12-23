def Number(N):
    for i in range(1,N+1):
        print(i)

def main():
    N = int(input("Enter number: "))
    Number(N)
    
if __name__=="__main__":
    main()