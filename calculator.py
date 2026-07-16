simbols = ['+', '-', '*', '/' , '%']
def calculat():
    print(simbols)
    s = input("Select Simbol :")
    if s in simbols :
        a = float(input("Enter number :"))
        b = float(input("Enter number :"))
        if  s == "+":
            print("Addition is :" , a+b )
        elif s == "-":
            print("Subtraction is :", a-b)
        elif s == "*":
            print("Multiplication is :", a*b)
        elif s == "/":
            print("Divition is :", a/b)
        elif s == "%":
            print("Remender is :", a%b)
    else :
        print("Invalid Simbol")
calculat()
