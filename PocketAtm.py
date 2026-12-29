class PocketAtm:
    __counter=0
    def __init__(self):
        self.__pin = ""
        self.__balance = 0
        self.sno= PocketAtm.__counter
        PocketAtm.__counter+=1                                
        self.__menu()
    @staticmethod
    def get_counter:
        return self.__counter
    @staticmethod
    def set_counter(new):
        if type(new)== int:
            PocketAtm.__counter=new
            print("counter updated successfully!")
        else:
            print("invalid counter type")
    def __menu(self):
        while True:
            userinput = int(input("""
            $$******* WELCOME TO POCKET ATM *******$$
            1. ENTER 1 TO CREATE PIN
            2. ENTER 2 TO DEPOSIT
            3. ENTER 3 TO WITHDRAW
            4. ENTER 4 TO CHECK BALANCE
            5. ENTER 5 TO EXIT
            """))

            if userinput == 1:
                self.create_pin()
            elif userinput == 2:
                self.deposite()
            elif userinput == 3:
                self.withdraw()
            elif userinput == 4:
                self.checkbalance()
            elif userinput == 5:
                print("Thank you for using Pocket ATM!")
                break
            else:
                print("! INVALID INPUT !")

    def create_pin(self):
        self.__pin = input("ENTER YOUR PIN: ")
        print("PIN SET SUCCESSFULLY")

    def deposite(self):
        temp = input("Enter PIN: ")
        if temp == self.__pin and self.__pin != "":
            amount = int(input("Enter Deposit Amount: "))
            if amount > 0:
                self.__balance += amount
                print("Deposit Successful")
            else:
                print("Enter a valid amount")
        else:
            print("Invalid PIN")

    def withdraw(self):
        temp = input("Enter PIN: ")
        if temp == self.__pin and self.__pin != "":
            amount = int(input("Enter Withdrawal Amount: "))
            if amount > 0 and amount <= self.__balance:
                self.__balance -= amount
                print("Operation Successful")
            else:
                print("Insufficient Balance or Invalid Amount")
        else:
            print("Invalid PIN")

    def checkbalance(self):
        temp = input("Enter PIN: ")
        if temp == self.__pin and self.__pin != "":
            print("Available Amount:", self.__balance)
        else:
            print("Invalid PIN")

    def get_pin(self):
        return self.__pin

    def set_pin(self, new_pin):
        if type(new_pin) == str:
            self.__pin = new_pin
            print("PIN Changed Successfully")
        else:
            print("Not Allowed")


obj = PocketAtm()
obj1 = PocketAtm()
print("counter no:",get_counter)
