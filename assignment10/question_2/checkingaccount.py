"""
File: checkingaccount.py
This module defines the CheckingAccount class.
CheckingAccount does not have interest.
"""
from bankaccount import BankAccount

class CheckingAccount(BankAccount):
    """This class represents a checking account with name, PIN, and balance."""
    def __init__(self, name, pin, balance = 0.0):
        super().__init__(name, pin, balance)

    def __str__(self):
        return 'Account Type: Checking\n' + super().__str__()

    
def main():
    """Tests the CheckingAccount class to cover the following cases
    # 1. Test Instantiation
    # 2. Test String Representation (__str__)
    # 3. Test Getters
    # 4. Test Deposit
    # 5. Test Withdrawals 
    # Successful withdrawal 
    # Insufficient funds  
    # Negative amount
    # 6. Final State
    """
    print('--Testing Instatiation--')
    checkingAcc = CheckingAccount('Jaylen', '1234', 2000)
    print('Account created successfully')
    print()

    print('--Testing String Representation--')
    print(checkingAcc)
    print()

    print('--Testing Getters--')
    print(f'Name: {checkingAcc.getName()}')
    print(f'PIN: {checkingAcc.getPin()}')
    print(f'Balance: {checkingAcc.getBalance()}')
    print()

    print('--Testing Deposit--')
    checkingAcc.deposit(50)
    print(f'Deposited 50. New Balance: {checkingAcc.getBalance()}')

    print('--Testing Withdrawls--')
    withdraw(checkingAcc, 200, '')
    withdraw(checkingAcc, 5000, '(Insufficient funds Test)')
    withdraw(checkingAcc, -20, '(Negative amount Test)')

    print()
    print('--Final Checking Account State--')
    print(checkingAcc)

def withdraw(checkingAcc, amount, testType):
    print(f'Withdrawing {amount}: {testType}')
    result = checkingAcc.withdraw(amount)
    if result == None:
        print('Result: None (None means success)')
        print(f'New Balance: {checkingAcc.getBalance()}')
    else:
        print(f'Result: {result}')
    print()


if __name__ == "__main__":
    main()