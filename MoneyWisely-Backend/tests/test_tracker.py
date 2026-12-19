import pytest
from lib.models.user import User
from lib.models.income import Income
from lib.models.expense import Expense
from lib.models.category import Category
from lib.tracker import calculate_balance, expenses_in_category


def make_user():
    user = User("Maya")
    food = Category("Food", 5000)
    user.add_category(food)
    user.add_transaction(Income(1000, "2026-12-01", "Allowance", "Parents"))
    user.add_transaction(Expense(300, "2026-12-02", "Lunch", food))
    return user


def test_balance_is_income_minus_expenses():
    assert calculate_balance(make_user()) == 700


def test_expenses_in_category_finds_only_that_category():
    found = expenses_in_category(make_user(), "Food")
    assert len(found) == 1
    assert found[0].description == "Lunch"


def test_negative_amount_is_rejected():
    with pytest.raises(ValueError):
        Income(-5, "2026-12-01", "Bad", "Nowhere")