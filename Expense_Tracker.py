ex=[{"food": 100},
    {"cloths":200},
    {"travel": 500}]
while True:
    
    print(" 1: Add expense","2: Remove expense","3: Calc Total expense","4: Find highest expense","5: Exit\n")
    try:
        a=int(input("Which function do you want to perform? \n"))
    except ValueError:
        print("please enter a valid number")
    if(a==1):
        c=input("enter expense name : ")
        b=int(input("enter amount : "))
        ex.append({c:b})
        print(ex)
    elif(a==2):
        d=int(input("which index no expense do you want to remove?"))
        ex.pop(d)
        print(ex,"\n")
    elif(a==3):
        t=0
        for i in ex:
            t=t+list(i.values())[0]
        print(t)
    elif(a==4):
        e=0
        for i in ex:
            if(e<list(i.values())[0]):
                e=list(i.values())[0]
                name=list(i.keys())[0]
        print(f"{name}",e)
    elif(a==5):
        print("exiting the program.....")
        break
    else:
        print("invalid number")
        continue
