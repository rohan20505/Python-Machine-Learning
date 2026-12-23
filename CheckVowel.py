def Vowel(V):
    
    if (V=="a" or V=="e" or V=="i" or V=="o" or V=="u"):
        return("Vowel")
    else:
        return("Not Vowel")

def main():
    A = input("Enter Character: ")
    V = A.lower()
    c = Vowel(V)
    print(c)

if __name__=="__main__":
    main()

    