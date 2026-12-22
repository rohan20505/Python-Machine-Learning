def Divisibility():

    A = int(input("Enter a number: "))
    if (A%3==0) and (A%5==0):
        return ("Divisible by 3 and 5")
    else:
        return ("Not Divisible")

def main():
    
    c = Divisibility()
    print(c)

if __name__=="__main__":
    main()

