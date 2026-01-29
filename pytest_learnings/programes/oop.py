class BankAccount:
    def __init__(self, owner, balance= 0):
        """Init function"""
        self.owner = owner
        self.balance = balance

    def deposite_money(self, deposite_ammount: int):
        """Helper function to deposit money"""

        if deposite_ammount < 0:
            print("cannot add amount in account below ruppes 0")
            return
        self.balance += deposite_ammount
        print("Account balance is :", self.balance)


    
    def widraw_money(self, windwraw_money: int):
        """Helper function to widraw money"""
        if windwraw_money <=0:
            print(f"Entered ammount rs {windwraw_money} is invalid please enter valid ammout")
        elif windwraw_money > self.balance:
            print("Insufficient balance please deposit money into account")
        else:
            self.balance = self.balance - windwraw_money
        
        print(f"{windwraw_money} widrawen succesfully remaning balance is {self.balance }")

    def check_account_balance(self):
        """Helper functioon to check balance"""
        print("Current account balance is:", self.balance)


bank_acc = BankAccount(owner="jagdish", balance=0)
bank_acc.check_account_balance()
bank_acc.deposite_money(deposite_ammount=1000)
bank_acc.check_account_balance()
bank_acc.widraw_money(windwraw_money=500)
bank_acc.check_account_balance()
