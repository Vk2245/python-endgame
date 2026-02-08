class Fraction:
    def __init__(self,x,y):
        self.num=x
        self.denom = y
    
    def __str__(self):
        return "{}/{}".format(self.num,self.denom)
    
    def __add__(self,other):
        new_num= self.num*other.denom + other.num*self.denom
        new_denom= self.denom *other.denom  
        return "{}/{}".format(new_num,new_denom)
        
    def __sub__(self,other):
        new_num= self.num*other.denom - other.num*self.denom
        new_denom= self.denom *other.denom  
        return "{}/{}".format(new_num,new_denom)
    
    def __mul__(self,other):
        new_num= self.num*other.num
        new_denom= self.denom *other.denom  
        return "{}/{}".format(new_num,new_denom)
    
    def __truediv__(self,other):
        new_num= self.num*other.denom
        new_denom= self.denom *other.num 
        return "{}/{}".format(new_num,new_denom)
        
        
fr1= Fraction(2,4)
fr2 = Fraction(1,3)

print("fr1+fr2:",fr1+fr2)
print("fr1-fr2:",fr1-fr2)
print("fr1*fr2:",fr1*fr2)
print("fr1/fr2:",fr1/fr2)