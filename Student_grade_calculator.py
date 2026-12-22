marks=[]
total_marks=0
for i in range(5):
    a=float(input("enter your marks : "))
    marks.append(a)
    total_marks+=marks[i]
print("Total =",total_marks)
percentage=(total_marks/500)*100
print("Percentage =",percentage)
if(percentage>=90):
    print("Grade A")
elif(percentage>=80):
    print("Grade B")
elif(percentage>=70):
    print("Grade C")
elif(percentage>=60):
    print("Grade D")
elif(percentage>=50):
    print("Grade E")
elif(percentage>=40):
    print("Grade F")
elif(percentage<40):
    print("fail")
else:
    print("Invalid Marks")
