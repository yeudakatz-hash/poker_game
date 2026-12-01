from poker.cards import *
from poker.deck import *
from poker.player_turn import *


def main():
    for i in range(10):
        cards = create_deck()
        player_cards, computer_cards, cards = div_cards(cards)
        player_turn(player_cards, cards)
        computer_turn(computer_cards, cards)
    
main()




