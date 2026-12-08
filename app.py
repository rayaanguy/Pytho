print("Welcome to my first python program ")
a=input("Please enter your name: ")
print("hi", a, "are you ready to see my python program?")

score = 0

print("In this project // i will ask genz question you need to answer them and if you pass you get a gen-z certificate ")
print("what is carpe-diem ? \n a) seize the day \n b) bad and bad  \n c) ok ")
b=input("Please enter your answer: ")
if b=="a":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect answer! The correct answer is a) seize the day")
print("what gen z like working in \n a) loudly  \n b) light \n c) dark  ")
c=input("Please enter your answer: ")
if c=="c":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect answer! The correct answer is c) dark")
print("when genz generation start \n a) 2000 \n b) 2011 \n c) 1990 ")

b=input("Please enter your answer: ")
if b=="b":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect answer! The correct answer is b) 2011")

print(f"Your total score is {score} out of 3")
if score == 3:
    print("Congratulations! ", a ," have passed the quiz and earned a Gen-Z certificate! ")
else:
    print("Sorry, ", a ," you did not pass the quiz. Better luck next time!")
