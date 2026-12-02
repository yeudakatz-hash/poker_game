from .player_turn import *
from .computer_logic import *



def get_a_round(computer_cards, player_cards, cards):
    p_cards = (player_turn(player_cards, cards))
    c_cards = computer_turn(computer_cards, cards)
    print(f"Your final hand: {p_cards}")
    print(f"Computer final hand: {c_cards}")
    checks_winner(p_cards, c_cards)
    
    
def checks_winner(p_cards, c_cards):
    player_shape = check_shape(p_cards)     #מחזיר האם צורה דומה
    computer_shape = check_shape(c_cards)
    if not who_win_shape(player_shape, computer_shape):
        d_player = d_player_cards(p_cards)    #מחזיר מילון שמחזיק את כל המספרים והצירופים
        d_computer = d_player_cards(c_cards)
        pass_d_to_check_max(d_player, d_computer)
##########################################################    
    
def check_shape(cards):
    s = [c[1] for c in cards]
    return len(set(s)) == 1    


def who_win_shape(player_shape, computer_shape):
    if player_shape is False and computer_shape is True:
        return player_shape
    elif player_shape is True and computer_shape is False:
        return computer_shape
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
        if d_player[i] > d_computer[i]:
            print("player")
            return
        elif d_player[i] < d_computer[i]:
            print("computer")
            return
        else:
            continue
        
########################################################### 

    
    
    
    
    
    
