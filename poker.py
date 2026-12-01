from poker.cards import *
from poker.deck import *



def main():
    for i in range(10):
        cards = create_deck()
        player_cards, computer_cards, cards = div_cards(cards)
        change_cards(player_cards, cards)
    
main()