from random import randint
#this while is for replaying
while True:
    # variables, pycharm kept bugging me about undefined variables, so I put them here
    goal = ""
    user_answer = ""
    c1 = 0
    bypassall = 123456
    bypasskey = 4242
    streak = 0
    replay = ''

    print("Welcome to the simple number problem solving quiz\n"
          "Before we formaly start -\n"
          "please input the amount of questions you want to answer to complete the quiz (the goal)")
    #this while is for making sure the goal is properly set
    while True:
        #this while loop is for the confirmation
        while True:
            # this while is to make sure the input is an integer
            while True:
                try:
                    goal = int(input("input value:"))
                    break
                except ValueError:
                    print("Sorry, input not allowed, please type an integer")
                    continue
            # and these if statements are to make sure the goal is reasonable (and not negative)
            if goal <= 0:
                print("We do not accept 0 or negative integers as the goal, please try again")
                continue
            elif goal > 30:
                print("Are you sure you want to set the goal this high?\nThe quiz might take a some time if you do")
                confirm = input("input y/n:")
                # This is just incase they accidently made the goal to high
                if confirm == "y":
                    print("okay")
                    break
                elif confirm == "n":
                    print("Please select another value if you do not wish to proceed")
                    continue
                else:
                    print("Please input 'y' or 'n' only")
                    continue

            else:
                print("goal set")
                break

        #Confirmation
        confirm1 = ''
        while confirm1 not in ["y", "n"]:
            confirm1 = input(f"confirm?: (set goal:{goal})\n[y/n]:")
            if confirm1 not in ["y", "n"]:
                print("Sorry, input not allowed, please 'y' or 'n'")
        if confirm1 == "y":
            print("Confirmed, Good luck!")
            break
        else:
            print("Then please input another value")
            continue

    #small little code to makes sure problem is singular if you chose one
    if goal != 1:
        plural = 's'
    else:
        plural = ''
    print(f"\n\nIf you can solve {goal} problem{plural} correctly then you are a winner!\n(please note that there are no prizes for the winner)")

    #Main problem generator code
    while True:

        rand1 = randint(1, 100)
        rand2 = randint(1, 100)
        operation_random = randint(1, 5) #randomizer to chose operation
        c1 += 1 #question counter

        if operation_random == 1: #addition
            question = f"{rand1} + {rand2} = ?"
            answer = rand1 + rand2
        elif operation_random == 2: #subtraction
            question = f"{rand1} - {rand2} = ?"
            answer = rand1 - rand2
        elif operation_random == 3: #multiplication (decreased the 2nd values range to 1-10 otherwise the calculation would be too big)
            rand1 = randint(1, 100)
            rand2 = randint(1, 10)
            question = f"{rand1} * {rand2} = ?"
            answer = rand1 * rand2
        elif operation_random == 4: #Modulus
            question = f"{rand1} % {rand2} = ?"
            answer = rand1 % rand2
        else:
            #division(used modulus to check whether the answer would be an integer)
            while rand1 % rand2 != 0:
                rand1 = randint(1, 100)
                rand2 = randint(1, 30)

            question = f"{rand1} / {rand2} = ?"
            answer = rand1 / rand2
        #to check user answer
        while True:
            try:
                user_answer = int(input(f"question {c1}:{question}\n:"))
                break
            except ValueError:
                print("Sorry, input not allowed, please type an integer") #incase they dont type an integer
                continue
        if user_answer == bypassall:
            print("bypassed all")
            break
        elif user_answer == answer: #correct
            print("Your answer was correct!")
            streak += 1
            print(f"streak:{streak}")
            if streak == goal:
                print(
                    f"You have completed {streak}/{goal} questions\nCongratulations on completing the test"
                    f"You can now proudly say you completed the simple number problem solving quiz\nThank you for participating!")
                break
        elif user_answer == bypasskey: #A little bypass because im lazy
            print(f"answer bypassed\nThe answer was :{answer}")
            streak += 1
            print(f"streak:{streak}")
            if streak == goal:
                print(
                    f"You have completed {streak}/{goal} questions\nCongratulations on completing the test"
                    f"You can now 'proudly' say you ''completed'' the simple number problem solving quiz\nThank you for participating!")
                break
        else: #incorrect
            print(f"incorrect answer\nThe answer was :{answer}\nYou have completed {streak}/{goal} questions"
                  f"Unfortunately you have failed\nThank you for participating!")
            break

    #replay
    while replay not in ["y", "n"]: #makes sure its only y or n
        replay = input("Do you want to try again?\ninput y/n:")
        if replay not in ["y", "n"]:
            print("Sorry, input not allowed, please 'y' or 'n'")

    if replay == "y":
        print("Have Fun!")
        continue
    else:
        print("ok, goodbye")
        break

print("end script") #bye