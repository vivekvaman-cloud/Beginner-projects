while True:
    b=input("Do you wanna perform calculation: (y/n):")
    if(b=="y"):
        a=input("Which conversion do you want (C to F/F to c) : ")
        if(a=="C to F"):
            C=float(input("enter Celcius value : "))
            F=(9/5)*C+32
            print("fehrenheit = ", f"{F:.2f}","*F",sep="")
        elif(a=="F to C"):
            F=float(input("enter fehrenheit value : "))
            C=5/9*(F-32)
            print("Celcius = ",f"{C:.2f}","*C",sep="")
        else:
            print("Invalid operation")
    else:
        break