import random
from card import Card 

class Deck:
    def __init__(self):
        self.cards = []
        self.Generate_Deck()

    def Generate_Deck(self):
        suits = ["Diamond", "Heart", "Club", "Spade"]
        ranks = [str(n) for n in range(2, 11)] + ['A', 'J', 'Q', 'K']

        for s in suits:
            for r in ranks:
                card = Card(s, r) 
                self.cards.append(card)
        for card in self.cards:
            card.flip()
    def shuffle_Cards(self):
        random.shuffle(self.cards)

    def __str__(self):
        return ", ".join(str(card) for card in self.cards)
