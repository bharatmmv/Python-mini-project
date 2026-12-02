import random

def pred(n,number,guess):
    i=0
    while n>i:

     if guess==number:
        print("You predict the right ansdweer")
     elif guess>number:
        print("You are too low")
     else:
        print("You are too high")        

     i+=1   




level=input("Enter the Level HARD or LOW").upper()
number=random.randrange(1,100)
guess=int(input("Enter the number betweeen 1-100"))
if level =="HARD":
    print("HARD")
    pred(5,number,guess)
elif level=="LOW":
    print("Low") 
else:
    print("Enter the werite value")   