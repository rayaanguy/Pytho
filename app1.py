print("Welcome to the gen-z life style and culture quiz!")
name=input("Please enter your name: ")
score = 0
a=(input("do you wanna know about gen-z style and culture? yes or no :"))
if a=="yes":
    score += 1
    print("gen-z like clothes that are very comfortable and casual.they prefer over-sized hoddies ")
    b=(input("do you wanna know about gen-z music? yes or no :"))
    if b=="yes":
        score += 1
        print("gen-z likes music that is energetic and has a strong beat.")
    else:
        print("Okay, maybe next time! if you want to know just restart the program and type yes")
else:
    print("Okay, maybe next time! if you want to know just restart the program and type yes")
c=(input("do you wanna know about gen-z movies? yes or no: "))
if c=="yes":
    score += 1
    print("gen-z likes movies that are entertaining and have a good storyline.")
else:
    print("Okay, maybe next time! if you want to know just restart the program and type yes")
  jj
    
print("Your score is:", score, "/3 and", name, "have learned about gen-z lifestyle and culture ")