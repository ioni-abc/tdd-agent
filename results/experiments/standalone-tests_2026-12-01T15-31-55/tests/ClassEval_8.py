import unittest


import unittest

class AgentTest_deposit(unittest.TestCase):

    def test_deposit_1(self):
        # Depositing into a default-initialised account increases the balance
        # and returns the current balance.
        account = BankAccount()
        result = account.deposit(100)
        self.assertEqual(result, 100)
        self.assertEqual(account.balance, 100)

    def test_deposit_2(self):
        # Depositing into an account with an existing balance adds to it.
        account = BankAccount(50)
        result = account.deposit(25)
        self.assertEqual(result, 75)
        self.assertEqual(account.balance, 75)

    def test_deposit_3(self):
        # Several successive deposits accumulate, and each call returns
        # the current account balance.
        account = BankAccount()
        self.assertEqual(account.deposit(10), 10)
        self.assertEqual(account.deposit(20), 30)
        self.assertEqual(account.deposit(70), 100)
        self.assertEqual(account.balance, 100)

    def test_deposit_4(self):
        # A negative amount raises ValueError("Invalid amount") and the
        # balance is left unchanged.
        account = BankAccount(200)
        with self.assertRaises(ValueError) as context:
            account.deposit(-50)
        self.assertEqual(str(context.exception), "Invalid amount")
        self.assertEqual(account.balance, 200)

    def test_deposit_5(self):
        # Depositing zero is not negative, so it is allowed and leaves the
        # balance unchanged, returning the current balance.
        account = BankAccount(80)
        result = account.deposit(0)
        self.assertEqual(result, 80)
        self.assertEqual(account.balance, 80)

class AgentTest_withdraw(unittest.TestCase):

    def test_withdraw_1(self):
        # Withdrawing from a default-initialised account with a balance
        # decreases the balance and returns the current balance.
        account = BankAccount(100)
        result = account.withdraw(30)
        self.assertEqual(result, 70)
        self.assertEqual(account.balance, 70)

    def test_withdraw_2(self):
        # Withdrawing the full balance leaves the account at zero.
        account = BankAccount(120)
        result = account.withdraw(120)
        self.assertEqual(result, 0)
        self.assertEqual(account.balance, 0)

    def test_withdraw_3(self):
        # Several successive withdrawals accumulate, and each call returns
        # the current account balance.
        account = BankAccount(100)
        self.assertEqual(account.withdraw(10), 90)
        self.assertEqual(account.withdraw(20), 70)
        self.assertEqual(account.withdraw(70), 0)
        self.assertEqual(account.balance, 0)

    def test_withdraw_4(self):
        # A negative amount raises ValueError("Invalid amount") and the
        # balance is left unchanged.
        account = BankAccount(200)
        with self.assertRaises(ValueError) as context:
            account.withdraw(-50)
        self.assertEqual(str(context.exception), "Invalid amount")
        self.assertEqual(account.balance, 200)

    def test_withdraw_5(self):
        # Withdrawing more than the balance raises
        # ValueError("Insufficient balance.") and the balance is unchanged.
        account = BankAccount(80)
        with self.assertRaises(ValueError) as context:
            account.withdraw(100)
        self.assertEqual(str(context.exception), "Insufficient balance.")
        self.assertEqual(account.balance, 80)

class AgentTest_view_balance(unittest.TestCase):

    def test_view_balance_1(self):
        # A default-initialised account has a balance of 0, and view_balance returns it.
        account = BankAccount()
        self.assertEqual(account.view_balance(), 0)

    def test_view_balance_2(self):
        # An account created with an initial balance returns that balance.
        account = BankAccount(150)
        self.assertEqual(account.view_balance(), 150)

    def test_view_balance_3(self):
        # Viewing the balance does not change it; repeated calls return the same value.
        account = BankAccount(90)
        self.assertEqual(account.view_balance(), 90)
        self.assertEqual(account.view_balance(), 90)
        self.assertEqual(account.balance, 90)

    def test_view_balance_4(self):
        # After a deposit, view_balance returns the updated balance.
        account = BankAccount(40)
        account.deposit(60)
        self.assertEqual(account.view_balance(), 100)

    def test_view_balance_5(self):
        # After a transfer, each account's view_balance reflects its new balance,
        # matching the example in the transfer docstring.
        account1 = BankAccount()
        account2 = BankAccount()
        account1.deposit(1000)
        account1.transfer(account2, 300)
        self.assertEqual(account1.view_balance(), 700)
        self.assertEqual(account2.view_balance(), 300)

class AgentTest_transfer(unittest.TestCase):

    def test_transfer_1(self):
        # The docstring example: transferring 300 from an account holding 1000
        # leaves 700 in the sender and gives 300 to the receiver.
        account1 = BankAccount()
        account2 = BankAccount()
        account1.deposit(1000)
        account1.transfer(account2, 300)
        self.assertEqual(account1.balance, 700)
        self.assertEqual(account2.balance, 300)

    def test_transfer_2(self):
        # Transferring into a receiver that already has a balance adds to it.
        account1 = BankAccount(200)
        account2 = BankAccount(50)
        account1.transfer(account2, 25)
        self.assertEqual(account1.balance, 175)
        self.assertEqual(account2.balance, 75)

    def test_transfer_3(self):
        # Transferring the full balance leaves the sender at zero.
        account1 = BankAccount(120)
        account2 = BankAccount()
        account1.transfer(account2, 120)
        self.assertEqual(account1.balance, 0)
        self.assertEqual(account2.balance, 120)

    def test_transfer_4(self):
        # Transferring zero leaves both balances unchanged.
        account1 = BankAccount(80)
        account2 = BankAccount(40)
        account1.transfer(account2, 0)
        self.assertEqual(account1.balance, 80)
        self.assertEqual(account2.balance, 40)

    def test_transfer_5(self):
        # Successive transfers accumulate, and the total money across both
        # accounts is conserved.
        account1 = BankAccount(500)
        account2 = BankAccount()
        account1.transfer(account2, 100)
        account1.transfer(account2, 150)
        self.assertEqual(account1.balance, 250)
        self.assertEqual(account2.balance, 250)
        self.assertEqual(account1.balance + account2.balance, 500)