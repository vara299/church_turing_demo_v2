class Bank:
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("✅ Amount deposited successfully!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("✅ Withdrawal successful!")
        else:
            print("❌ Insufficient balance!")

    def check_balance(self):
        print(f"💰 Current Balance: ₹{self.balance:.2f}")


# Main Program
bank = Bank(input("Enter your name: "))

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        amt = float(input("Enter amount to deposit: "))
        bank.deposit(amt)
    elif ch == 2:
        amt = float(input("Enter amount to withdraw: "))
        bank.withdraw(amt)
    elif ch == 3:
        bank.check_balance()
    elif ch == 4:
        print("Exiting... Thank you for banking with us 🏦")
        break
    else:
        print("Invalid choice! Please try again.")
