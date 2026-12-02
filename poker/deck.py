from random import shuffle

def create_deck():
    cards = []
    for i in range(1, 14): 
        for j in ("♥", "♦" , "♠" , "♣"): 
            cards.append((i, j))
    shuffle(cards)        
    return cards


