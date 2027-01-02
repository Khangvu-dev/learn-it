from account import BankAccount


def test_deposit():
    account = BankAccount("Khang", 100)
    account.deposit(50)
    assert account.balance == 150


def test_withdraw():
    account = BankAccount("Khang", 100)
    account.withdraw(30)
    assert account.balance == 70


def test_withdraw_not_enough_money():
    account = BankAccount("Khang", 100)
    account.withdraw(500)
    assert account.balance == 100