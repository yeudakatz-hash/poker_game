def computer_turn(computer_cards, cards):
    if shape():
        return 
    have_dup = find_dup()
    
    

def find_dup(computer_cards, cards):
    list_num = list_num_cards(computer_cards)
    list_dup =[i for i in list_num if list_num.count(i) > 1]
    if len(list_dup) == 0:
        computer_cards = sort_cards(computer_cards)
        computer_cards = computer_cards[3:5]
        for i in range(3): computer_cards.append(add_cards(cards))
    else:
        for i in computer_cards:
            if i[0] not in list_dup:
                i = add_cards(cards)




###################################################################
def add_cards(cards):
    return cards.pop(0)
    

def list_num_cards(computer_cards):
    return [c[0] for c in computer_cards]
    
def list_shape_cards(computer_cards):
    return [c[1] for c in computer_cards]


def sort_cards(computer_cards):
    return sorted(computer_cards, key= lambda c: c[0])
###################################################################    


    

####################################################################
def check_shape(computer_cards):
    list_shape = list_shape_cards(computer_cards)
    for i in ("♥", "♦" , "♠" , "♣"):
        if list_shape.count(i) == 4:
            return 4, i
        elif list_shape.count(i) == 5:
            return 5, i

def shape(computer_cards):
    list_shape = list_shape_cards(computer_cards)
    n = check_shape(computer_cards)
    if n[0] == 4:
        for q[1] in computer_cards:
            if q[1] != n[1]:
                computer_cards[q] = add_cards(cards)
                return True
    elif n[1] == 5:
        return True
    return False
######################################################################









# p = [(9, '♣'), (3, '♥'), (12, '♥'), (4, '♥'), (8, '♣')]
# c = [(8, '♦'), (2, '♥'), (5, '♦'), (5, '♦'), (10, '♦')]
# all = [(12, '♦'), (4, '♦'), (9, '♥'), (6, '♠'), (13, '♦'), (13, '♥'), (11, '♣'), (12, '♣'), (1, '♥'), (10, '♠'), (4, '♣'), (6, '♣'), (2, '♣'), (8, '♥'), (13, '♣'), (11, '♠'), (6, '♦'), (2, '♥'), (13, '♠'), (1, '♣'), (4, '♠'), (10, '♦'), (12, '♠'), (5, '♣'), (7, '♣'), (1, '♠'), (6, '♥'), (10, '♣'), (9, '♦'), (2, '♦'), (11, '♥'), (3, '♠'), (11, '♦'), (7, '♥'), (8, '♠'), (3, '♣'), (5, '♥'), (1, '♦'), (9, '♠'), (3, '♦'), (7, '♦'), (7, '♠')]    
# shape(c)
# print(check_shape(c))
# print(check_shape([(12, '♦'), (4, '♦'), (12, '♥'), (4, '♦'), (12, '♦')]))
# print(get_computer_cards(all))


# unique_cards = [(12, '♦'), (4, '♦'), (12, '♥'), (9, '♥'), (6, '♠')]
# cn = list_num_cards(unique_cards)
# print(len(set(cn)))