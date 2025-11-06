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
    def moveCard(self,source,destination):
        if source.is_empty():
            print("Source is Empty")
        else:
            card = source.pop()
            destination.push(card)
            print(f"Moved {card} to destination pile.")
    def move_waste_to_tableau(self,tableau_index):
        if(self.waste== None):
            print("Waste Pile is empty.")
        card = self.waste.removeToQueue()
        targetPile = self.tabuleau[tableau_index]
        if targetPile.head is None:
            if card.rank == 'K':
                targetPile.insert_at_end(card)
                print(f"Placed {card} in empty tabluae pile {tableau_index+1}.")
            else:
                print("only a king Card can be placed on an empty tabluae pile")
                self.waste.addToQueue(card)
        else:
            current = targetPile.head
            while current.next:
                current = current.next
            top_card = current.data
            if self.is_valid_tableau_move(card,top_card):
                targetPile.insert_at_end(card)
                print(f"Moved {card} onto {top_card}")
            else:
                print(f"Invalid Move: Cannot place {card} on {top_card}.")
                self.waste.addToQueue(card)
    def is_valid_tableau_move(self,card,top_card):
        red_suit = ["Heart","Diamond"]
        black_suit= ["Club","Spade"]
        card_color = 'red' if card.suit in red_suit else 'black'
        top_color = 'red' if top_card.suit in red_suit else 'black'
        if card_color == top_color:
            return False
        else:
            rank_order = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
            if rank_order.index(card.rank) + 1 == rank_order.index(top_card.rank):
                return True
        return False