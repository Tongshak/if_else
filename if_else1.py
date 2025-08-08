#
verification_amount = 1500
users_db = {}
output =""" 
Login and Register Portal      
     commands:                            
      enter "login" to login             
      enter "register" to register        
   """

command = input(output).lower()

if command == "register":
    print("----- Registration -----")
    username = input("Enter a username: ")

    if username in users_db:
        print(f"Error: '{username}' already exists.")
    else:
        password = input("Enter a password: ")
        balance_input = input("Enter initial balance: ")

        try:
            balance = float(balance_input)
        except ValueError:
            print("Invalid balance amount. Please enter a number.")
        else:
            users_db[username] = {
                "password": password,
                "balance": balance,
                "is_verified": False
            }

            print("Registration successful!")
            print("User info:")
            print(f"Username: {username}")
            print(f"Balance: {balance}")
            print("Verified: False")

            verify = input(f"Do you want to verify your account for {verification_amount}? (yes/no): ").lower()

            if verify == "yes":
                if balance >= verification_amount:
                    users_db[username]["balance"] -= verification_amount
                    users_db[username]["is_verified"] = True
                    print("Account verified successfully!")
                else:
                    print("Insufficient balance for verification.")
                    print(f"Your balance: {balance}")
                    print(f"Verification cost: {verification_amount}")
            else:
                print("Verification skipped.")

            print("Login successful!")
            print("User info:")
            print(f"Username: {username}")
            print(f"Balance: {users_db[username]['balance']}")
            print(f"Verified: {users_db[username]['is_verified']}")

elif command == "login":
    print("----- Login -----")
    username = input("Enter your username: ")

    if username not in users_db:
        print(f"User '{username}' does not exist.")
    else:
        password = input("Enter your password: ")
        if users_db[username]["password"] == password:
            print("Login successful!")
            print("User info:")
            print(f"Username: {username}")
            print(f"Balance: {users_db[username]['balance']}")
            print(f"Verified: {users_db[username]['is_verified']}")
        else:
            print(f"Password mismatch for {username}")

else:
    print("Invalid command. Please enter 'login' or 'register'.")

