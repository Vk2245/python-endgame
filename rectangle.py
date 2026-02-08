# write your code here
class Rectangle :
  def __init__(self):
    self.length= 0
    self.breadth =0
    self.calculate()

  def calculate(self):
    print("""
    This program calculates area and perimeters of rectangle
    press 1 for area 
    press 2 for perimeter
    press anything else for exit
    """)
    choice = int(input("enter your choice:"))
    
    if choice !=1 and choice!=2:
        print("Program closed")
        return 
    
    l = int(input("enter the length of the rectangle:"))
    b = int(input("enter the breadth of the rectangle:"))
    self.length=l
    self.breadth=b 
    
    

    if choice == 1:
      self.area()
    elif choice ==2:
      self.peri()
  
  def area(self):
    Area = self.length*self.breadth
    print("area of the rectangle is:", Area)
    self.calculate()
  def peri (self):
    perimeter = 2*(self.length+self.breadth)
    print("perimeter of the rectangle is:", perimeter)
    self.calculate()


r1= Rectangle ()


    
    
