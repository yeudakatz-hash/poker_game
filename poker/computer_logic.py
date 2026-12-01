


def get_computer_cards(computer_cards):
    comp = sorted(computer_cards, key= lambda c: c[0])
    
    
# get_computer_cards([(5, '♣'), (13, '♠'), (10, '♥'), (6, '♥'), (9, '♥')])



def check_pairs(computer_cards):
    unique_cards = len(set(computer_cards))
    if unique_cards == 5:
        #הןצאת 3 ראשונים
        pass
    elif unique_cards == 4:
        #הוצאת 3 שהם לא הזוג
        pass
    elif unique_cards == 3:
        # בדיקה האם זה 2 זוגות או שלישייה
        pass
    elif unique_cards == 2:
        # בדיקה אם זה פול האוס או רביעייה
        pass
    


def check_symbol(computer_cards):
    counter = 0
    for i in ("♥", "♦" , "♠" , "♣"):
        for j in computer_cards:
            if j[1] == i:
                counter += 1
        if counter == 5:
            return ""
            # לא לוקח קלפים יש רצף צורה
        elif counter == 4:
            return ""
        # לוקח רק אחד
            

  
    
# def check_sequence(computer_cards):
    
    
