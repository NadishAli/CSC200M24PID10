class Card:
    def __init__(self, suit,rank,face_Up=False ):
        self.suit = suit
        self.rank = rank
        self.face_Up = face_Up
    def __str__(self):
        if(self.face_Up == True):
            result = f"{self.rank} of {self.suit}"
            return result
        else:
            return "XX"
    def __repr__(self):
        return self.__str__()
    def flip(self):
        if(self.face_Up == False):
            self.face_Up = True
        else:
            self.face_Up = False
