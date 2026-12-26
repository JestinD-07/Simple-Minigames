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
    print("0. Exit Simple Minigames")
    print("1. Rock, Paper, Scissors")
    print("2. Heads or Tails")
    print("3. Magic 8-Ball")

    game = int(input("select one of the game numbers: "))
    print("-------------------------------------------")
    if game != 0 and game != 1 and game != 2 and game != 3:
        print("Invalid choice!")
        continue

    #EXIT
    if game == 0:
        print("Good Bye!")
        break

    #ROCK PAPER SCISSORS
    elif game == 1:
        print("You have selected: \033[1mRock, Paper, Scissors\033[0m")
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
        if player != 1 and player != 2 and player != 3:
            print("Invalid option, Computer Automatically Wins!")
            continue
        elif player == 1:
            pp = "Rock"
        elif player == 2:
            pp = "Paper"
        elif player == 3:
            pp = "Scissors"

        # RPS OUTCOMES
        print("You selected " + str(pp) + "! The computer selected " + str(cp) + "!")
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

    #HEADS OR TAILS
    if game == 2:
        print("You have selected \033[1mHeads or Tails\033[0m")
        print("1. Heads")
        print("2. Tails")

        # HT COMPUTER PICK
        computer = random.randint(1, 2)
        if computer == 1:
            cp = "Heads"
        elif computer == 2:
            cp = "Tails"

        # HT PLAYER PCIK
        player = int(input("Heads or Tails: "))
        if player != 1 and player != 2:
            print("Invalid option, Computer Automatically Wins!")
            continue
        elif player == 1:
            pp = "Heads"
        elif player == 2:
            pp = "Tails"

        # HT OUTCOMES
        print("You selected " + pp + "! The coin flipped to... " + cp + "!")
        if player == computer:
            print("You \033[1mWIN\033[0m")
        elif player == 1 and computer == 2:
            print("You \033[1mLOSE\033[0m")
        elif player == 2 and computer == 1:
            print("You \033[1mLOSE\033[0m")




