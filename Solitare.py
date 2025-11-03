from deck import Deck
from linkedList import LinkedList
from stack import Stack
from myQueue import Queue
class SloitareGame:
    def __init__(self):
        self.deck = Deck()
        self.deck.shuffle_Cards()
        self.tabuleau = [LinkedList() for i in range(7)]
        self.foundations = [Stack() for i in range(4)]
        self.stock = Stack()
        self.waste = Queue()
        self.dealCards()
    def dealCards(self):
        index = 0
        for cardsPiles in range(7):
            cardsInPiles = cardsPiles+1
            for cardPosition in range(cardsInPiles):
                card = self.deck.cards[index]
                index = index +1
                if cardPosition == cardsInPiles-1:
                    card.flip()
                self.tabuleau[cardsPiles].insert_at_end(card)
        for i in range(index, len(self.deck.cards)):
            card = self.deck.cards[i]
            self.stock.push(card)
    def draw_Card(self):
        if self.stock == None:
            return print("No more cards in stock")
        else:
            card = self.stock.pop()
            card.flip()
            self.waste.addToQueue(card)
            print("Drew Card: ",{card})
    def show_tableau(self):
        print("\n----- TABLEAU PILES -----")
        for i, pile in enumerate(self.tabuleau):
            print(f"Pile {i+1}:")
            pile.show()
            print()
    def show_stock_and_waste(self):
        print("\n----- STOCK (Stack) -----")
        self.stock.show()
        print("\n----- WASTE (Queue) -----")
        self.waste.showQueue()