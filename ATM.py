correct_pin = 1222
attempts = 0
max_attempts=3
balance = 5000
transactions = []
access_granted = False

def check_pin(entered_pin):
    if entered_pin==correct_pin:
        return True
    else:
        return False
def deposit(balance, amount):
    
    if amount<=0:
        return balance,f"Error amount is less than 0"
    balance=balance+amount
    transactions.append(f"deposit:{amount}")
    
    return balance,f"{amount}:deposited,New balance:{balance}"
    

def withdraw(balance, amount):
    
    if amount<=0:
        return balance,f"Error amount is less than 500"
    
    if balance-amount<500:
        return balance,f"Error: minimun balance maintained at 500"
    balance=balance-amount
    
    transactions.append(f"withdraw:{amount}")
    
    return balance,f"{amount}:withdraw,New balance:{balance}"

def show_history():
    if len(transactions) == 0:
        print("No transactions yet!")
    else:
        for i, t in enumerate(transactions, 1):
            print(f"{i}. {t}")

while attempts < max_attempts:
     entered_pin = int(input("Enter PIN: "))
     if check_pin(entered_pin):
         print("Access Granted")
         access_granted = True  
         break
     else:
         attempts += 1
         remaining = max_attempts- attempts
         if remaining == 0:
             print("Card Blocked!")
             break
         else:
             print(f"Wrong PIN! {remaining} attempts left")
if access_granted:
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")
        choice = input("Choose option: ").strip()
    
        if choice == "1":
            print(f"Your balance: ₹{balance}")
    
        elif choice == "2":
            amount = int(input("Enter deposit amount: "))
            balance, message = deposit(balance, amount)
            print(message)
    
        elif choice == "3":
            amount = int(input("Enter withdraw amount:"))
            balance, message = withdraw(balance, amount)
            print(message)
        
    
        elif choice == "4":
            show_history()
        
    
        elif choice == "5":
            print("Thanks for using VIRO Bank. Bye!")
            break
        else:
            print("Invalid Operation!")
    

    
    




