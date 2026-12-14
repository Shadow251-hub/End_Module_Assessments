account_number = "12345678"
account_pin = "1234"
balance = 0



def login():
    print("__________BANK LOGIN__________")

    while True:
        entered_account = input("Enter account number: ")
        entered_pin = input("Enter PIN: ")

        if entered_account == account_number and entered_pin == account_pin:
            print("Login successful. Welcome!")
            return True
        else:
            print("Invalid account number or PIN.")
            print("Please try again.")


def banking_menu():

    while True:
        print("__________BANKING MENU__________")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("You have been logged out successfully.Thank you for using the service")
            break

        else:
            print("Invalid choice. Please try again.")

def show_balance():
    print("Your current balance is: Rs.", balance)


def deposit():
    global balance

    print("__________DEPOSIT MONEY__________")
    amount = float(input("Enter amount to deposit: "))

    if amount > 0:
        balance = balance + amount
        print("Deposit successful!")
        print("Updated balance: Rs.", balance)
    else:
        print("Please enter an amount greater than zero.")


def withdraw():
    global balance

    print("__________WITHDRAW MONEY__________")
    amount = float(input("Enter amount to withdraw: "))

    if amount > 0:
        if amount <= balance:
            balance = balance - amount
            print("Withdrawal successful!")
            print("Remaining balance: Rs.", balance)
        else:
            print("Insufficient balance.")
    else:
        print("Please enter an amount greater than zero.")

if login():
    banking_menu()
