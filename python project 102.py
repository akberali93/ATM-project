#ATM TRANSACTION SYSTEM

balance = 10000   # Initial balance
pin = "1234"      # Default PIN
attempts = 0
max_attempts = 3

print("===== Welcome to ATM =====")

# PIN Verification (Nested While Loop)
while attempts < max_attempts:
    entered_pin = input("Enter your 4-digit PIN: ")
   
    if entered_pin == pin:
        print("Login Successful!\n")
       
        # Main Menu Loop
        while True:
            print("\n------ ATM MENU ------")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Transaction History")
            print("5. Exit")
           
            choice = input("Enter your choice (1-5): ")
           
            if choice == "1":
                print("Your Current Balance is:", balance)
           
            elif choice == "2":
                deposit = float(input("Enter amount to deposit: "))
                if deposit > 0:
                    balance += deposit
                    print("Deposit Successful!")
                else:
                    print("Invalid Deposit Amount!")
           
            elif choice == "3":
                withdraw = float(input("Enter amount to withdraw: "))
                if withdraw <= balance:
                    balance -= withdraw
                    print("Withdrawal Successful!")
                else:
                    print("Insufficient Balance!")
           
            elif choice == "4":
                print("Transaction History:")
                for i in range(1, 4):
                    print("Transaction", i)
           
            elif choice == "5":
                print("Thank you for using ATM!")
                break
           
            else:
                print("Invalid Choice! Try Again.")
       
        break
   
    else:
        attempts += 1
        print("Wrong PIN! Attempts left:", max_attempts - attempts)

else:
    print("Account Blocked! Too many wrong attempts.")

