from typing import Protocol

from app.domain.customers.entities.customer_bank_account import (
    CustomerBankAccount,
)


class CustomerBankAccountRepository(Protocol):
    def get_by_customer_id(
        self,
        customer_id: int,
    ) -> CustomerBankAccount | None:
        """
        Get bank account assignment of the customer

        Args:
            customer_id: Customer ID

        Returns:
            CustomerBankAccount entity if found, else None
        """
        ...

    def save(
        self,
        customer_bank_account: CustomerBankAccount,
    ) -> CustomerBankAccount:
        """
        Save new bank account assignment; a stored assignment cannot be
        changed, so an existing one is returned unchanged

        Args:
            customer_bank_account: CustomerBankAccount entity to save

        Returns:
            Saved customer bank account entity
        """
        ...
