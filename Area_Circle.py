def Area(R):
    return (3.1415*R*R)

def main():
    R = int(input("Enter Radius of Circle: "))
    c = Area(R)
    print("Radius of Circle: ",c)

if __name__=="__main__":
    main()

    