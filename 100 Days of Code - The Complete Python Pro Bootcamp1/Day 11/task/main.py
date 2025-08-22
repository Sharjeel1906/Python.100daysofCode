import random
print("Welcome to number guessing game !!")
print("I am thinking a number between 1 to 100")
difficulty = input("Please choose your difficulty !! Easy/Hard")
if difficulty=="easy":
    print("You have 10 attempts")
    def game():
        attempts = 10
        choice = random.randint(1,100)
        found = True

        while found:
            user = input("Guess the number:")
            if int(user)<choice:
                print("The number is too small")
                attempts-=1
                if attempts==0:
                    print("you have lost the game")
                    found = False
            elif int(user)>choice:
                print("The number is too large")
                attempts-=1
                if attempts==0:
                    print("you have lost the game")
                    found = False
            else:
                print("you guessed right!!")
                found=False
    game()
else:
    print("You have 5 attempts")
    def game():
        attempts = 5
        choice = random.randint(1,100)
        found = True
        while found:
            user = input("Guess the number:")
            if int(user)<choice:
                print("The number is too small")
                attempts-=1
                if attempts==0:
                    print("you have lost the game")
                    found = False
            elif int(user)>choice:
                print("The number is too large")
                attempts-=1
                if attempts==0:
                    print("you have lost the game")
                    found = False
            else:
                print("you guessed right!!")
                found=False
    game()


