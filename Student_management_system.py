s=[{"name":"ayush","roll no": 1},{"name":"ajay","roll no":2}]
while True:
    print(" 1 : add student\n","2 : Delete a student\n", "3 : Display students\n", "4 : exit")
    try:
        a=int(input("which function do want to perform? "))
    except ValueError:
        print("please enter a number")
        continue
    if(a==1):
        try:
            c=int(input("enter student roll no. : "))
            for i in s:
                if(i["roll no"]==c):
                    print("This roll no. already exists.")
                    break
            else:
                b=input("enter student name : ")
                s.append({"name":b,"roll no":c})
        except ValueError:
            print("please enter an integral value.")
    elif(a==2):
        d=int(input("enter roll no : "))
        for i in s:
            if(i["roll no"]==d):
                s.remove(i)
    elif(a==3):
        for i in s:
            print(i)
    elif(a==4):
        break
    else:
        print("task invalid")