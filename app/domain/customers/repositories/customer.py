from typing import Protocol

from app.domain.customers.entities.customer import Customer


class CustomerRepository(Protocol):
    def get(self, customer_id: int) -> Customer | None:
        """
        Get customer by ID

        Args:
            customer_id: Customer ID

        Returns:
            Customer if found, else None
        """
        ...

    def save(self, customer: Customer) -> Customer:
        """
        Save new or existing customer

        Args:
            customer: Customer entity to save

        Returns:
            Saved customer entity
        """
        ...
