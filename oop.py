# Define a class to represent a bank account
class Account:
    # Constructor method to initialize account details
    def __init__(self, account_number: str, account_holder: str, account_balance: float = 0.0):
        self.account_number = account_number 
        self.account_holder = account_holder   
        self.account_balance = account_balance 

    # Method to deposit money into the account
    def deposit(self, amount: float):
        if amount > 0:  
            self.account_balance += amount
            print(f"Deposited {amount}. new balance: {self.account_balance}")
        else:
            print("Deposit amount must be positive.")
        
    # Method to withdraw money from the account
    def withdraw(self, amount: float):
        if amount <= self.account_balance:  
            self.account_balance -= amount
            print(f"Withdrew {amount}. New balance: {self.account_balance}")
        else:
            print("Insufficient funds.")    

    # Method to check the current balance
    def check_balance(self):
        return self.account_balance  


if __name__ == "__main__":
    # Create first account instance with initial balance
    my_account = Account("06082007", "bachir", 280.5)
    
    # Perform deposit and withdrawal operations
    my_account.deposit(50)    
    my_account.withdraw(30)
    print("My final Balance: ", my_account.check_balance())

    print("-------------------------------------")

    # Create second account instance with a different holder
    account2 = Account("67890", "Samy", 200.0)
    account2.deposit(100)
    account2.withdraw(50)
    print("Samy's Balance: ", account2.check_balance() )
