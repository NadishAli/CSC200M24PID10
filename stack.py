class Stack:
    def __init__(self):
        self.item = []
    def push(self,item):
        self.item = self.item + [item]
    def pop(self):
        if len(self.item)== 0:
            return None
        else:
            top_element = None
            list = []
            for i in range(len(self.item)):
                if(i == len(self.item)-1):
                    top_element = self.item[i]
                else:
                    list = list + [self.item[i]]
            self.item = list
            return top_element
    def show(self):
        for i in range (len(self.item)-1,-1,-1):
            print(self.item[i]+"  ")
