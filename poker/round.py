from .player_turn import *
from .computer_logic import *

# p_p = 0
# c_p = 0
# def points(win):
#     global p_p
#     global c_p
#     if win == "player":
#         p_p += 1
#     else:
#         c_p += 1
#     return p_p, c_p


def get_a_round(computer_cards, player_cards, cards):
    p_cards = player_turn(player_cards, cards)
    c_cards = computer_turn(computer_cards, cards)
    print(f"Your final hand: {p_cards}")
    print(f"Computer final hand: {c_cards}")
    return checks_winner(p_cards, c_cards)
    
    
def checks_winner(p_cards, c_cards):
    player_shape = check_shape(p_cards)     
    computer_shape = check_shape(c_cards)
    win_shape = who_win_shape(player_shape, computer_shape)
    if win_shape in ("computer", "player"):
        return win_shape
    d_player = d_player_cards(p_cards)    
    d_computer = d_player_cards(c_cards)
    return pass_d_to_check_max(d_player, d_computer)
##########################################################    
    
def check_shape(cards):
    s = [c[1] for c in cards]
    return len(set(s)) == 1    


def who_win_shape(player_shape, computer_shape):
    if player_shape is False and computer_shape is True:
        return "player"
    elif player_shape is True and computer_shape is False:
        return "computer"
    return False
#############################################################      

    
def d_player_cards(cards):
    list_nums = [c[0] for c in cards]
    d = {4: 0, 3: 0, 2: [], 1: []}
    for i in set(list_nums):
        if list_nums.count(i) in (2, 1):
            d[list_nums.count(i)].insert(0, i)
        else:
            d[list_nums.count(i)] = i
    return d
  

def pass_d_to_check_max(d_player, d_computer):
    print(d_player)
    print(d_computer)
    for i in [4,3,2,1]:
        if i in (2, 1):
            if len(d_player[i]) > len(d_computer[i]):
                return "player"
            elif len(d_player[i]) < len(d_computer[i]):
                return "computer"
        if d_player[i] > d_computer[i]:
            return "player"
        elif d_player[i] < d_computer[i]:
            return "computer"
        else:
            continue
# pass_d_to_check_max({4: 0, 3: 0, 2: [11, 4], 1: [7, 6, 9]}, {4: 0, 3: 0, 2: [13], 1: [5]})
        
########################################################### 

    

    
