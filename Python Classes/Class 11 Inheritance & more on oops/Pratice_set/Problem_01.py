class TwoDVector :
    
    def __init__(self , i , j):
        self.i = i
        self.j = j
        
    @property    
    def show(self):
        print(f'Here is the {self.i}i + {self.j}j')
        

class ThreeDVector(TwoDVector):
    
    def __init__(self, i, j , k):
        super().__init__(i, j) 
        self.k = k
    
    @property
    def show(self):
        print(f'Here is the {self.i}i + {self.j}j + {self.k}k')   
        
        
a = TwoDVector(1 , 2)
b = ThreeDVector(1 , 9 , 3)

a.show
b.show