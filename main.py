import random
active = True
#RPS VARS
player = 0
computer = 0
cp = 0
pp = 0
while True:
    print("\033[1mSimple Minigames\033[0m")
    print("Here are the games: ")
    print("1. Rock, Paper, Scissors")
    print("2. Heads or Tails")
    print("3. Magic 8-Ball")
    game = int(input("select one of the game numbers: "))

    #ROCK PAPER SCISSORS
    if game == 1:
        print("You have selected: Rock, Paper, Scissors")
        print("----------------------------------------")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        

        # RPS COMPUTER PICK
        computer = random.randint(1, 3)
        if computer == 1:
            cp = "Rock"
        elif computer == 2:
            cp = "Paper"
        elif computer == 3:
            cp = "Scissors"

        # RPS PLAYER PICK
        player = int(input("Rock Paper Scissors Shoot  --> "))
        if player == 1:
            pp = "Rock"
        elif player == 2:
            pp = "Paper"
        elif player == 3:
            pp = "Scissors"

        # RPS OUTCOME
        if player == computer:
            print("It's a \033[1mTIE\033[0m")
        elif player == 1 and computer == 2:
            print("You \033[1mLOSE\033[0m")
        elif player == 1 and computer == 3:
            print("You \033[1mWIN\033[0m")
        elif player == 2 and computer == 1:
            print("You \033[1mWIN\033[0m")
        elif player == 2 and computer == 3:
            print("You \033[1mLOSE\033[0m")
        elif player == 3 and computer == 1:
            print("You \033[1mLOSE\033[0m")
        elif player == 3 and computer == 2:
            print("You \033[1mWIN\033[0m")

            