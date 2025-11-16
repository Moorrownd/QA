import pytest
from decimal import Decimal
from bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount("mark", 100)


def test_init_valid():
    acc = BankAccount("ilya", "50.5")
    assert acc.owner == "ilya"
    assert acc.balance == Decimal("50.5")
    assert acc.is_active is True


@pytest.mark.parametrize("owner, bal", [
    ("", 0),
    (None, 0),
])
def test_init_invalid_owner(owner, bal):
    with pytest.raises(ValueError):
        BankAccount(owner, bal)


@pytest.mark.parametrize("initial", ["abc", None])
def test_init_invalid_balance(initial):
    with pytest.raises(ValueError):
        BankAccount("mark", initial)


def test_deposit_positive(account):
    new_bal = account.deposit("25.75")
    assert new_bal == Decimal("125.75")


@pytest.mark.parametrize("amt", [0, -10])
def test_deposit_nonpositive(account, amt):
    with pytest.raises(ValueError):
        account.deposit(amt)


def test_withdraw_valid(account):
    new_bal = account.withdraw(30)
    assert new_bal == Decimal("70")


@pytest.mark.parametrize("amt", [0, -5])
def test_withdraw_nonpositive(account, amt):
    with pytest.raises(ValueError):
        account.withdraw(amt)


def test_withdraw_insufficient(account):
    with pytest.raises(ValueError):
        account.withdraw(1000)


def test_transfer_success(account):
    other = BankAccount("ilya", 50)
    bal_src, bal_tgt = account.transfer(40, other)
    assert bal_src == Decimal("60")
    assert bal_tgt == Decimal("90")


def test_transfer_invalid_target(account):
    with pytest.raises(TypeError):
        account.transfer(10, "not an account")


def test_accrue_interest_positive(account):
    # 10% от 100 => +10
    new_bal = account.accrue_interest(10)
    assert new_bal == Decimal("110")


def test_accrue_interest_zero(account):
    new_bal = account.accrue_interest(0)
    assert new_bal == Decimal("100")


def test_accrue_interest_negative(account):
    with pytest.raises(ValueError):
        account.accrue_interest(-5)


def test_close_and_reopen(account):
    account.close_account()
    with pytest.raises(RuntimeError):
        account.deposit(1)
    with pytest.raises(RuntimeError):
        account.withdraw(1)
    # открыть и снова работать
    account.reopen_account()
    assert account.deposit(10) == Decimal("110")


def test_ensure_active_private(account):
    account.close_account()
    with pytest.raises(RuntimeError):
        account._ensure_active()