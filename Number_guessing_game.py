import random
while True:
    x=input("Do you want to play game? ")
    if x.lower() in ("yes", "y"):
        b=random.randint(1,10)
        print("Random number generated successfully")
        a=int(input("Guess the number between 1 to 10: "))
        if(a==b):
            print("congratulations you guesses it correct\n","Your Number = ",a)
        else:
            print("OOPs you failed. Wanna try again\n","The Random number = ",b)
    else:
        break