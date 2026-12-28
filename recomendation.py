def main():
    difficulty = input("do you prefer difficult or casual games? ")
    player = input("do you prefer single player or multiplayer games? ") 
    
    if difficulty == "difficult": 
        if player == "multiplayer":
            recommendation("poker")
        elif player == "single player":
             recommendation("klondike")
        else :
             print("invalid input player")
    elif difficulty == "casual":
        if player == "multiplayer":
              recommendation("heats")
        elif player == "single player":
               recommendation("clock")
        else :
               print("invalid input player")
    else:
        print("invalid input difficulty")

  



def recommendation(game):
    print("you might like "+game)    

main()