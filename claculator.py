i=3
while i==3:
    a=float(input("enter first number : "))
    o=input("enter operator : ")
    b=float(input("enter second number : "))
    if(o=="+"):
        print("sum=",a+b)
    elif(o=="-"):
        print("difference",a-b)
    elif(o=="*"):
        print("product=",a*b)
    elif(o=="/"):
        if(b!=0):
            print("division=",a/b)
        else:
            print("not defined")
    else :
        print("invalid operation")
    c=input("do you want to terminate calculations (y/n):")
    if(c=="y"):
        break
    else:
        pass

