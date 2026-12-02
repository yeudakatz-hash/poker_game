from poker.cards import *
from poker.deck import *
from poker.round import *
def main():
    for i in range(10):
        cards = create_deck()
        player_cards, computer_cards, cards = div_cards(cards)
        get_a_round(computer_cards, player_cards, cards)

    
main()




