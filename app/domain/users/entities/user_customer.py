from typing import Self


class UserCustomer:
    """
    Represents a customer assigned to a user.

    Attributes:
        id: The assignment ID.
        user_id: The ID of the user the customer belongs to.
        customer_id: The ID of the assigned customer.
    """

    def __init__(
        self,
        id: int | None,
        user_id: int,
        customer_id: int,
    ):
        self.id = id
        self.user_id = user_id
        self.customer_id = customer_id

    @classmethod
    def assign(cls, user_id: int, customer_id: int) -> Self:
        """
        Assign customer to user

        Args:
            user_id: The ID of the user the customer belongs to.
            customer_id: The ID of the assigned customer.

        Returns:
            The newly created assignment.
        """
        return cls(
            id=None,
            user_id=user_id,
            customer_id=customer_id,
        )
