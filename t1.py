import csv
import os
import random

class Account:
    def __init__(self, account_number, owner_name, mobile_no, address, account_type, balance=0.0):
        self.account_number = account_number
        self.owner_name = owner_name.upper()
        self.mobile_no = mobile_no
        self.address = address
        self.account_type = account_type
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True, f"Successfully deposited ${amount:.2f}."
        return False, "Deposit amount must be positive."

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be positive."
        
        if self.account_type == "SAVING" and (self.balance - amount) < 50.0:
            return False, "Saving accounts must maintain a minimum balance of $50.00."
        
        if amount > self.balance:
            return False, f"Insufficient funds. Balance: ${self.balance:.2f}"
        
        self.balance -= amount
        return True, f"Successfully withdrew ${amount:.2f}."

    def get_details(self):
        return f"""
Account Details:
  Account Number: {self.account_number}
  Name: {self.owner_name}
  Contact: {self.mobile_no}
  Address: {self.address}
  Type: {self.account_type}
  Balance: ${self.balance:.2f}
"""

class Bank:
    def __init__(self, data_file="bank_data.csv"):
        self.data_file = data_file
        self.accounts = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', newline='') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        row['balance'] = float(row.get('balance', 0))
                        self.accounts[row['account_number']] = Account(**row)
            except Exception as e:
                print(f"Error loading data: {e}")

    def save_data(self):
        try:
            with open(self.data_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['account_number', 'owner_name', 
                                                     'mobile_no', 'address', 'account_type', 'balance'])
                writer.writeheader()
                for account in self.accounts.values():
                    writer.writerow(vars(account))
        except Exception as e:
            print(f"Error saving data: {e}")

    def create_account(self, owner_name, mobile_no, address, account_type, initial_deposit=0.0):
        account_number = str(random.randint(1000000000, 9999999999))
        while account_number in self.accounts:
            account_number = str(random.randint(1000000000, 9999999999))
            
        if account_type == "SAVING" and initial_deposit < 50.0:
            initial_deposit = 50.0
            
        account = Account(account_number, owner_name, mobile_no, address, account_type, initial_deposit)
        self.accounts[account_number] = account
        self.save_data()
        return account

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def process_transaction(self, account_number, amount, transaction_type):
        account = self.get_account(account_number)
        if not account:
            return "Account not found."
            
        if transaction_type == "deposit":
            success, message = account.deposit(amount)
        else:  # withdraw
            success, message = account.withdraw(amount)
            
        if success:
            self.save_data()
        return message

def get_input(prompt, input_type=str):
    while True:
        try:
            value = input(prompt).strip()
            if input_type == float:
                return float(value)
            return value if value else None
        except ValueError:
            print("Invalid input. Please try again.")

def get_account_type():
    print("\nAccount Types:")
    print("1. SAVING (Minimum $50 balance)")
    print("2. ZERO BALANCE")
    print("3. CURRENT")
    while True:
        choice = input("Choose (1-3): ")
        if choice == '1': return "SAVING"
        if choice == '2': return "ZERO BALANCE"
        if choice == '3': return "CURRENT"
        print("Invalid choice. Please select 1, 2, or 3.")

def main():
    bank = Bank()
    
    while True:
        print("\n=== Bank System ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Account Details")
        print("6. Exit")
        
        choice = input("\nChoose option (1-6): ")
        
        if choice == '1':
            owner_name = get_input("Enter name: ")
            mobile_no = get_input("Enter contact: ")
            address = get_input("Enter address: ")
            account_type = get_account_type()
            initial_deposit = get_input("Enter initial deposit: $", float)
            
            account = bank.create_account(owner_name, mobile_no, address, account_type, initial_deposit)
            print(f"\nAccount created successfully!\n{account.get_details()}")
            
        elif choice in ('2', '3'):
            account_number = get_input("Enter account number: ")
            amount = get_input("Enter amount: $", float)
            
            message = bank.process_transaction(account_number, amount, 
                                            "deposit" if choice == '2' else "withdraw")
            print(f"\n{message}")
            
        elif choice in ('4', '5'):
            account_number = get_input("Enter account number: ")
            account = bank.get_account(account_number)
            
            if account:
                if choice == '4':
                    print(f"\nCurrent Balance: ${account.balance:.2f}")
                else:
                    print(account.get_details())
            else:
                print("\nAccount not found.")
                
        elif choice == '6':
            print("\nThank you for using our bank. Goodbye!")
            break
            
        else:
            print("\nInvalid choice. Please choose 1-6.")

if __name__ == "__main__":
    main()
