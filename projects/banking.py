'''data = {
    1001: {
        "name": "Mani",
        "username": "mani",
        "password": 1234,
        "mobile": "9876543210",
        "email": "mani@gmail.com",
        "balance": 25000,
        "account_type": "Savings"
    },

    1002: {
        "name": "Sai",
        "username": "sai",
        "password": 35467,
        "mobile": "9876501234",
        "email": "sai@gmail.com",
        "balance": 45000,
        "account_type": "Current"
    },

    1003: {
        "name": "Veera",
        "username": "veera",
        "password": 56748,
        "mobile": "9876512340",
        "email": "veera@gmail.com",
        "balance": 15000,
        "account_type": "Savings"
    },

    1004: {
        "name": "Rahul",
        "username": "rahul",
        "password": 45678,
        "mobile": "9876523451",
        "email": "rahul@gmail.com",
        "balance": 60000,
        "account_type": "Salary"
    },

    1005: {
        "name": "Priya",
        "username": "priya",
        "password": 67890,
        "mobile": "9876534562",
        "email": "priya@gmail.com",
        "balance": 35000,
        "account_type": "Savings"
    }
}

while 1:
    choice = int(input(
        ''' 
        Enter your option:
        1.Account creation\n
        2.Account Search\n
        3.Updating account password\n
        4.remove account\n
        5.checking account balance\n
        6.Deposit money\n
        7.Exit\n
        '''
    ))

    if choice == 1:
        print("Account creation")
        account_number = int(input("Enter the new account number"))
        if account_number not in data:
            username = input("Enter the new username").capitalize()
            password = int(input("Enter the password"))
            if len(str(password))>4 and len(str(password))<6:
                    
                mobile = int(input("ENter your mobile number: "))
                if len(str(mobile)) == 10:
                    balance = int(input("Enter the balance"))
                    account_type = input("ENter the account type")
                    
                    data.update({account_number:{"name":username, "username":username, "password":password, "mobile":mobile, "email":"", "balance":balance, "account_type":account_type}})
                    print(data)
                else:
                    print("Enter the 10 digit mobile number")
            else:
                print("password size should be 4 to 6 digits")
        else:
            print("account number exists")

    elif choice == 2:
        print("Search the account")
        account_search = int(input("Enter the account number"))
        if account_search in data:
            password = int(input("Enter the password"))
            if password == data[account_search]["password"]:
                print("Account details are")
                print(data[account_search])
            else:
                print("Enter the correct password for details")
        else:
            print("Account number doesn't exist")

    elif choice == 3:
        print("Updating Account Paassword")
        account_number = int(input("Enter which account to update the password"))
        if account_number in data:
            old_password = int(input("Enter the old password for verification"))
            if old_password == data[account_number]["password"]:
                new_password = int(input("Enter new password for updating"))
                if new_password == old_password:
                    print("Both new password and old password are same")
                else:
                    # data.update({account_number:{"password":new_password}})
                    data[account_number]["password"] = new_password
                    print(data)
            else:
                print("wrong old password")
        else:
            print("wrong account number")

    elif choice == 4:
        print("Removing Account")
        account_search = int(input("Enter the account number to remove"))
        if account_search in data:
            data.pop(account_search)
            print("Removed account successfully")
            print(data)
        else:
            print("Enter the current account number")

    elif choice == 5:
        print("Account Balance checking")
        account_number=int(input("Enter the account number to see savings"))
        if account_number in data:
            password = int(input("Enter the password of the account number"))
            if password == data[account_number]["password"]:
                print("Balance is:",data[account_number]["balance"])
            else:
                print("Enter the correct password")
        else:
            print("enter the correct account number")

    elif choice == 6:
        print("Depositing Money into Account")
        account_number = int(input("Enter the account number to Deposit money"))
        if account_number in data:
            password = int(input("Enter the password"))
            if password == data[account_number]["password"]:
                amount = int(input("Enter the amount"))
                print("Previous balance is",data[account_number]["balance"])
                data[account_number]["balance"]+=amount
                print("Total Amount now is",data[account_number]["balance"])
            else:
                print("Enter the correct password")
        else:
            print("account number is not available")

    elif choice == 7:
        print("Exiting now")
        print("Thank You")
        break
'''

class Bank:

    def __init__(self):
        self.data = {
            1001: {
                "name": "Mani",
                "username": "mani",
                "password": 1234,
                "mobile": "9876543210",
                "email": "mani@gmail.com",
                "balance": 25000,
                "account_type": "Savings"
            },

            1002: {
                "name": "Sai",
                "username": "sai",
                "password": 35467,
                "mobile": "9876501234",
                "email": "sai@gmail.com",
                "balance": 45000,
                "account_type": "Current"
            },

            1003: {
                "name": "Veera",
                "username": "veera",
                "password": 56748,
                "mobile": "9876512340",
                "email": "veera@gmail.com",
                "balance": 15000,
                "account_type": "Savings"
            },

            1004: {
                "name": "Rahul",
                "username": "rahul",
                "password": 45678,
                "mobile": "9876523451",
                "email": "rahul@gmail.com",
                "balance": 60000,
                "account_type": "Salary"
            },

            1005: {
                "name": "Priya",
                "username": "priya",
                "password": 67890,
                "mobile": "9876534562",
                "email": "priya@gmail.com",
                "balance": 35000,
                "account_type": "Savings"
            }
        }

    # 1. Account Creation
    def create_account(self):
        print("Account Creation")

        account_number = int(input("Enter account number: "))

        if account_number not in self.data:

            username = input("Enter username: ").capitalize()
            password = int(input("Enter password: "))

            if 4 <= len(str(password)) <= 6:

                mobile = input("Enter mobile number: ")

                if len(mobile) == 10 and mobile.isdigit():

                    balance = int(input("Enter initial balance: "))
                    account_type = input("Enter account type: ")

                    self.data[account_number] = {
                        "name": username,
                        "username": username.lower(),
                        "password": password,
                        "mobile": mobile,
                        "email": "",
                        "balance": balance,
                        "account_type": account_type
                    }

                    print("Account created successfully")

                else:
                    print("Enter a valid 10-digit mobile number")

            else:
                print("Password should contain 4 to 6 digits")

        else:
            print("Account number already exists")

    # 2. Account Search
    def search_account(self):
        print("Account Search")

        account_number = int(input("Enter account number: "))

        if account_number in self.data:

            password = int(input("Enter password: "))

            if password == self.data[account_number]["password"]:

                print("Account Details:")
                print(self.data[account_number])

            else:
                print("Incorrect password")

        else:
            print("Account number does not exist")

    # 3. Update Password
    def update_password(self):
        print("Updating Account Password")

        account_number = int(input("Enter account number: "))

        if account_number in self.data:

            old_password = int(input("Enter old password: "))

            if old_password == self.data[account_number]["password"]:

                new_password = int(input("Enter new password: "))

                if new_password == old_password:
                    print("Old and new passwords are same")

                elif 4 <= len(str(new_password)) <= 6:

                    self.data[account_number]["password"] = new_password

                    print("Password updated successfully")

                else:
                    print("Password should contain 4 to 6 digits")

            else:
                print("Wrong old password")

        else:
            print("Account number does not exist")

    # 4. Remove Account
    def remove_account(self):
        print("Removing Account")

        account_number = int(input("Enter account number: "))

        if account_number in self.data:

            self.data.pop(account_number)

            print("Account removed successfully")

        else:
            print("Account number does not exist")

    # 5. Check Balance
    def check_balance(self):
        print("Account Balance Checking")

        account_number = int(input("Enter account number: "))

        if account_number in self.data:

            password = int(input("Enter password: "))

            if password == self.data[account_number]["password"]:

                print("Available Balance:",
                      self.data[account_number]["balance"])

            else:
                print("Incorrect password")

        else:
            print("Account number does not exist")

    # 6. Deposit Money
    def deposit_money(self):
        print("Depositing Money")

        account_number = int(input("Enter account number: "))

        if account_number in self.data:

            password = int(input("Enter password: "))

            if password == self.data[account_number]["password"]:

                amount = int(input("Enter deposit amount: "))

                if amount > 0:

                    print("Previous Balance:",
                          self.data[account_number]["balance"])

                    self.data[account_number]["balance"] += amount

                    print("Updated Balance:",
                          self.data[account_number]["balance"])

                else:
                    print("Enter a valid deposit amount")

            else:
                print("Incorrect password")

        else:
            print("Account number does not exist")

    # 7. Main Menu
    def menu(self):

        while True:

            choice = int(input("""
            ------ BANK MANAGEMENT SYSTEM ------

            1. Account Creation
            2. Account Search
            3. Update Password
            4. Remove Account
            5. Check Account Balance
            6. Deposit Money
            7. Exit

            Enter your choice: """))

            if choice == 1:
                self.create_account()

            elif choice == 2:
                self.search_account()

            elif choice == 3:
                self.update_password()

            elif choice == 4:
                self.remove_account()

            elif choice == 5:
                self.check_balance()

            elif choice == 6:
                self.deposit_money()

            elif choice == 7:
                print("Exiting Now")
                print("Thank You!")
                break

            else:
                print("Invalid option. Try again!")


# Creating an object
obj = Bank()

# Calling the menu method
obj.menu()
