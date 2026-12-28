def main():
    difficulty = input("Difficult or casual ?")
    if not (difficulty == "difficult" or difficulty=="casual"):
        print("enter valid dificulty")
        return

    player = input("single or multi player ?")
    if not (player =="single" or player=="multi"):
        print("enter valid player")
        return

    # if difficulty =="difficult":
    #     if player == "multi":
    #         recommed("poker")
    #     else:
    #         recommed("Klondike")
    # if difficulty =="casual":
    #         if player == "multi":
    #             recommed("hearts")
    #         else:
    #             recommed("clock")


    if (difficulty =="difficult" and player=="multi"):
        recommed("poker")
    elif (difficulty =="difficult" and player=="single"):
        recommed("Klondike")
    elif (difficulty =="casual" and player=="single"):
            recommed("clock")
    else:
         recommed("hearts")

def recommed (game):
    print("game is "+game)

main()