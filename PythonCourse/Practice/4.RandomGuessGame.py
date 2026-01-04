import random

players = ['Ibrahim', 'Ahmed', 'Bilal', 'Ainy']
scores = [0, 0, 0, 0]

while True:
    print("\nPlayers:")
    for i in range(len(players)):
        print(i, players[i], "Score:", scores[i])

    choice = int(input("Select player number (0-3): "))

    if choice < 0 or choice > 3:
        print("Invalid player")
        continue

    print("\nChoose difficulty:")
    print("1 = Easy (1 to 10)")
    print("2 = Medium (1 to 20)")
    print("3 = Hard (1 to 50)")

    level = int(input("Enter level: "))

    if level == 1:
        rand = random.randint(1, 10)
    elif level == 2:
        rand = random.randint(1, 20)
    elif level == 3:
        rand = random.randint(1, 50)
    else:
        print("Invalid level")
        continue

    print(players[choice], "is guessing the number")

    for i in range(3):
        guess = int(input("Enter your guess: "))

        if guess == rand:
            print("Correct!")
            scores[choice] += 1
            break
        elif guess < rand:
            print("Too low")
        else:
            print("Too high")
    else:
        print("You lost. Number was", rand)

    play_again = input("Play another round? (y/n): ")
    if play_again.lower() != "y":
        break

print("\nFinal Scores:")
for i in range(len(players)):
    print(players[i], "=", scores[i])

max_score = max(scores)

print("\nWinner(s):")
for i in range(len(players)):
    if scores[i] == max_score:
        print(players[i])
