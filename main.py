balance = 0.0

def check_balance():
    print(f"Your balance is: ₦{12000000}")

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: ₦"))
    if amount <= 0:
        print("Invalid amount.")
        return
    balance += amount
    print("Deposit successful.")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: ₦"))
    if amount <= 0:
        print("Invalid amount.")
        return
    if amount > balance:
        print("Insufficient balance.")
        return
    balance -= amount
    print("Withdrawal successful.")

while True:
    print("--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Choose a number (1-4): ")

    if choice == "1":
        check_balance()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        print("Thank you for using the ATM.")
        break