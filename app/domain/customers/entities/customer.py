from typing import Self

from app.domain.customers.exceptions.customer import CustomerInactiveError


class Customer:
    """
    Represents a customer.

    Attributes:
        id: The customer ID.
        is_active: False once the customer has been disabled.
    """

    def __init__(self, id: int | None, is_active: bool = True):
        self.id = id
        self.is_active = is_active

    @classmethod
    def create(cls) -> Self:
        """
        Creates a new active customer. An existing customer is never reused,
        every call creates another one.

        Returns:
            The newly created customer.
        """
        return cls(id=None)

    def disable(self) -> None:
        """
        Disables the customer; a disabled customer stays disabled for good.

        Raises:
            CustomerInactiveError: If the customer is already disabled.
        """
        if not self.is_active:
            raise CustomerInactiveError("Customer is already inactive")

        self.is_active = False
