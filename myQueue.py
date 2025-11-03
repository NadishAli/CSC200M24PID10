class Queue:
    def __init__(self):
        self.items = []
    def addToQueue(self,item):
        self.items = [item] + self.items
    def removeToQueue(self):
        if self.items == None:
            return None
        else:
            front_element = self.items[-1]
            new_List = []
            for i in range(len(self.items)-1):
                new_List = new_List + [self.items[i]]
            self.items = new_List
            return front_element
    def showQueue(self):
        if self.items == None:
            return print("Queue is Empty.")
        else:
            for i in range(len(self.items)-1,-1,-1):
                print(self.items[i])
    