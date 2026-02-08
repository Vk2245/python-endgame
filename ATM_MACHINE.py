class ATM:
    def __init__(self):
        self.pin=''
        self.balance=0
        print("Atm machine Turned On")
        self.menu()
    
    def menu(self):
        
        while True:
                user_input= (input("""
    1) Press 1 for creating a pin
    2) Press 2 for changing the Pin
    3) Press 3 for cheacking balance
    4) Press 4 for Withdrawing money
    5) Press anything else to Exit
    """)).strip()

                if user_input == "1":
                    self.Create_Pin()
                #create pin
                elif user_input=="2":
                    self.Change_Pin()
                #change pin
                elif user_input =="3":
                    self.Check_Balance()
                #check balance
                elif user_input =="4":
                    self.withdraw()
                #withdraw money
                else:
                    print("ATM EXIT")
                    break
                    
                #exit
                
    def Create_Pin (self):
        user_pin = input("Enter the Pin you want to set :")
        self.pin =user_pin 
        user_balance = int(input("Enter your balance:"))
        self.balance= user_balance
        print("Your Pin has been set successfully")
        return user_pin
    
    def Change_Pin (self) :
                
        test_pin =input("enter the old pin :")
        if self.pin== test_pin:
            new_pin = input("Enter the new Pin :")
            self.pin =new_pin
            print("The Pin has Been Changed Successfully")
        else:
            print("PIN Cannot be changed")
    
    def Check_Balance(self):
        temp = input("Enter the Pin :").strip()
        if self.pin == temp:
            print("Your Balance is :",self.balance)
        else:
            print("Balance cannot be shown")
    
    def withdraw(self):
        amount =int(input("Enter the amount to be withdrawn:"))
        if amount <= self.balance:
            print(amount," has been Withdrawn..")
            self.balance= (self.balance)-amount
        else:
            print("Invalid Request")
        
obj = ATM()
print(type(obj))