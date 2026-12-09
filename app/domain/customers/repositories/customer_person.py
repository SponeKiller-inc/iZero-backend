from typing import Protocol

from app.domain.customers.entities.customer_person import CustomerPerson


class CustomerPersonRepository(Protocol):
    def get_by_customer_id(self, customer_id: int) -> CustomerPerson | None:
        """
        Get person assignment of the customer

        Args:
            customer_id: Customer ID

        Returns:
            CustomerPerson entity if found, else None
        """
        ...

    def save(self, customer_person: CustomerPerson) -> CustomerPerson:
        """
        Save new person assignment; a stored assignment cannot be changed, so
        an existing one is returned unchanged

        Args:
            customer_person: CustomerPerson entity to save

        Returns:
            Saved customer person entity
        """
        ...
