"""
Test the Bank's interaction with multiple account types.
"""

from bank import Bank
from savingsaccount import SavingsAccount
from checkingaccount import CheckingAccount

# complete the main function to test the new Bank class with multiple account types.
def main():
    """
    in the main function, add the following test cases:
    # 1. Add different account types for the same person
    # 2. Test Polymorphic Interest - Only the SavingsAccount should be affected
    # 3. Test Retrieval
    # 4. Show final state
    """
    bank = Bank()
    print('--Adding Accounts--')
    savingsAcc = SavingsAccount('John', '1234', 5000)
    checkingAcc = CheckingAccount('Amy', '9876', 3500)
    bank.add(savingsAcc)
    bank.add(checkingAcc)
    print(f'Keys in bank: {bank.getKeys()}')
    print()

    print('--Computing Interest--')
    print(f'Total interest paid: {bank.computeInterest()}')
    print()

    print('--Testing Retrieval--')
    acc = bank.get('Amy', '9876', CheckingAccount.__name__)
    if acc:
        print(f'Retrieved Balance: {acc.getBalance()}')
    else:
        print('Failed to retrieve account')
    print()

    print('--Final Bank State--')
    print(bank)

if __name__ == "__main__":
    main()