import random
active = True
#Initial VARIABLES
player = 0
computer = 0
cp = 0
pp = 0
attempts = 0
while True:
    play = input("Do you want play Simple Minigames (yes or no) : ").lower()
    if play != "yes" and play != "no":
        print("This is not a valid answer - (yes or no)")
        continue
    elif play == "no":
        print("Goodbye!")
        break
    elif play == "yes":
        print("\033[1mSimple Minigames\033[0m")
        print("Here are the games: ")
        print("0. About Simple Minigames")
        print("1. Rock, Paper, Scissors")
        print("2. Heads or Tails")
        print("3. Magic 8-Ball")
        print("4. Guess The Fruit")
        print("5. Dice Roll Battle")
        print("6. Guess The Number")
        print("7. Crack The Code")

        game = int(input("select one of the game numbers: "))
        print("-------------------------------------------")
        if game != 0 and game != 1 and game != 2 and game != 3 and game != 4 and game != 5 and game != 6 and game != 7:
            print("Invalid choice!")
            continue

        #EXIT
        if game == 0:
            print("Well then, not many want to learn about \033[1mSimple Minigames\033[0m\n" \
            "but maybe you are different?!")
            print("So this all started in a hackclub event, named 'VOYAGE'...\n" \
            "I was 15 years old, and I hated programming! But due to critical \n" \
            "circumstances in my Robotics Team, I had to not only balance being \n" \
            "the Lead Builder and Driver, but also help out the programmers...🥺 \n" \
            "and like I said, I barely knew any coding and I hated it, but I was \n" \
            "unwillingly forced into the workforce😭. So I decided to make a software \n" \
            "project on voyage, and lowkey learn a litle bit, so I kinda understand \n" \
            "whats happening. Then I just kinda made this Simple Minigames thing, \n" \
            "because I didn't know what else to code. Yeah, and thats really it...")
            continue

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
            print("You have selected: \033[1mHeads or Tails\033[0m")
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

        #MAGIC 8-BALL
        if game == 3:
            print("You have selected: \033[1mMagic 8-Ball\033[0m")

            # M8B PLAYER PICK
            print("Ask a yes or no question!")
            pp = input()

            # M8B COMPUTER PICK
            responses = ["Yes!", "No!", "Try Again Later!", "Definitely!",
                        "Not Sure!", "Not Likely!", "Maybe!"]
            response = random.choice(responses)
            print(response)

        #GUESS THE FRUIT
        if game == 4:
            score = 0
            print("You have selected: \033[1mGuess The Fruit\033[0m")
            print("You need to get \033[1m5 points\033[0m to win.")

            # GTF LISTS
            fruits = ["grape", "cherry", "mango", "apple", "banana", "orange", "pear"]
            descriptions = {
                "grape": "Obtains a small round shape, usually green or purple in color.",
                "cherry": "It is small, red, and contains a seed in the middle.",
                "mango": "A tropical fruit, in a yellow-orange color.",
                "apple": "Has a crunchy sound, and it can be either Red, Green, or Yellow.",
                "banana": "A curved yellow look, with a peel.",
                "orange": "A round citrus fruit, with an orange peel",
                "pear": "It is sweet in tast, and is wide at the bottom, and narrow at the top."
            }
            used = []


            while len(fruits) > 0:

                # GTF COMPUTER PICK
                cp = random.choice(fruits)
                fruits.remove(cp)
                used.append(cp)
                print("Description of fruit: " + descriptions[cp])

                # GTF PLAYER PICK
                pp = input("What fruit do you think it is: ").lower()

                # GTF OUTCOMES
                if pp == cp:
                    print("Correct!")
                    score += 1
                    print("score: " + str(score))

                else:
                    print("Incorrect!")
                    print("The fruit was " + cp)
                    print("score: " + str(score))

            if score >= 5:
                print("Congratulation, You \033[1mWIN\033[0m")
            else:
                print("You ran out of fruits, You \033[1mLOSE\033[0m")
            print("Final Score: " + str(score) + "/7")

        #DICE ROLL BATTLE
        if game == 5:
            print("You have selected: \033[1mDice Roll Battle\033[0m")

            # DRB PLAYER PICK
            player = input("Please type 'roll' to roll the dice: ").lower()
            if player == "roll":
                pp = random.randint(1, 6)
                print("You rolled " + str(pp))
            else:
                print("You failed to correctly type 'roll', You \033[1mLOSE\033[0m")

            # DRB COMPUTER PICK
            cp = random.randint(1, 6)
            print("Computer rolled " + str(cp))

            # DRB OUTCOMES
            if pp == cp:
                print("It is a \033[1mTIE\033[0m")
            elif pp > cp:
                print("You \033[1mWIN\033[0m")
            elif pp < cp:
                print("You \033[1mLOSE\033[0m")

        # GUESS THE NUMBER
        if game == 6:
            guesses = 1
            guess_needed = True
            print("You have selected: \033[1mGuess The Number\033[0m")
            print("Guess a number I am thinking of, from 1-5... You get 2 guesses.")

        # GTN COMPUTER PICK
            cp = str(random.randint(1, 5))

        # GTN PLAYER PICK
            pp = str(input("Please Input your 1st guess: "))
            if pp == cp:
                print("Wow, you got it on your 1st try, AMAZING JOB!") 
                continue
            pp = str(input("Please Input your 2nd guess: "))
            if pp == cp:
                print("Good job, you guessed correct!")
            else:
                print("You didn't get it, better luck next time!")
                print("The correct number was " + str(cp))

        #HIGHER OR LOWER
        if game == 7:
            pp = 0
            attempts = 10
            print("You have selected: \033[1mHigher Or Lower\033[0m")
            print("You have 10 guesses to guess the correct number!")

        #COMPUTER PICK
        cp = random.randint(1, 1000)

        #PLAYER PICK
        while pp != cp and attempts != 0:
            pp = int(input("Guess what you think the number is (1-1000): "))
            attempts -= 1

        #OUTCOMES
            if pp > cp:
                print("The number is lower! " + str(attempts) + " attempts left...")
            elif pp < cp:
                print("The number is higher! " + str(attempts) + " attempts left...")
            elif pp == cp:
                print("CONGRATS! You \033[1mWIN\033[0m")
                continue
            else:
                print("OH NO! You \033[1mLOSE\033[0m")