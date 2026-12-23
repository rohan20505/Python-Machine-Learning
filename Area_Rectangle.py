def Area(length,breath):
    return length*breath

def main():
    length = int(input("Enter length of Rectangle: "))
    breath = int(input("Enter breath of Rectangle: "))
    c = Area(length,breath)
    print("Area of Rectangle is: ",c)

if __name__=="__main__":
    main()

    