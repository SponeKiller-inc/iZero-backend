from typing import Self


class CustomerBankAccount:
    """
    Represents a bank account assigned to a customer.

    Attributes:
        id: The assignment ID.
        customer_id: The ID of the customer owning the account.
        bank_account_id: The ID of the assigned bank account.
    """

    def __init__(
        self,
        id: int | None,
        customer_id: int,
        bank_account_id: int,
    ):
        self.id = id
        self.customer_id = customer_id
        self.bank_account_id = bank_account_id

    @classmethod
    def assign(cls, customer_id: int, bank_account_id: int) -> Self:
        """
        Assign bank account to customer

        Args:
            customer_id: The ID of the customer owning the account.
            bank_account_id: The ID of the assigned bank account.

        Returns:
            The newly created assignment.
        """
        return cls(
            id=None,
            customer_id=customer_id,
            bank_account_id=bank_account_id,
        )
