import random as rand

#Range Definition
def get_range():
    j=int(input("Enter the Highest Range Value: "))
    return j

#Highest value in range
highest=get_range()

#Random Number
target=rand.randint(0,highest)

#Attempts available
attempt=int(input("Enter no. of guesses: "))

#temp vlaue define
temp=0

while temp<attempt:
    number=int(input(f"Attempt {temp+1}. Your Choice: "))

    if (number>target):
        print("Go Lower")
        temp=temp+1
    elif (number<target):
        print("Go Higher")
        temp=temp+1
    else:
        print("You Won!")
        break

else:
    print(f"No Attempt left. You Lose. The number was {target}")
    exit()
