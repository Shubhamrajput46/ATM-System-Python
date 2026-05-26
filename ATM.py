pin = "1234"
balance = 5000
mini_statement = []

# Function for checking PIN
def authenticate():
    attempts=3
    while attempts>0:

        entered_pin = input("Enter your PIN: ")
        if entered_pin == pin:
            print("Login successful\n")
            return True
        else:
            attempts -=1
            print(f"Incorrect PIN. Attempts left: {attempts}")
    print("ATM Blocked")
    print("Please try after 24 hrs")
    return False


# Main ATM Function
def atm_system():
    global balance, pin, mini_statement

    while True:
        print("\n===== ATM Menu =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Exit")
        print("====================")

        choice = input("Enter your choice: ")

        # Check Balance
        if choice == "1":
            print(f"Current Balance: ₹{balance}")
            mini_statement.append(f"Checked Balance: ₹{balance}")

        # Deposit Money
        elif choice == "2":
            amount = int(input("Enter amount to deposit: ₹"))

            if amount > 0:
                balance += amount
                print(f"₹{amount} deposited successfully")
                mini_statement.append(f"Deposited: ₹{amount}")
            else:
                print("Invalid amount")

        # Withdraw Money
        elif choice == "3":
            amount = int(input("Enter amount to withdraw: ₹"))

            if amount <= balance:
                balance -= amount
                print(f"₹{amount} withdrawn successfully")
                mini_statement.append(f"Withdrawn: ₹{amount}")
            else:
                print("Insufficient Balance")

        # Change PIN
        elif choice == "4":
            new_pin = input("Enter new PIN: ")
            pin = new_pin
            print("PIN changed successfully")
            mini_statement.append("PIN Changed")

        # Mini Statement
        elif choice == "5":
            print("\n--- Mini Statement ---")

            if len(mini_statement) == 0:
                print("No transactions yet")
            else:
                for item in mini_statement:
                    print(item)

        # Exit
        elif choice == "6":
            print("Thank you for using ATM")
            break

        else:
            print("Invalid Choice")


# Run Program
if authenticate():
    atm_system()