print("welcome to the gen-z aura check ")
n=int(input("enter your name: "))
score = 0
print("first question do you put alarm before sleep? for yes or no")
a=input("enter your answer:")

if a=="yes".lower():
    score += 800
    print("you gain 800 points!")
else:
    score += 300
    print("you only gain 300 points! because you selected no ")
print("second question do you NOT like to sleep early? for yes or no")

b=input("enter your answer:")
if b=="no".lower():
    score += 1000
    print("you gain 1000 points!")
else:
    score += 300
    print("you only gain 300 points! because you selected no ")
print("third question do you like to touch grass for yes or no")

c=input("enter your answer:")
if c=="yes".lower():
    score += 1000
    print("you gain 1000 points! Respect for doing going and touching some grass")
else:
    score += 300
    print("you only gain 300 points! because you selected no And touch some grass")

print("your total AURA  is:", score)