def computer_turn(compputer_cards, cards):
    have_shape = shape()
    have_dup = find_dup()
    
    

def find_dup(computer_cards, cards):
    list_dup = []
    list_num = list_num_cards(computer_cards)
    for i in list_num:
        if list_num.count(i) > 1:
            list_dup.append(i)
        
        



# def change_cards():

#         list_computer_cards = list_num_cards(computer_cards)
#         for i in list_computer_cards:
#             if list_computer_cards.count(i) > 1:
#                 l.append(i)
#         if len(l) == 0:
#             #מיון והחלפש של הנמוכים
#             pass
#         else:
#             for i in list_computer_cards:
#                 if i in l:
#                     list_computer_cards. 
                    




###################################################################
def add_cards(cards):
    return cards.pop(0)
    

def list_num_cards(computer_cards):
    return [c[0] for c in computer_cards]
    

def sort_cards(computer_cards):
    return sorted(computer_cards, key= lambda c: c[0])
###################################################################    


    

####################################################################
def check_shape(computer_cards):
    counter = 0
    for i in ("♥", "♦" , "♠" , "♣"):
        for j in computer_cards:
            if j[1] == i:
                counter += 1
        if counter in (4, 5):
            return counter
        counter = 0
    return 0  


def shape(compputer_cards):
    n = check_shape(computer_cards)
    if n == 4:
        pass
    elif n == 5:
        pass
######################################################################

# p = [(9, '♣'), (3, '♥'), (12, '♥'), (4, '♥'), (8, '♣')]
# c = [(8, '♦'), (2, '♠'), (5, '♦'), (5, '♠'), (10, '♥')]
# all = [(12, '♦'), (4, '♦'), (9, '♥'), (6, '♠'), (13, '♦'), (13, '♥'), (11, '♣'), (12, '♣'), (1, '♥'), (10, '♠'), (4, '♣'), (6, '♣'), (2, '♣'), (8, '♥'), (13, '♣'), (11, '♠'), (6, '♦'), (2, '♥'), (13, '♠'), (1, '♣'), (4, '♠'), (10, '♦'), (12, '♠'), (5, '♣'), (7, '♣'), (1, '♠'), (6, '♥'), (10, '♣'), (9, '♦'), (2, '♦'), (11, '♥'), (3, '♠'), (11, '♦'), (7, '♥'), (8, '♠'), (3, '♣'), (5, '♥'), (1, '♦'), (9, '♠'), (3, '♦'), (7, '♦'), (7, '♠')]    
    
# print(check_shape(c))
# print(check_shape([(12, '♦'), (4, '♦'), (12, '♥'), (4, '♦'), (12, '♦')]))
# print(get_computer_cards(all))


# unique_cards = [(12, '♦'), (4, '♦'), (12, '♥'), (9, '♥'), (6, '♠')]
# cn = list_num_cards(unique_cards)
# print(len(set(cn)))