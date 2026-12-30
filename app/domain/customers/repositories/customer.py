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

    def get_by_ids(self, customer_ids: list[int]) -> list[Customer]:
        """
        Get customers by IDs

        Args:
            customer_ids: Customer IDs

        Returns:
            Customers ordered by ID, missing ones are left out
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
