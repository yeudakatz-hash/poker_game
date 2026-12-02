from poker.cards import *
from poker.deck import *
from poker.round import *
def main():
    c = 0
    p = 0
    hand_counter = 1
    for i in range(10):
        print(f"Hand {hand_counter} of 10 | Score: You {p} - Computer {c}")
        cards = create_deck()
        player_cards, computer_cards, cards = div_cards(cards)
        point = get_a_round(computer_cards, player_cards, cards)
        if  point == "computer": 
            c += 1 
            print("Computer win the hand!")
        else: 
            p += 1
            print("You win the hand!")
        print(f"Score: You {p} - Computer {c}")

        if c == 6 or p == 6: 
            print(f"{max(c, p)} win the game")
            break
            
   
main()

 




