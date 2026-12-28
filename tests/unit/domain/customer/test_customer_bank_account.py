from app.domain.customers.entities.customer_bank_account import (
    CustomerBankAccount,
)


def test_bank_account_is_assigned_to_customer():
    assignment = CustomerBankAccount.assign(customer_id=3, bank_account_id=9)

    assert assignment.id is None
    assert assignment.customer_id == 3
    assert assignment.bank_account_id == 9
