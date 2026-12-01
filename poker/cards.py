from .validations import *



def div_cards(cards):
    player_cards, computer_cards, cards = cards[0:5], cards[5:10], cards[10:]
    return player_cards, computer_cards, cards



def throw_cards(player_cards, indx):
    for i in indx[::-1]:
        player_cards.pop(int(i))
    return player_cards
        
        
def add_new_cards(player_cards, cards):
    for _ in range(5-len(player_cards)):
        player_cards.append(cards.pop(0))
    return player_cards
        
def change_cards(player_cards, cards):
    print(player_cards)
    indx = get_index_cards()
    player_cards = throw_cards(player_cards, indx)
    player_cards = add_new_cards(player_cards, cards) 
    print(player_cards)
    