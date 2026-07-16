def squareColor():
    odd = [1,3,5,7]
    even = [2,4,6,8]

    x = int(input("Enter a x axis value: "))
    y = int(input("Enter a y axis value: "))

    # if (x in odd and y in odd) or (x in even and y in even):
    #         print("The coordinates are on the same color square.")
    #         return 1 
    # else :
    #         print("The coordinates are on different color squares.")
    #         return 0  
    if (x + y) % 2 == 0 :
        return 1 
    else :
        return 0 

sc = squareColor()

if sc == 1 :
    print("Black Square")
else :
    print("White Square")
       


