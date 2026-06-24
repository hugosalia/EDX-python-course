def main():
    difficulty = input("Difficult or Casual? ")
    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("Enter a valid difficulty")
        return
# Return is to tell the programm to NOT keep running (finish run). Not is self-explanatory.
    players = input("Multiplayer or Single-player? ")
    if not (players == "Multiplayer" or players == "Single-player"):
            print("Enter a valid difficulty")
            return
    if difficulty == "Difficult" and players  == "Multiplayer":
         recommend ("Poker")
    elif difficulty == "Difficult" and players  == "Single-player":
         recommend ("Klondike")     
    elif difficulty == "Casual" and players  == "Multiplayer":
         recommend ("Hearts")
    else:
         recommend ("Clock")
def recommend(game):
    print("You might like", game)

main()