"""
File: bank_file_test.py
Tests the pickle load/dump functionality for the updated Bank class.
"""
from bank_file import Bank
from savingsaccount import SavingsAccount
from checkingaccount import CheckingAccount
import os

# complete the main function to test the save/load functionality of the Bank class.
def main():
    """
        # 1. Setup: Create a bank and add different account types
        # 2. Test Saving (Dump)
        # 3. Test Loading (Load)
        # 4. Verification (compare original and loaded bank states)
    """
    test_file = "bank_data.dat"
    print('--Creating Bank & Adding Accounts--')
    print('Bank 1 (Original):')
    bank = Bank()
    checkingAcc = CheckingAccount('Jay', '1234', 1500)
    savingsAcc = SavingsAccount('Joe', '8822', 2023)
    bank.add(checkingAcc)
    bank.add(savingsAcc)
    print(bank)
    print()

    print('--Saving Bank to File--')
    bank.save(test_file)
    print(f'Bank saved to {test_file}')
    print()

    print('--Loading Data into Fresh Bank Object--')
    print('Bank 2 (Loaded):')
    bank2 = Bank(test_file)
    print(bank2)
    
   
if __name__ == "__main__":
    main()