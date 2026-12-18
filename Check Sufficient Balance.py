def check_sufficient_balance(balance, amount):
    if balance >= amount:
        return True
    else:
        return False

balance = int(input("Enter balance: "))
amount = int(input("Enter withdrawal amount: "))
print(check_sufficient_balance(balance, amount))
