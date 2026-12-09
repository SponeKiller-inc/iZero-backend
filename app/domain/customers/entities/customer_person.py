from typing import Self


class CustomerPerson:
    """
    Represents a person assigned to a customer.

    Attributes:
        id: The assignment ID.
        customer_id: The ID of the customer the person belongs to.
        person_id: The ID of the assigned person.
    """

    def __init__(
        self,
        id: int | None,
        customer_id: int,
        person_id: int,
    ):
        self.id = id
        self.customer_id = customer_id
        self.person_id = person_id

    @classmethod
    def assign(cls, customer_id: int, person_id: int) -> Self:
        """
        Assign person to customer

        Args:
            customer_id: The ID of the customer the person belongs to.
            person_id: The ID of the assigned person.

        Returns:
            The newly created assignment.
        """
        return cls(
            id=None,
            customer_id=customer_id,
            person_id=person_id,
        )
