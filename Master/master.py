import random

colors = ["R", "G", "B", "Y", "W", "P"]

print("les coulers a choisir : R, G, B, Y, W, P en mag")


print("t'as que 10 trials max")

while True:

    secret = [random.choice(colors) for _ in range(4)]

    trials = 0

    while trials < 10:
        guess = input(f"\nil reste {trials + 1}/10 trials, ENTRE TON CHOIX :").upper()

        
        if len(guess) != 4 or any(c not in colors for c in guess):
            print("ton choix n'est pas dans la list des couleur ou bien t'as choisi plus que 4 couleur , par exmple : RGBY")
            continue
        trials += 1


        correct_place = [guess[i] for i in range(4) if guess[i] == secret[i]]

        correct_color = []

        for c in colors:
            count = min(guess.count(c), secret.count(c))
            for _ in range(count):

                if c not in correct_place:

                    correct_color.append(c)

        print(f"Oui : {len(correct_place)}   Non : {len(correct_color) - len(correct_place)}")

        print(f"Choix Incorrect : {[c for c in correct_color if c not in correct_place]}")


        if len(correct_place) == 4:
            print(f" Bravo t'as gagner")
            break

    else:
        print(f"gameover la combinaison est : {''.join(secret)}")
