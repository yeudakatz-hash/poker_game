


def get_computer_cards(computer_cards):
    comp = sorted(computer_cards, key= lambda c: c[0])
    
    
# get_computer_cards([(5, '♣'), (13, '♠'), (10, '♥'), (6, '♥'), (9, '♥')])



def check_pairs(computer_cards):
    if len(set(computer_cards) == 5):
        #הןצאת 3 ראשונים
        pass
    elif len(set(computer_cards) == 4):
        #הוצאת 3 שהם לא הזוג
        pass
    elif len(set(computer_cards) == 3):
        # בדיקה האם זה 2 זוגות או שלישייה
        pass
    elif len(set(computer_cards) == 2):
        # בדיקה אם זה פול האוס או רביעייה
        pass
    
    
    
    
