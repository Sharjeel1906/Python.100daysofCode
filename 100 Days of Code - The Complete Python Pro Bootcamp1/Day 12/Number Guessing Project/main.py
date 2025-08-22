from art import logo
print(logo)
print("Welcome to number guessing game !")
print("I am thinking a number between 1 to 100")
difficulty = input("Please choose your difficulty. Easy or Hard :")
if difficulty == "hard":
    print("You have 5 attempts")
    def game():
        import random

        target = random.randint(1, 100)
        #print(target)
        attempts = 5
        you_won = True
        while you_won:
            user_choice = int(input("Guess the number"))
            if user_choice != target:

                attempts -= 1
                if attempts == 0:
                    you_won = False
                    print("_____YOU LOSE_____")
            if user_choice == target:
                you_won = False
                print("Congratulation You Won !")
            elif user_choice > target:

                print("The number is too high")
                print(f"You have {attempts} attempts left")
            else:
                print("The number is too low ")

                print(f"You have {attempts} attempts left")


    game()
else:
    print("You have 10 attempts")


    def game():
        import random
        target = random.randint(1, 100)
        #print(target)
        attempts = 10
        you_won = True
        while you_won:
            user_choice = int(input("Guess the number"))
            if user_choice != target:

                attempts -= 1
                if attempts == 0:
                    you_won = False
                    print("_____YOU LOSE______")
            if user_choice == target:
                you_won = False
                print("Congratulation You Won !")
            elif user_choice > target:
                print("The number is too high")
                print(f"You have {attempts} attempts left")
            else:
                print("The number is too low ")

                print(f"You have {attempts} attempts left")


    game()


