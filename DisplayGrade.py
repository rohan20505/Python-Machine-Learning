def Grade(M):
    if M >= 75:
        return "Distinction"
    elif M>=60:
        return "First Class"
    elif M>=50:
        return "Second Class"
    elif M<50:
        return "Fail"

def main():
    M = float(input("Enter your Marks: "))
    c = Grade(M)
    print("Grade is: ",c)

if __name__=="__main__":
    main()

    