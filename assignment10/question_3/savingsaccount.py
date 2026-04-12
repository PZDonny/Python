"""
File: savingsaccount.py
copy the SavingsAccount class from question_2/savingsaccount.py and paste it here.
"""

from bankaccount import BankAccount

class SavingsAccount(BankAccount):
    """This class represents a savings account
    with the owner's name, PIN, balance, and interest rate."""

    RATE = 0.02 # Single rate for all accounts

    def __init__(self, name, pin, balance = 0.0):
        super().__init__(name, pin, balance)

    def computeInterest(self):
        """Computes, deposits, and returns the interest."""
        interest = self.balance * self.RATE
        self.deposit(interest)
        return interest

    def __str__(self):
        return 'Account Type: Savings\n' + super().__str__()
    