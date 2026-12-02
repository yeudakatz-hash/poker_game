from .validations import *




def player_turn(player_cards, cards):
    print_hand(player_cards)
    indx = get_index_cards()
    player_cards = throw_cards(player_cards, indx)
    player_cards = add_new_cards(player_cards, cards) 
    print(player_cards)
    return player_cards


def throw_cards(player_cards, indx):
    for i in indx[::-1]:
        player_cards.pop(int(i))
    return player_cards
        
        
def add_new_cards(player_cards, cards):
    for _ in range(5-len(player_cards)):
        player_cards.append(cards.pop(0))
    return player_cards
        
    
    
    
    
def print_hand(hand):
    for i in range(5):
        print(f"[{i}] {hand[i]}", end=" ")
    print()