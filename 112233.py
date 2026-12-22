import random    
print("Hi I am Roboto")
print("Do you Want to Play a Game of Fortune")
a = input("Answer Y/N: ")
Yes = True
while Yes:
    if a == "Y":
        print("Lets Play")
        print("I will think of a number between 0 - 9, and you have to Guess it.")
        print("If you guess it correct I will award you.")
        print("You will have Total 5 Chances")
        lista=[0,1,2,3,4,5,6,7,8,9]
        b = random.choice(lista)
        print("Now Guess")
        win = False
        counter = 0
        while counter < 5:
            c = int(input("Enter Your Guess: "))
            counter += 1
            if c == b:
                win = True
                print("You Win!!!!!!")
                break
        if win == True:
            print("Willing To play more: ")
            a = input("Enter Y/N : ")
            if a == "Y":
                Yes = True
            else:
                Yes = False
        elif win == False:
            print("Shit! You can't Guesss")
            print("Better Luck Next Time")
            t = input("Are You willing to play more Y/N: ")
            if t == "Y":
                Yes = True
            else:
                Yes = False
    elif a == "N":
            print("At Least try")
            a = input("Y/N : ")
            if a == "Y":
                Yes = True
            else:
                Yes = False
        
