import BankBackend as bank

def menu():
    while True:
        print("""
====================================
      Banking Information System
====================================
1. Open An Account
2. PIN Generate/Change
3. Deposit
4. Withdraw
5. Search Customer
6. View Single Customer
7. View All Customers
8. Close Account
9. Exit
====================================
""")
        choice = input("Enter your choice: ").strip()

        match choice:
            case '1':
                acno = int(input("Account No: "))
                cname = input("Customer Name: ")
                bal = float(input("Initial Balance: "))
                pin = int(input("PIN (4-digit): "))
                bname = input("Branch Name: ")
                bank.open_account(acno, cname, bal, pin, bname)

            case '2':
                acno = int(input("Account No: "))
                new_pin = int(input("New PIN (4-digit): "))
                bank.pin_generate(acno, new_pin)

            case '3':
                acno = int(input("Account No: "))
                amt = float(input("Deposit Amount: "))
                bank.deposit(acno, amt)

            case '4':
                acno = int(input("Account No: "))
                amt = float(input("Withdraw Amount: "))
                bank.withdraw(acno, amt)

            case '5':
                acno = int(input("Account No: "))
                bank.search_customer(acno)

            case '6':
                acno = int(input("Account No: "))
                bank.view_customer(acno)

            case '7':
                bank.view_customers()

            case '8':
                acno = int(input("Account No: "))
                bank.close_account(acno)

            case '9':
                print("👋 Thank you for using Banking Information System.")
                break

            case _:
                print("❌ Invalid choice. Please try again.")


#main program starts here
if __name__ == "__main__":
    menu()