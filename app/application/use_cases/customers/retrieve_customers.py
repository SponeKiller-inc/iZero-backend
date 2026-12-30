from app.application.constants.use_case import UseCase
from app.application.dto.customer.customer import CustomerOut
from app.application.security.authorize import authorize
from app.domain.customers.repositories.customer import CustomerRepository
from app.domain.shared.constants.entity_type import EntityType


class RetrieveCustomers:

    def __init__(self, customer_repository: CustomerRepository) -> None:
        """
        Initialize use-case

        Args:
            customer_repository: Customer repository
        """
        self.customer_repository = customer_repository

    @authorize(EntityType.CUSTOMERS, UseCase.CUSTOMERS_RETRIEVE)
    def execute(self, customer_ids: list[int]) -> list[CustomerOut]:
        """
        Retrieve active customers

        Args:
            customer_ids: Customer IDs

        Returns:
            The active customers; missing and disabled ones are left out
        """
        customers = self.customer_repository.get_by_ids(customer_ids)

        return [
            CustomerOut(id=customer.id, is_active=customer.is_active)
            for customer in customers
            if customer.is_active
        ]
