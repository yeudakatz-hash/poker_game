


def computer_turn(computer_cards, cards):
    print(computer_cards, "before")
    if shape(computer_cards, cards):
        return computer_cards
    else:
        find_duplicates(computer_cards, cards)
        return computer_cards


def find_duplicates(computer_cards, cards):
    computer_cards.sort()
    list_nums = [n[0] for n in computer_cards]
    list_index_unique = [i for i, n in enumerate(list_nums) if list_nums.count(n) == 1]
    throw(list_index_unique, computer_cards)
    get_cards(computer_cards, cards)


def throw(list_index_unique, computer_cards):
    for i in sorted(list_index_unique[:3], reverse=True):
        computer_cards.pop(i)
        
        
def get_cards(computer_cards, cards):
    for i in range(5 - len(computer_cards)):
        computer_cards.append(cards.pop())
    print(computer_cards, "after")
    
    
def shape(computer_cards, cards):
    suits = [c[1] for c in computer_cards]
    for suit in set(suits):
        count = suits.count(suit)
        if count == 5:
            return True
        elif count == 4:
            for i, card in enumerate(computer_cards):
                if card[1] != suit:
                    computer_cards[i] = cards.pop()
            return True
    return False
