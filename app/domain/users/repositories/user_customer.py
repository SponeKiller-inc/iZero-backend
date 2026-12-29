from typing import Protocol

from app.domain.users.entities.user_customer import UserCustomer


class UserCustomerRepository(Protocol):
    def get(self, user_id: int, customer_id: int) -> UserCustomer | None:
        """
        Get assignment of the customer to the user

        Args:
            user_id: User ID
            customer_id: Customer ID

        Returns:
            UserCustomer entity if the customer is assigned to the user,
            else None
        """
        ...

    def get_by_user_id(self, user_id: int) -> list[UserCustomer]:
        """
        Get customer assignments of the user

        Args:
            user_id: User ID

        Returns:
            UserCustomer entities, empty list if the user has no customers
        """
        ...

    def save(self, user_customer: UserCustomer) -> UserCustomer:
        """
        Save new customer assignment; a stored assignment cannot be changed,
        so an existing one is returned unchanged

        Args:
            user_customer: UserCustomer entity to save

        Returns:
            Saved user customer entity
        """
        ...
