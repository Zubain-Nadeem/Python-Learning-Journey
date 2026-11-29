class Complex :
    
    def __init__(self , a):
        self.a = a 
            
    def __add__(self, other):
        return self.a + other.a
    

c = Complex(23425)
D = Complex(3425892)

print(c + D)