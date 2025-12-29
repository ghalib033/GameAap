p1 = input(" Enter p1 choice ")
p2 = input(" Enter p2 choice ")
if p1 == 'R' and p2 == "P" : print(" Player 2 wins ")
elif p1 == 'R' and p2 == "S" : print(" Player 1 wins ")
elif p1 == 'P' and p2 == "S" : print(" Player 2 wins ")
elif p1 == 'P' and p2 == "R" : print(" Player 1 wins ")
elif p1 == 'S' and p2 == "R" : print(" Player 2 wins ")
elif p1 == 'S' and p2 == "P" : print(" Player 1 wins ")
elif p1 == p2 : print(" It's a tie ")
# Rock Paper Scissors Game
else : print(" Invalid input ")

