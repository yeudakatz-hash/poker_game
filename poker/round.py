from .player_turn import *
from .computer_logic import *



def get_a_round(computer_cards, player_cards, cards):
    p_cards = player_turn(player_cards, cards)
    c_cards = computer_turn(computer_cards, cards)
    
    
    
    
    
def d_player_cards(cards):
    list_nums = [c[0] for c in cards]
    # for i in list_nums:
        
    # d = {4: 0, 3: 0, 2: [], 1: []}
    