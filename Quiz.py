q=[
    {"q1":"what is the colour of teeths?",
    "options":["A. white","B. black","C. red","D. green"],
    },
    {"q2":"what is the unit of length in si?",
     "options":["A. cm","B. m","C. g","D. kg"],
     }]
ans=["A","B"]
c=1
points=0
for i in q:
    for key,values in i.items():
        print(key,values)
    a=input(f"enter option {c}: ").upper()
    if(a==ans[c-1]):
        print(f"{c}th answer is correct.")
        points=points+4
    else:
        print("incorrect answer")
    c=c+1
ans1="A : White"
ans2="B: m"
print("Answer 1 ",ans1)
print("Answer 2 ",ans2)
print("Score = ",points)